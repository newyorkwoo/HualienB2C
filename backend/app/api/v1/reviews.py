from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from app.core.database import get_db
from app.core.dependencies import get_current_user, get_current_merchant
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.models.order import Order
from app.models.review import Review
from app.schemas.review import (
    ReviewCreate, ReviewUpdate, ReviewReply,
    ReviewResponse, ReviewStats
)

router = APIRouter()


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_review(
    review_data: ReviewCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    創建評價
    可以評價商家或商品
    """
    # 驗證至少要評價商家或商品其中之一
    if not review_data.merchant_id and not review_data.product_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="必須指定商家或商品"
        )
    
    # 如果有訂單 ID，驗證訂單
    is_verified_purchase = False
    if review_data.order_id:
        order = db.query(Order).filter(
            Order.id == review_data.order_id,
            Order.user_id == current_user.id
        ).first()
        
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="訂單不存在"
            )
        
        if order.status != "completed":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="只能評價已完成的訂單"
            )
        
        is_verified_purchase = True
    
    # 檢查是否已經評價過
    existing_review = db.query(Review).filter(
        Review.user_id == current_user.id,
        Review.merchant_id == review_data.merchant_id if review_data.merchant_id else None,
        Review.product_id == review_data.product_id if review_data.product_id else None
    ).first()
    
    if existing_review:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="您已經評價過了"
        )
    
    # 創建評價
    new_review = Review(
        user_id=current_user.id,
        merchant_id=review_data.merchant_id,
        product_id=review_data.product_id,
        order_id=review_data.order_id,
        rating=review_data.rating,
        title=review_data.title,
        content=review_data.content,
        images=review_data.images,
        is_verified_purchase=is_verified_purchase
    )
    
    db.add(new_review)
    db.flush()
    
    # 更新商家或商品的評分
    if review_data.merchant_id:
        merchant = db.query(Merchant).filter(
            Merchant.id == review_data.merchant_id
        ).first()
        if merchant:
            # 重新計算平均評分
            avg_rating = db.query(func.avg(Review.rating)).filter(
                Review.merchant_id == review_data.merchant_id,
                Review.is_visible == True
            ).scalar() or 0.0
            review_count = db.query(func.count(Review.id)).filter(
                Review.merchant_id == review_data.merchant_id,
                Review.is_visible == True
            ).scalar()
            
            merchant.rating = round(avg_rating, 2)
            merchant.review_count = review_count
    
    if review_data.product_id:
        product = db.query(Product).filter(
            Product.id == review_data.product_id
        ).first()
        if product:
            # 重新計算平均評分
            avg_rating = db.query(func.avg(Review.rating)).filter(
                Review.product_id == review_data.product_id,
                Review.is_visible == True
            ).scalar() or 0.0
            review_count = db.query(func.count(Review.id)).filter(
                Review.product_id == review_data.product_id,
                Review.is_visible == True
            ).scalar()
            
            product.rating = round(avg_rating, 2)
            product.review_count = review_count
    
    db.commit()
    db.refresh(new_review)
    
    return {
        "success": True,
        "data": ReviewResponse.from_orm(new_review),
        "message": "評價提交成功"
    }


@router.get("/", response_model=dict)
async def get_reviews(
    merchant_id: Optional[int] = None,
    product_id: Optional[int] = None,
    min_rating: Optional[float] = None,
    max_rating: Optional[float] = None,
    verified_only: bool = False,
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    獲取評價列表
    """
    query = db.query(Review).filter(Review.is_visible == True)
    
    # 商家篩選
    if merchant_id:
        query = query.filter(Review.merchant_id == merchant_id)
    
    # 商品篩選
    if product_id:
        query = query.filter(Review.product_id == product_id)
    
    # 評分範圍
    if min_rating is not None:
        query = query.filter(Review.rating >= min_rating)
    if max_rating is not None:
        query = query.filter(Review.rating <= max_rating)
    
    # 僅顯示已驗證購買
    if verified_only:
        query = query.filter(Review.is_verified_purchase == True)
    
    # 總數
    total = query.count()
    
    # 排序：最新的在前
    query = query.order_by(Review.created_at.desc())
    
    # 分頁
    reviews = query.offset((page - 1) * per_page).limit(per_page).all()
    
    return {
        "success": True,
        "data": [ReviewResponse.from_orm(r) for r in reviews],
        "pagination": {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page
        }
    }


@router.put("/{review_id}", response_model=dict)
async def update_review(
    review_id: int,
    review_data: ReviewUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    更新評價
    僅評價作者可以更新
    """
    review = db.query(Review).filter(
        Review.id == review_id,
        Review.user_id == current_user.id
    ).first()
    
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="評價不存在或無權限"
        )
    
    # 更新資料
    update_data = review_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(review, field, value)
    
    db.commit()
    db.refresh(review)
    
    # 如果評分改變，重新計算平均評分
    if review_data.rating is not None:
        if review.merchant_id:
            merchant = db.query(Merchant).filter(
                Merchant.id == review.merchant_id
            ).first()
            if merchant:
                avg_rating = db.query(func.avg(Review.rating)).filter(
                    Review.merchant_id == review.merchant_id,
                    Review.is_visible == True
                ).scalar() or 0.0
                merchant.rating = round(avg_rating, 2)
        
        if review.product_id:
            product = db.query(Product).filter(
                Product.id == review.product_id
            ).first()
            if product:
                avg_rating = db.query(func.avg(Review.rating)).filter(
                    Review.product_id == review.product_id,
                    Review.is_visible == True
                ).scalar() or 0.0
                product.rating = round(avg_rating, 2)
        
        db.commit()
    
    return {
        "success": True,
        "data": ReviewResponse.from_orm(review),
        "message": "評價更新成功"
    }


@router.delete("/{review_id}", response_model=dict)
async def delete_review(
    review_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    刪除評價
    僅評價作者可以刪除
    """
    review = db.query(Review).filter(
        Review.id == review_id,
        Review.user_id == current_user.id
    ).first()
    
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="評價不存在或無權限"
        )
    
    merchant_id = review.merchant_id
    product_id = review.product_id
    
    db.delete(review)
    db.commit()
    
    # 重新計算評分
    if merchant_id:
        merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
        if merchant:
            avg_rating = db.query(func.avg(Review.rating)).filter(
                Review.merchant_id == merchant_id,
                Review.is_visible == True
            ).scalar() or 0.0
            review_count = db.query(func.count(Review.id)).filter(
                Review.merchant_id == merchant_id,
                Review.is_visible == True
            ).scalar()
            merchant.rating = round(avg_rating, 2)
            merchant.review_count = review_count
    
    if product_id:
        product = db.query(Product).filter(Product.id == product_id).first()
        if product:
            avg_rating = db.query(func.avg(Review.rating)).filter(
                Review.product_id == product_id,
                Review.is_visible == True
            ).scalar() or 0.0
            review_count = db.query(func.count(Review.id)).filter(
                Review.product_id == product_id,
                Review.is_visible == True
            ).scalar()
            product.rating = round(avg_rating, 2)
            product.review_count = review_count
    
    db.commit()
    
    return {
        "success": True,
        "message": "評價刪除成功"
    }


@router.post("/{review_id}/reply", response_model=dict)
async def reply_review(
    review_id: int,
    reply_data: ReviewReply,
    current_user: User = Depends(get_current_merchant),
    db: Session = Depends(get_db)
):
    """
    商家回覆評價
    僅被評價的商家可以回覆
    """
    review = db.query(Review).filter(Review.id == review_id).first()
    
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="評價不存在"
        )
    
    # 獲取商家
    merchant = db.query(Merchant).filter(
        Merchant.user_id == current_user.id
    ).first()
    
    if not merchant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="商家不存在"
        )
    
    # 驗證是否為被評價的商家
    if review.merchant_id != merchant.id:
        # 如果是商品評價，檢查商品是否屬於該商家
        if review.product_id:
            product = db.query(Product).filter(
                Product.id == review.product_id,
                Product.merchant_id == merchant.id
            ).first()
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="無權限回覆此評價"
                )
        else:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="無權限回覆此評價"
            )
    
    # 添加回覆
    from datetime import datetime
    review.reply = reply_data.reply
    review.replied_at = datetime.utcnow()
    
    db.commit()
    db.refresh(review)
    
    return {
        "success": True,
        "data": ReviewResponse.from_orm(review),
        "message": "回覆成功"
    }


@router.get("/stats/summary", response_model=dict)
async def get_review_stats(
    merchant_id: Optional[int] = None,
    product_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """
    獲取評價統計
    """
    query = db.query(Review).filter(Review.is_visible == True)
    
    if merchant_id:
        query = query.filter(Review.merchant_id == merchant_id)
    
    if product_id:
        query = query.filter(Review.product_id == product_id)
    
    # 總評價數
    total_reviews = query.count()
    
    # 平均評分
    average_rating = query.with_entities(
        func.avg(Review.rating)
    ).scalar() or 0.0
    
    # 評分分佈
    rating_distribution = {}
    for i in range(1, 6):
        count = query.filter(Review.rating == i).count()
        rating_distribution[str(i)] = count
    
    # 已驗證購買數量
    verified_purchase_count = query.filter(
        Review.is_verified_purchase == True
    ).count()
    
    stats = ReviewStats(
        total_reviews=total_reviews,
        average_rating=round(average_rating, 2),
        rating_distribution=rating_distribution,
        verified_purchase_count=verified_purchase_count
    )
    
    return {
        "success": True,
        "data": stats
    }
