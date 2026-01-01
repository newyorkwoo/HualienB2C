from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ReviewBase(BaseModel):
    """評價基礎模型"""
    rating: float = Field(..., ge=1, le=5)
    title: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = None
    images: Optional[str] = None


class ReviewCreate(ReviewBase):
    """評價創建模型"""
    merchant_id: Optional[int] = None
    product_id: Optional[int] = None
    order_id: Optional[int] = None


class ReviewUpdate(BaseModel):
    """評價更新模型"""
    rating: Optional[float] = Field(None, ge=1, le=5)
    title: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = None
    images: Optional[str] = None


class ReviewReply(BaseModel):
    """商家回覆模型"""
    reply: str


class ReviewResponse(ReviewBase):
    """評價響應模型"""
    id: int
    user_id: int
    merchant_id: Optional[int]
    product_id: Optional[int]
    order_id: Optional[int]
    reply: Optional[str]
    replied_at: Optional[datetime]
    helpful_count: int
    is_verified_purchase: bool
    is_visible: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ReviewStats(BaseModel):
    """評價統計"""
    total_reviews: int
    average_rating: float
    rating_distribution: dict  # {1: count, 2: count, ...}
    verified_purchase_count: int
