from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """用戶基礎模型"""
    email: EmailStr
    username: Optional[str] = None
    phone: Optional[str] = None


class UserCreate(UserBase):
    """用戶創建模型"""
    password: str = Field(..., min_length=6, max_length=100)
    role: str = Field(default="customer", pattern="^(customer|merchant)$")


class UserResponse(UserBase):
    """用戶響應模型"""
    id: int
    role: str
    avatar_url: Optional[str] = None
    is_active: bool
    is_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    """Token 模型"""
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: int = 1800


class TokenData(BaseModel):
    """Token 資料模型"""
    user_id: Optional[int] = None
    role: Optional[str] = None
