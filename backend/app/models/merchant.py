from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from app.core.database import Base


class Merchant(Base):
    """商家模型"""
    __tablename__ = "merchants"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text)
    category = Column(String(50), index=True)  # 食、衣、住、行
    
    # 聯絡資訊
    phone = Column(String(20))
    email = Column(String(255))
    address = Column(String(500))
    
    # 地理位置
    latitude = Column(Float)
    longitude = Column(Float)
    location = Column(Geometry('POINT', srid=4326))  # PostGIS 地理位置
    
    # 營業資訊
    business_hours = Column(Text)  # JSON 格式儲存營業時間
    
    # 圖片
    logo_url = Column(String(500))
    cover_image_url = Column(String(500))
    images = Column(Text)  # JSON 格式儲存多張圖片
    
    # 評分
    rating = Column(Float, default=0.0)
    review_count = Column(Integer, default=0)
    
    # 狀態
    status = Column(String(20), default="pending", index=True)  # pending, approved, rejected, suspended
    is_active = Column(Boolean, default=True)
    
    # 訂閱方案
    subscription_plan = Column(String(20), default="basic")  # basic, premium, enterprise
    subscription_expires_at = Column(DateTime(timezone=True))
    
    # 時間戳記
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 關聯
    user = relationship("User", backref="merchant")
    products = relationship("Product", back_populates="merchant", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="merchant")
    reviews = relationship("Review", back_populates="merchant", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Merchant(id={self.id}, name='{self.name}', status='{self.status}')>"
