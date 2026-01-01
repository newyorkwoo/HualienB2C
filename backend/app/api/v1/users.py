from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from app.core.database import get_db
from app.core.dependencies import get_current_user, get_current_admin
from app.models.user import User
from app.models.merchant import Merchant
from app.schemas.user import UserResponse

router = APIRouter()


@router.get("/me", response_model=dict)
async def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    """
    獲取當前用戶資訊
    """
    return {
        "success": True,
        "data": UserResponse.from_orm(current_user)
    }


@router.get("/", response_model=dict)
async def get_users(
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    search: Optional[str] = None,
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    獲取用戶列表
    僅管理員可用
    """
    query = db.query(User)
    
    # 角色篩選
    if role:
        query = query.filter(User.role == role)
    
    # 狀態篩選
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
    
    # 搜尋
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            (User.email.ilike(search_pattern)) |
            (User.username.ilike(search_pattern))
        )
    
    # 總數
    total = query.count()
    
    # 排序
    query = query.order_by(User.created_at.desc())
    
    # 分頁
    users = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return {
        "success": True,
        "data": [UserResponse.from_orm(u) for u in users],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }


@router.get("/{user_id}", response_model=dict)
async def get_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    獲取用戶詳情
    僅管理員可用
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用戶不存在"
        )
    
    return {
        "success": True,
        "data": UserResponse.from_orm(user)
    }


@router.patch("/{user_id}/role", response_model=dict)
async def update_user_role(
    user_id: int,
    role: str,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    更新用戶角色
    僅管理員可用
    """
    if role not in ["customer", "merchant", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="無效的角色"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用戶不存在"
        )
    
    user.role = role
    db.commit()
    
    return {
        "success": True,
        "message": f"用戶角色已更新為 {role}"
    }


@router.post("/{user_id}/suspend", response_model=dict)
async def suspend_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    停用用戶
    僅管理員可用
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用戶不存在"
        )
    
    if user.role == "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="無法停用管理員帳號"
        )
    
    user.is_active = False
    
    # 如果是商家，同時停用商家
    if user.role == "merchant":
        merchant = db.query(Merchant).filter(
            Merchant.user_id == user_id
        ).first()
        if merchant:
            merchant.is_active = False
            merchant.status = "suspended"
    
    db.commit()
    
    return {
        "success": True,
        "message": "用戶已停用"
    }


@router.post("/{user_id}/activate", response_model=dict)
async def activate_user(
    user_id: int,
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    啟用用戶
    僅管理員可用
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用戶不存在"
        )
    
    user.is_active = True
    
    # 如果是商家，同時啟用商家
    if user.role == "merchant":
        merchant = db.query(Merchant).filter(
            Merchant.user_id == user_id
        ).first()
        if merchant:
            merchant.is_active = True
            if merchant.status == "suspended":
                merchant.status = "approved"
    
    db.commit()
    
    return {
        "success": True,
        "message": "用戶已啟用"
    }


@router.get("/stats/summary", response_model=dict)
async def get_user_stats(
    current_user: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    """
    獲取用戶統計
    僅管理員可用
    """
    # 總用戶數
    total_users = db.query(func.count(User.id)).scalar()
    
    # 各角色用戶數
    customers = db.query(func.count(User.id)).filter(
        User.role == "customer"
    ).scalar()
    
    merchants = db.query(func.count(User.id)).filter(
        User.role == "merchant"
    ).scalar()
    
    admins = db.query(func.count(User.id)).filter(
        User.role == "admin"
    ).scalar()
    
    # 活躍用戶數
    active_users = db.query(func.count(User.id)).filter(
        User.is_active == True
    ).scalar()
    
    # 已驗證用戶數
    verified_users = db.query(func.count(User.id)).filter(
        User.is_verified == True
    ).scalar()
    
    return {
        "success": True,
        "data": {
            "total_users": total_users,
            "customers": customers,
            "merchants": merchants,
            "admins": admins,
            "active_users": active_users,
            "verified_users": verified_users
        }
    }
