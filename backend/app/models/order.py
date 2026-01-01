from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from app.core.database import Base
import random
import string
from datetime import datetime


def generate_order_number():
    """生成訂單編號"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"ORD{timestamp}{random_str}"


class Order(Base):
    """訂單模型"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String(50), unique=True, nullable=False, index=True, default=generate_order_number)
    
    # 關聯
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    merchant_id = Column(Integer, ForeignKey("merchants.id"), nullable=False, index=True)
    
    # 金額
    subtotal = Column(Float, nullable=False)  # 小計
    shipping_fee = Column(Float, default=0.0)  # 運費
    discount = Column(Float, default=0.0)  # 折扣
    total = Column(Float, nullable=False)  # 總計
    
    # 收件資訊
    recipient_name = Column(String(100), nullable=False)
    recipient_phone = Column(String(20), nullable=False)
    recipient_address = Column(String(500), nullable=False)
    
    # 配送資訊
    shipping_method = Column(String(50))  # 宅配、超商取貨等
    tracking_number = Column(String(100))  # 物流追蹤號碼
    
    # 付款資訊
    payment_method = Column(String(50))  # 信用卡、ATM、貨到付款等
    payment_status = Column(String(20), default="pending", index=True)  # pending, paid, failed, refunded
    paid_at = Column(DateTime(timezone=True))
    
    # 發票資訊
    invoice_type = Column(String(20))  # 個人、公司
    invoice_number = Column(String(50))
    tax_id = Column(String(20))  # 統一編號
    
    # 訂單狀態
    status = Column(String(20), default="pending", index=True)  # pending, processing, shipping, completed, cancelled
    
    # 備註
    note = Column(Text)  # 訂單備註
    cancel_reason = Column(Text)  # 取消原因
    
    # 時間戳記
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True))
    cancelled_at = Column(DateTime(timezone=True))
    
    # 關聯
    user = relationship("User", backref="orders")
    merchant = relationship("Merchant", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Order(id={self.id}, order_number='{self.order_number}', status='{self.status}')>"


class OrderItem(Base):
    """訂單項目模型"""
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False, index=True)
    
    # 商品資訊（快照，避免商品資訊變更影響歷史訂單）
    product_name = Column(String(200), nullable=False)
    product_image = Column(String(500))
    product_sku = Column(String(100))
    
    # 價格與數量
    price = Column(Float, nullable=False)  # 購買時的價格
    quantity = Column(Integer, nullable=False)
    subtotal = Column(Float, nullable=False)  # 小計 = price * quantity
    
    # 規格
    specifications = Column(Text)  # JSON 格式儲存選擇的規格
    
    # 時間戳記
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 關聯
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")
    
    def __repr__(self):
        return f"<OrderItem(id={self.id}, product_name='{self.product_name}', quantity={self.quantity})>"
