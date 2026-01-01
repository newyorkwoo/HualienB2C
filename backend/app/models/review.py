from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class Review(Base):
    """評價模型"""
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # 關聯
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    merchant_id = Column(Integer, ForeignKey("merchants.id"), index=True)
    product_id = Column(Integer, ForeignKey("products.id"), index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), index=True)
    
    # 評價內容
    rating = Column(Float, nullable=False)  # 1-5 星
    title = Column(String(200))
    content = Column(Text)
    images = Column(Text)  # JSON 格式儲存評價圖片
    
    # 商家回覆
    reply = Column(Text)
    replied_at = Column(DateTime(timezone=True))
    
    # 互動統計
    helpful_count = Column(Integer, default=0)  # 有幫助的數量
    
    # 狀態
    is_verified_purchase = Column(Boolean, default=False)  # 是否為已驗證購買
    is_visible = Column(Boolean, default=True)  # 是否顯示
    
    # 時間戳記
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 關聯
    user = relationship("User", backref="reviews")
    merchant = relationship("Merchant", back_populates="reviews")
    product = relationship("Product", back_populates="reviews")
    order = relationship("Order", backref="review")
    
    def __repr__(self):
        return f"<Review(id={self.id}, rating={self.rating}, user_id={self.user_id})>"
