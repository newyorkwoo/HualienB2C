#!/usr/bin/env python3
"""
後端 API 導入測試腳本
驗證所有模組是否可以正常導入
"""

import sys
from pathlib import Path

# 添加專案根目錄到 Python 路徑
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

def test_imports():
    """測試所有模組導入"""
    
    print("🔍 開始測試模組導入...\n")
    
    tests = [
        ("核心配置", "from app.core.config import settings"),
        ("資料庫", "from app.core.database import Base, get_db"),
        ("安全模組", "from app.core.security import verify_password, get_password_hash"),
        ("認證依賴", "from app.core.dependencies import get_current_user"),
        
        ("User 模型", "from app.models.user import User"),
        ("Merchant 模型", "from app.models.merchant import Merchant"),
        ("Product 模型", "from app.models.product import Product"),
        ("Order 模型", "from app.models.order import Order, OrderItem"),
        ("Review 模型", "from app.models.review import Review"),
        
        ("User Schemas", "from app.schemas.user import UserCreate, UserResponse"),
        ("Merchant Schemas", "from app.schemas.merchant import MerchantCreate, MerchantResponse"),
        ("Product Schemas", "from app.schemas.product import ProductCreate, ProductResponse"),
        ("Order Schemas", "from app.schemas.order import OrderCreate, OrderResponse"),
        ("Review Schemas", "from app.schemas.review import ReviewCreate, ReviewResponse"),
        
        ("Auth API", "from app.api.v1 import auth"),
        ("Users API", "from app.api.v1 import users"),
        ("Merchants API", "from app.api.v1 import merchants"),
        ("Products API", "from app.api.v1 import products"),
        ("Orders API", "from app.api.v1 import orders"),
        ("Reviews API", "from app.api.v1 import reviews"),
        
        ("主應用", "from app.main import app"),
    ]
    
    passed = 0
    failed = 0
    
    for name, import_stmt in tests:
        try:
            exec(import_stmt)
            print(f"✅ {name:<20} - 導入成功")
            passed += 1
        except Exception as e:
            print(f"❌ {name:<20} - 導入失敗: {str(e)}")
            failed += 1
    
    print(f"\n{'='*60}")
    print(f"測試結果: {passed} 個成功, {failed} 個失敗")
    print(f"{'='*60}\n")
    
    if failed == 0:
        print("🎉 所有模組導入測試通過！")
        return True
    else:
        print("⚠️  部分模組導入失敗，請檢查錯誤訊息")
        return False


def check_database_models():
    """檢查資料庫模型"""
    print("\n🔍 檢查資料庫模型...\n")
    
    try:
        from app.core.database import Base
        from app.models import User, Merchant, Product, Order, OrderItem, Review
        
        tables = Base.metadata.tables.keys()
        print(f"已註冊的資料表: {len(tables)} 個")
        for table in sorted(tables):
            print(f"  - {table}")
        
        print("\n✅ 資料庫模型檢查完成")
        return True
    except Exception as e:
        print(f"❌ 資料庫模型檢查失敗: {str(e)}")
        return False


def check_api_routes():
    """檢查 API 路由"""
    print("\n🔍 檢查 API 路由...\n")
    
    try:
        from app.main import app
        
        routes = []
        for route in app.routes:
            if hasattr(route, 'methods') and hasattr(route, 'path'):
                for method in route.methods:
                    if method != 'HEAD':
                        routes.append(f"{method:<7} {route.path}")
        
        print(f"已註冊的路由: {len(routes)} 個")
        
        # 按路徑分組顯示
        route_groups = {}
        for route in sorted(routes):
            method, path = route.split(maxsplit=1)
            prefix = path.split('/')[1:3]
            group = '/'.join(prefix) if len(prefix) >= 2 else 'root'
            
            if group not in route_groups:
                route_groups[group] = []
            route_groups[group].append(route)
        
        for group, group_routes in sorted(route_groups.items()):
            print(f"\n  {group}:")
            for route in group_routes:
                print(f"    {route}")
        
        print("\n✅ API 路由檢查完成")
        return True
    except Exception as e:
        print(f"❌ API 路由檢查失敗: {str(e)}")
        return False


if __name__ == "__main__":
    print("="*60)
    print("花蓮商家網 - 後端 API 測試")
    print("="*60)
    
    # 測試導入
    import_ok = test_imports()
    
    # 檢查資料庫模型
    models_ok = check_database_models()
    
    # 檢查 API 路由
    routes_ok = check_api_routes()
    
    # 總結
    print("\n" + "="*60)
    if import_ok and models_ok and routes_ok:
        print("🎉 所有測試通過！後端 API 已準備就緒！")
        print("="*60)
        print("\n下一步:")
        print("1. 執行資料庫遷移: alembic revision --autogenerate -m 'Initial'")
        print("2. 應用遷移: alembic upgrade head")
        print("3. 啟動伺服器: uvicorn app.main:app --reload")
        print("4. 訪問 API 文檔: http://localhost:8000/api/docs")
        sys.exit(0)
    else:
        print("❌ 部分測試失敗，請檢查錯誤訊息")
        print("="*60)
        sys.exit(1)
