from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class OrderItemBase(BaseModel):
    """訂單項目基礎模型"""
    product_id: int
    quantity: int = Field(..., gt=0)
    specifications: Optional[str] = None


class OrderItemCreate(OrderItemBase):
    """訂單項目創建模型"""
    pass


class OrderItemResponse(BaseModel):
    """訂單項目響應模型"""
    id: int
    product_id: int
    product_name: str
    product_image: Optional[str]
    product_sku: Optional[str]
    price: float
    quantity: int
    subtotal: float
    specifications: Optional[str]
    
    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    """訂單基礎模型"""
    recipient_name: str = Field(..., min_length=1, max_length=100)
    recipient_phone: str = Field(..., min_length=1, max_length=20)
    recipient_address: str = Field(..., min_length=1, max_length=500)
    shipping_method: str
    payment_method: str
    invoice_type: Optional[str] = None
    tax_id: Optional[str] = None
    note: Optional[str] = None


class OrderCreate(OrderBase):
    """訂單創建模型"""
    items: List[OrderItemCreate]
    merchant_id: int


class OrderUpdate(BaseModel):
    """訂單更新模型"""
    status: Optional[str] = Field(None, pattern="^(pending|processing|shipping|completed|cancelled)$")
    payment_status: Optional[str] = Field(None, pattern="^(pending|paid|failed|refunded)$")
    tracking_number: Optional[str] = None
    cancel_reason: Optional[str] = None


class OrderResponse(OrderBase):
    """訂單響應模型"""
    id: int
    order_number: str
    user_id: int
    merchant_id: int
    subtotal: float
    shipping_fee: float
    discount: float
    total: float
    payment_status: str
    status: str
    items: List[OrderItemResponse]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):
    """訂單列表響應"""
    id: int
    order_number: str
    merchant_id: int
    recipient_name: str
    total: float
    payment_status: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class OrderStats(BaseModel):
    """訂單統計"""
    total_orders: int
    pending_orders: int
    processing_orders: int
    completed_orders: int
    cancelled_orders: int
    total_revenue: float
    average_order_value: float
