from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class MerchantBase(BaseModel):
    """商家基礎模型"""
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    category: str = Field(..., pattern="^(食|衣|住|行)$")
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    business_hours: Optional[str] = None
    logo_url: Optional[str] = None
    cover_image_url: Optional[str] = None
    images: Optional[str] = None


class MerchantCreate(MerchantBase):
    """商家創建模型"""
    pass


class MerchantUpdate(BaseModel):
    """商家更新模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = Field(None, pattern="^(食|衣|住|行)$")
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    business_hours: Optional[str] = None
    logo_url: Optional[str] = None
    cover_image_url: Optional[str] = None
    images: Optional[str] = None


class MerchantResponse(MerchantBase):
    """商家響應模型"""
    id: int
    user_id: int
    rating: float
    review_count: int
    status: str
    is_active: bool
    subscription_plan: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class MerchantListResponse(BaseModel):
    """商家列表響應"""
    id: int
    user_id: int
    name: str
    category: str
    address: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    logo_url: Optional[str]
    cover_image_url: Optional[str]
    rating: float
    review_count: int
    status: str
    is_active: bool
    
    class Config:
        from_attributes = True


class MerchantStats(BaseModel):
    """商家統計"""
    total_products: int
    active_products: int
    total_orders: int
    pending_orders: int
    total_revenue: float
    average_rating: float
