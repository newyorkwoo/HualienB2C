from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1 import auth, merchants, products, orders, users, reviews

# 創建 FastAPI 應用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="花蓮商家網 - 整合地圖導航、線上購物、商家管理的綜合平台",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# 配置 CORS - 動態配置允許的來源
allowed_origins = settings.cors_origins_list

# 開發環境添加本地開發域名
if not settings.is_production:
    allowed_origins.extend([
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174"
    ])

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Requested-With"],
    expose_headers=["Content-Range", "X-Total-Count"],
    max_age=3600,
)

# 安全 Headers 中間件
@app.middleware("http")
async def add_security_headers(request, call_next):
    """添加安全 Headers 到所有回應"""
    response = await call_next(request)
    
    # 基本安全 Headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    
    # 生產環境啟用 HSTS
    if settings.is_production:
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    
    return response


# 註冊路由
app.include_router(auth.router, prefix="/api/v1/auth", tags=["認證"])
app.include_router(users.router, prefix="/api/v1/users", tags=["用戶"])
app.include_router(merchants.router, prefix="/api/v1/merchants", tags=["商家"])
app.include_router(products.router, prefix="/api/v1/products", tags=["商品"])
app.include_router(orders.router, prefix="/api/v1/orders", tags=["訂單"])
app.include_router(reviews.router, prefix="/api/v1/reviews", tags=["評價"])


@app.get("/")
async def root():
    """根路徑"""
    return {
        "message": "歡迎使用花蓮商家網 API",
        "version": settings.APP_VERSION,
        "docs": "/api/docs"
    }


@app.get("/health")
async def health_check():
    """健康檢查端點"""
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
