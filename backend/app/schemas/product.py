from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ProductBase(BaseModel):
    """商品基礎模型"""
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    category: str
    price: float = Field(..., gt=0)
    original_price: Optional[float] = Field(None, gt=0)
    stock: int = Field(default=0, ge=0)
    sku: Optional[str] = None
    images: Optional[str] = None
    thumbnail_url: Optional[str] = None
    specifications: Optional[str] = None
    is_featured: bool = False


class ProductCreate(ProductBase):
    """商品創建模型"""
    pass


class ProductUpdate(BaseModel):
    """商品更新模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    original_price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    sku: Optional[str] = None
    images: Optional[str] = None
    thumbnail_url: Optional[str] = None
    specifications: Optional[str] = None
    is_active: Optional[bool] = None
    is_featured: Optional[bool] = None


class ProductResponse(ProductBase):
    """商品響應模型"""
    id: int
    merchant_id: int
    sales_count: int
    view_count: int
    rating: float
    review_count: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ProductListResponse(BaseModel):
    """商品列表響應"""
    id: int
    merchant_id: int
    name: str
    category: str
    price: float
    original_price: Optional[float]
    stock: int
    images: Optional[str]
    thumbnail_url: Optional[str]
    rating: float
    review_count: int
    sales_count: int
    is_active: bool
    is_featured: bool
    
    class Config:
        from_attributes = True


class ProductStats(BaseModel):
    """商品統計"""
    total_views: int
    total_sales: int
    total_revenue: float
    average_rating: float
    stock_status: str  # in_stock, low_stock, out_of_stock
