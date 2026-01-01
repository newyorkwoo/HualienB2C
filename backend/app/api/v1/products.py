from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, or_
from typing import Optional
from app.core.database import get_db
from app.core.dependencies import get_current_user, get_current_merchant
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.schemas.product import (
    ProductCreate, ProductUpdate, ProductResponse,
    ProductListResponse, ProductStats
)

router = APIRouter()


@router.get("/", response_model=dict)
async def get_products(
    merchant_id: Optional[int] = None,
    category: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    search: Optional[str] = None,
    is_active: Optional[bool] = None,
    is_featured: Optional[bool] = None,
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    獲取商品列表
    支援多種篩選條件
    """
    query = db.query(Product)
    
    # 商家篩選
    if merchant_id:
        query = query.filter(Product.merchant_id == merchant_id)
    
    # 分類篩選
    if category:
        query = query.filter(Product.category == category)
    
    # 價格範圍
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    
    # 狀態篩選
    if is_active is not None:
        query = query.filter(Product.is_active == is_active)
    else:
        # 預設只顯示上架商品
        query = query.filter(Product.is_active == True)
    
    # 精選商品
    if is_featured is not None:
        query = query.filter(Product.is_featured == is_featured)
    
    # 搜尋
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            or_(
                Product.name.ilike(search_pattern),
                Product.description.ilike(search_pattern)
            )
        )
    
    # 總數
    total = query.count()
    
    # 排序：精選商品優先，然後按銷量排序
    query = query.order_by(
        Product.is_featured.desc(),
        Product.sales_count.desc()
    )
    
    # 分頁
    products = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return {
        "success": True,
        "data": [ProductListResponse.from_orm(p) for p in products],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }


@router.get("/{product_id}", response_model=dict)
async def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """
    獲取商品詳情
    """
    product = db.query(Product).filter(Product.id == product_id).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在"
        )
    
    # 增加瀏覽次數
    product.view_count += 1
    db.commit()
    
    return {
        "success": True,
        "data": ProductResponse.from_orm(product)
    }


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    創建商品
    僅商家可以創建
    """
    # 獲取商家資訊
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    if merchant.status != "approved":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="商家尚未通過審核"
        )
    
    # 創建商品
    new_product = Product(
        merchant_id=merchant.id,
        **product_data.dict()
    )
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    
    return {
        "success": True,
        "data": ProductResponse.from_orm(new_product),
        "message": "商品創建成功"
    }


@router.put("/{product_id}", response_model=dict)
async def update_product(
    product_id: int,
    product_data: ProductUpdate,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    更新商品
    僅商品所屬商家可以更新
    """
    # 獲取商家
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 獲取商品
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.merchant_id == merchant.id
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在或無權限"
        )
    
    # 更新資料
    update_data = product_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    
    db.commit()
    db.refresh(product)
    
    return {
        "success": True,
        "data": ProductResponse.from_orm(product),
        "message": "商品更新成功"
    }


@router.delete("/{product_id}", response_model=dict)
async def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    刪除商品
    僅商品所屬商家可以刪除
    """
    # 獲取商家
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 獲取商品
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.merchant_id == merchant.id
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在或無權限"
        )
    
    db.delete(product)
    db.commit()
    
    return {
        "success": True,
        "message": "商品刪除成功"
    }


@router.post("/{product_id}/toggle-status", response_model=dict)
async def toggle_product_status(
    product_id: int,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    切換商品上下架狀態
    """
    # 獲取商家
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 獲取商品
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.merchant_id == merchant.id
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在或無權限"
        )
    
    # 切換狀態
    product.is_active = not product.is_active
    db.commit()
    
    status_text = "上架" if product.is_active else "下架"
    
    return {
        "success": True,
        "data": {
            "id": product.id,
            "is_active": product.is_active
        },
        "message": f"商品已{status_text}"
    }


@router.get("/{product_id}/stats", response_model=dict)
async def get_product_stats(
    product_id: int,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    獲取商品統計數據
    """
    # 獲取商家
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 獲取商品
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.merchant_id == merchant.id
    ).first()
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商品不存在或無權限"
        )
    
    # 計算營收
    total_revenue = product.sales_count * product.price
    
    # 判斷庫存狀態
    if product.stock == 0:
        stock_status = "out_of_stock"
    elif product.stock < 10:
        stock_status = "low_stock"
    else:
        stock_status = "in_stock"
    
    stats = ProductStats(
        total_views=product.view_count,
        total_sales=product.sales_count,
        total_revenue=total_revenue,
        average_rating=product.rating,
        stock_status=stock_status
    )
    
    return {
        "success": True,
        "data": stats
    }
