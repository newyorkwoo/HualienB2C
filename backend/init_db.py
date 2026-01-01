#!/usr/bin/env python3
"""創建資料庫表和超級管理員帳號"""

from app.core.database import Base, engine, SessionLocal
from app.models.user import User
from app.models.merchant import Merchant
from app.models.product import Product
from app.models.order import Order, OrderItem
from app.models.review import Review
from app.core.security import get_password_hash

def create_tables():
    """創建所有資料庫表"""
    print("正在創建資料庫表...")
    Base.metadata.create_all(bind=engine)
    print("✅ 資料庫表創建成功！")

def create_admin():
    """創建超級管理員帳號"""
    db = SessionLocal()
    try:
        # 檢查是否已存在
        existing = db.query(User).filter(User.email == "admin@hualien.com").first()
        if not existing:
            admin = User(
                email="admin@hualien.com",
                password_hash=get_password_hash("admin123"),
                username="超級管理員",
                role="admin",
                is_active=True,
                is_verified=True
            )
            db.add(admin)
            db.commit()
            print("\n" + "=" * 50)
            print("✅ 超級管理者帳號創建成功！")
            print("=" * 50)
            print("")
            print("📧 Email:    admin@hualien.com")
            print("🔑 Password: admin123")
            print("👤 角色:     超級管理員 (admin)")
            print("")
            print("=" * 50)
            print("請訪問 http://localhost:5173 登入")
            print("=" * 50)
        else:
            print("\n" + "=" * 50)
            print("ℹ️  超級管理者帳號已存在")
            print("=" * 50)
            print("")
            print("📧 Email:    admin@hualien.com")
            print("🔑 Password: admin123")
            print("👤 角色:     超級管理員 (admin)")
            print("")
            print("=" * 50)
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    create_admin()
