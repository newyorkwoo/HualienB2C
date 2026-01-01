from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Product(Base):
    """商品模型"""
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    merchant_id = Column(Integer, ForeignKey("merchants.id"), nullable=False, index=True)
    
    # 基本資訊
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text)
    category = Column(String(50), index=True)
    
    # 價格與庫存
    price = Column(Float, nullable=False)
    original_price = Column(Float)  # 原價（用於顯示折扣）
    stock = Column(Integer, default=0)
    sku = Column(String(100), unique=True, index=True)
    
    # 圖片
    images = Column(Text)  # JSON 格式儲存多張圖片 URL
    thumbnail_url = Column(String(500))
    
    # 規格
    specifications = Column(Text)  # JSON 格式儲存商品規格
    
    # 統計
    sales_count = Column(Integer, default=0)
    view_count = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    review_count = Column(Integer, default=0)
    
    # 狀態
    is_active = Column(Boolean, default=True, index=True)
    is_featured = Column(Boolean, default=False)  # 是否為精選商品
    
    # 時間戳記
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 關聯
    merchant = relationship("Merchant", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product")
    reviews = relationship("Review", back_populates="product", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"
