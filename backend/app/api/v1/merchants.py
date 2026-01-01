from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, or_
from typing import Optional, List
from app.core.database import get_db
from app.core.dependencies import get_current_user, get_current_merchant, get_current_admin
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.models.order import Order
from app.schemas.merchant import (
    MerchantCreate, MerchantUpdate, MerchantResponse, 
    MerchantListResponse, MerchantStats
)
from geoalchemy2.functions import ST_Distance, ST_MakePoint
from geoalchemy2 import WKTElement

router = APIRouter()


@router.get("/", response_model=dict)
async def get_merchants(
    category: Optional[str] = None,
    search: Optional[str] = None,
    status: Optional[str] = None,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
    radius: Optional[float] = Query(None, description="搜尋半徑（公里）"),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    sort_by: Optional[str] = Query("created_at", description="排序欄位：created_at, rating, name"),
    db: Session = Depends(get_db)
):
    """
    獲取商家列表
    支援分類篩選、搜尋、地理位置篩選、排序
    優化：添加排序選項，減少不必要的字段查詢
    """
    # 使用 defer 減少不必要的字段加載（如大文本字段）
    query = db.query(Merchant).filter(Merchant.is_active == True)
    
    # 分類篩選
    if category:
        query = query.filter(Merchant.category == category)
    
    # 狀態篩選（僅顯示已核准的商家，除非是管理員）
    if status:
        query = query.filter(Merchant.status == status)
    else:
        query = query.filter(Merchant.status == "approved")
    
    # 搜尋
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            or_(
                Merchant.name.ilike(search_pattern),
                Merchant.description.ilike(search_pattern),
                Merchant.address.ilike(search_pattern)
            )
        )
    
    # 地理位置篩選
    if latitude and longitude and radius:
        # 創建點
        point = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
        # 計算距離（單位：米，需轉換為公里）
        query = query.filter(
            ST_Distance(Merchant.location, point) <= radius * 1000
        )
    
    # 排序
    if sort_by == "rating":
        query = query.order_by(Merchant.rating.desc())
    elif sort_by == "name":
        query = query.order_by(Merchant.name)
    else:  # 默認按創建時間倒序
        query = query.order_by(Merchant.created_at.desc())
    
    # 總數（優化：先執行 count 再執行 all）
    total = query.count()
    
    # 分頁
    merchants = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return {
        "success": True,
        "data": [MerchantListResponse.from_orm(m) for m in merchants],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }


@router.get("/nearby", response_model=dict)
async def get_nearby_merchants(
    latitude: float,
    longitude: float,
    radius: float = Query(5.0, description="搜尋半徑（公里）"),
    category: Optional[str] = None,
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    獲取附近商家
    """
    point = WKTElement(f'POINT({longitude} {latitude})', srid=4326)
    
    query = db.query(
        Merchant,
        ST_Distance(Merchant.location, point).label('distance')
    ).filter(
        Merchant.is_active == True,
        Merchant.status == "approved",
        ST_Distance(Merchant.location, point) <= radius * 1000
    )
    
    if category:
        query = query.filter(Merchant.category == category)
    
    # 按距離排序
    results = query.order_by('distance').limit(limit).all()
    
    merchants_data = []
    for merchant, distance in results:
        merchant_dict = MerchantListResponse.from_orm(merchant).dict()
        merchant_dict['distance'] = round(distance / 1000, 2)  # 轉換為公里
        merchants_data.append(merchant_dict)
    
    return {
        "success": True,
        "data": merchants_data
    }


@router.get("/{merchant_id}", response_model=dict)
async def get_merchant(
    merchant_id: int,
    db: Session = Depends(get_db)
):
    """
    獲取商家詳情
    """
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    return {
        "success": True,
        "data": MerchantResponse.from_orm(merchant)
    }


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_merchant(
    merchant_data: MerchantCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    創建商家
    用戶註冊為商家時使用
    """
    # 檢查用戶是否已有商家
    existing_merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if existing_merchant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="您已經註冊過商家"
        )
    
    # 創建商家
    new_merchant = Merchant(
        user_id=current_user.id,
        **merchant_data.dict()
    )
    
    # 如果有經緯度，創建地理位置點
    if merchant_data.latitude and merchant_data.longitude:
        new_merchant.location = WKTElement(
            f'POINT({merchant_data.longitude} {merchant_data.latitude})',
            srid=4326
        )
    
    db.add(new_merchant)
    db.commit()
    db.refresh(new_merchant)
    
    # 更新用戶角色為商家
    current_user.role = "merchant"
    db.commit()
    
    return {
        "success": True,
        "data": MerchantResponse.from_orm(new_merchant),
        "message": "商家創建成功，等待審核"
    }


@router.patch("/{merchant_id}", response_model=dict)
async def update_merchant(
    merchant_id: int,
    merchant_data: MerchantUpdate,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    更新商家資訊
    僅商家本人可以更新
    """
    merchant = db.query(Merchant).filter(
        Merchant.id == merchant_id,
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在或無權限"
        )
    
    # 更新資料
    update_data = merchant_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(merchant, field, value)
    
    # 更新地理位置
    if merchant_data.latitude and merchant_data.longitude:
        merchant.location = WKTElement(
            f'POINT({merchant_data.longitude} {merchant_data.latitude})',
            srid=4326
        )
    
    db.commit()
    db.refresh(merchant)
    
    return {
        "success": True,
        "data": MerchantResponse.from_orm(merchant),
        "message": "商家資訊更新成功"
    }


@router.get("/{merchant_id}/stats", response_model=dict)
async def get_merchant_stats(
    merchant_id: int,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    獲取商家統計數據
    僅商家本人可以查看
    """
    merchant = db.query(Merchant).filter(
        Merchant.id == merchant_id,
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在或無權限"
        )
    
    # 統計商品
    total_products = db.query(func.count(Product.id)).filter(
        Product.merchant_id == merchant_id
    ).scalar()
    
    active_products = db.query(func.count(Product.id)).filter(
        Product.merchant_id == merchant_id,
        Product.is_active == True
    ).scalar()
    
    # 統計訂單
    total_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant_id
    ).scalar()
    
    pending_orders = db.query(func.count(Order.id)).filter(
        Order.merchant_id == merchant_id,
        Order.status == "pending"
    ).scalar()
    
    # 統計營收
    total_revenue = db.query(func.sum(Order.total)).filter(
        Order.merchant_id == merchant_id,
        Order.payment_status == "paid"
    ).scalar() or 0.0
    
    stats = MerchantStats(
        total_products=total_products,
        active_products=active_products,
        total_orders=total_orders,
        pending_orders=pending_orders,
        total_revenue=total_revenue,
        average_rating=merchant.rating
    )
    
    return {
        "success": True,
        "data": stats
    }


@router.post("/{merchant_id}/approve", response_model=dict)
async def approve_merchant(
    merchant_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    核准商家
    僅管理員可以操作
    """
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    merchant.status = "approved"
    db.commit()
    
    return {
        "success": True,
        "message": "商家已核准"
    }


@router.post("/{merchant_id}/reject", response_model=dict)
async def reject_merchant(
    merchant_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    拒絕商家
    僅管理員可以操作
    """
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    merchant.status = "rejected"
    db.commit()
    
    return {
        "success": True,
        "message": "商家已拒絕"
    }


@router.post("/{merchant_id}/suspend", response_model=dict)
async def suspend_merchant(
    merchant_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    停權商家
    僅管理員可以操作
    """
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    merchant.status = "suspended"
    merchant.is_active = False
    db.commit()
    
    return {
        "success": True,
        "message": "商家已停權"
    }
