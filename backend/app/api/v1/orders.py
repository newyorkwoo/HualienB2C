from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, or_, select
from typing import Optional
from datetime import datetime
import time
import logging
from app.core.database import get_db
from app.core.dependencies import get_current_user, get_current_merchant
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.schemas.order import (
    OrderCreate, OrderUpdate, OrderResponse,
    OrderListResponse, OrderStats, OrderItemResponse
)

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_order(
    order_data: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    創建訂單 - 高並發優化版本
    使用行級鎖避免庫存競爭
    """
    # 驗證商家存在
    merchant = db.query(Merchant).filter(
        Merchant.id == order_data.merchant_id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 計算訂單金額並鎖定商品（使用 SELECT FOR UPDATE）
    subtotal = 0.0
    order_items_data = []
    product_ids = [item.product_id for item in order_data.items]
    
    # 使用 SELECT FOR UPDATE NOWAIT 鎖定商品行
    # 如果無法立即獲得鎖，則拋出異常，避免長時間等待
    try:
        products = db.query(Product).filter(
            Product.id.in_(product_ids),
            Product.merchant_id == order_data.merchant_id,
            Product.is_active == True
        ).with_for_update(nowait=True).all()
    except Exception as e:
        logger.warning(f"Failed to lock products: {e}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="商品正在被其他訂單處理，請稍後再試"
        )
    
    # 建立商品 ID 到商品對象的映射
    product_map = {p.id: p for p in products}
    
    # 驗證所有商品並計算金額
    for item in order_data.items:
        product = product_map.get(item.product_id)
        
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"商品 ID {item.product_id} 不存在或已下架"
            )
        
        # 檢查庫存（已鎖定，安全檢查）
        if product.stock < item.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"商品 {product.name} 庫存不足（剩餘 {product.stock} 件）"
            )
        
        # 計算小計
        item_subtotal = product.price * item.quantity
        subtotal += item_subtotal
        
        order_items_data.append({
            "product_id": product.id,
            "product_name": product.name,
            "product_image": product.thumbnail_url,
            "product_sku": product.sku,
            "price": product.price,
            "quantity": item.quantity,
            "subtotal": item_subtotal,
            "specifications": item.specifications
        })
    
    # 計算運費
    shipping_fee = 60.0 if subtotal < 1000 else 0.0
    total = subtotal + shipping_fee
    
    # 創建訂單
    new_order = Order(
        user_id=current_user.id,
        merchant_id=order_data.merchant_id,
        subtotal=subtotal,
        shipping_fee=shipping_fee,
        total=total,
        recipient_name=order_data.recipient_name,
        recipient_phone=order_data.recipient_phone,
        recipient_address=order_data.recipient_address,
        shipping_method=order_data.shipping_method,
        payment_method=order_data.payment_method,
        invoice_type=order_data.invoice_type,
        tax_id=order_data.tax_id,
        note=order_data.note
    )
    
    db.add(new_order)
    db.flush()  # 獲取訂單 ID
    
    # 創建訂單項目並更新庫存（批量操作）
    for item_data in order_items_data:
        # 創建訂單項目
        order_item = OrderItem(
            order_id=new_order.id,
            **item_data
        )
        db.add(order_item)
        
        # 更新商品庫存和銷量（已鎖定的商品）
        product = product_map[item_data["product_id"]]
        product.stock -= item_data["quantity"]
        product.sales_count += item_data["quantity"]
    
    # 提交事務
    try:
        db.commit()
        db.refresh(new_order)
    except Exception as e:
        db.rollback()
        logger.error(f"Order creation failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="訂單創建失敗，請重試"
        )
    
    return {
        "success": True,
        "data": {
            "order_id": new_order.id,
            "order_number": new_order.order_number,
            "total": new_order.total
        },
        "message": "訂單創建成功"
    }


@router.get("/", response_model=dict)
async def get_orders(
    status: Optional[str] = None,
    payment_status: Optional[str] = None,
    merchant_id: Optional[int] = None,
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    獲取訂單列表
    顧客查看自己的訂單，商家查看自己店鋪的訂單
    """
    query = db.query(Order)
    
    # 根據用戶角色篩選
    if current_user.role == "merchant":
        # 商家只能看自己的訂單
        merchant = db.query(Merchant).filter(
            Merchant.user_id == current_user.id
        ).first()
        if merchant:
            query = query.filter(Order.merchant_id == merchant.id)
    else:
        # 顧客只能看自己的訂單
        query = query.filter(Order.user_id == current_user.id)
    
    # 狀態篩選
    if status:
        query = query.filter(Order.status == status)
    
    if payment_status:
        query = query.filter(Order.payment_status == payment_status)
    
    # 商家篩選（僅顧客可用）
    if merchant_id and current_user.role != "merchant":
        query = query.filter(Order.merchant_id == merchant_id)
    
    # 總數
    total = query.count()
    
    # 排序：最新的在前
    query = query.order_by(Order.created_at.desc())
    
    # 分頁
    orders = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return {
        "success": True,
        "data": [OrderListResponse.from_orm(o) for o in orders],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }


@router.get("/{order_number}", response_model=dict)
async def get_order(
    order_number: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    獲取訂單詳情
    """
    order = db.query(Order).filter(
        Order.order_number == order_number
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="訂單不存在"
        )
    
    # 權限檢查
    if current_user.role == "merchant":
        merchant = db.query(Merchant).filter(
            Merchant.user_id == current_user.id
        ).first()
        if not merchant or order.merchant_id != merchant.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="無權限查看此訂單"
            )
    elif order.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="無權限查看此訂單"
        )
    
    return {
        "success": True,
        "data": OrderResponse.from_orm(order)
    }


@router.patch("/{order_number}", response_model=dict)
async def update_order(
    order_number: str,
    order_data: OrderUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    更新訂單狀態
    商家可以更新訂單狀態和物流資訊
    """
    order = db.query(Order).filter(
        Order.order_number == order_number
    ).first()
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="訂單不存在"
        )
    
    # 權限檢查（僅商家可以更新）
    if current_user.role != "merchant":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="僅商家可以更新訂單"
        )
    
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant or order.merchant_id != merchant.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="無權限更新此訂單"
        )
    
    # 更新資料
    update_data = order_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    # 如果訂單完成，設置完成時間
    if order_data.status == "completed":
        order.completed_at = datetime.utcnow()
    
    # 如果訂單取消，設置取消時間並恢復庫存
    if order_data.status == "cancelled":
        order.cancelled_at = datetime.utcnow()
        # 使用行級鎖恢復庫存
        for item in order.items:
            product = db.query(Product).filter(
                Product.id == item.product_id
            ).with_for_update().first()
            if product:
                product.stock += item.quantity
                product.sales_count -= item.quantity
    
    db.commit()
    db.refresh(order)
    
    return {
        "success": True,
        "data": OrderResponse.from_orm(order),
        "message": "訂單更新成功"
    }


@router.post("/{order_number}/cancel", response_model=dict)
async def cancel_order(
    order_number: str,
    cancel_reason: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    取消訂單 - 高並發優化版本
    顧客和商家都可以取消訂單
    """
    order = db.query(Order).filter(
        Order.order_number == order_number
    ).with_for_update().first()  # 鎖定訂單行
    
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="訂單不存在"
        )
    
    # 權限檢查
    is_customer = order.user_id == current_user.id
    is_merchant = False
    
    if current_user.role == "merchant":
        merchant = db.query(Merchant).filter(
            Merchant.user_id == current_user.id
        ).first()
        is_merchant = merchant and order.merchant_id == merchant.id
    
    if not is_customer and not is_merchant:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="無權限取消此訂單"
        )
    
    # 檢查訂單狀態
    if order.status in ["completed", "cancelled"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="此訂單無法取消"
        )
    
    # 取消訂單
    order.status = "cancelled"
    order.cancel_reason = cancel_reason
    order.cancelled_at = datetime.utcnow()
    
    # 恢復庫存（使用行級鎖）
    product_ids = [item.product_id for item in order.items]
    products = db.query(Product).filter(
        Product.id.in_(product_ids)
    ).with_for_update().all()
    
    product_map = {p.id: p for p in products}
    
    for item in order.items:
        product = product_map.get(item.product_id)
        if product:
            product.stock += item.quantity
            product.sales_count -= item.quantity
    
    db.commit()
    
    return {
        "success": True,
        "message": "訂單已取消"
    }


@router.get("/stats/summary", response_model=dict)
async def get_order_stats(
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    獲取訂單統計
    僅商家可用
    """
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 統計各狀態訂單數量
    total_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant.id
    ).scalar()
    
    pending_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant.id,
        Order.status == "pending"
    ).scalar()
    
    processing_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant.id,
        Order.status == "processing"
    ).scalar()
    
    completed_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant.id,
        Order.status == "completed"
    ).scalar()
    
    cancelled_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant.id,
        Order.status == "cancelled"
    ).scalar()
    
    # 統計營收
    total_revenue = db.query(func.sum(Order.total)).filter(
        Order.merchant_id == merchant.id,
        Order.payment_status == "paid"
    ).scalar() or 0.0
    
    # 計算平均訂單金額
    average_order_value = total_revenue / completed_orders if completed_orders > 0 else 0.0
    
    stats = OrderStats(
        total_orders=total_orders,
        pending_orders=pending_orders,
        processing_orders=processing_orders,
        completed_orders=completed_orders,
        cancelled_orders=cancelled_orders,
        total_revenue=total_revenue,
        average_order_value=average_order_value
    )
    
    return {
        "success": True,
        "data": stats
    }
