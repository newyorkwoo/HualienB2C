from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """
    應用程式設定
    從環境變數讀取配置
    """
    
    # Database
    DATABASE_URL: str
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # CORS - 生產環境配置
    CORS_ORIGINS: str = "http://localhost:5173"
    CORS_ALLOW_PREVIEW: bool = True  # 允許 Netlify 預覽部署
    
    # Application
    APP_NAME: str = "花蓮商家網 API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development, staging, production
    
    # Security - JWT Token 安全選項
    TOKEN_AUDIENCE: str = "hualienb2c.com"  # 替換為您的域名
    TOKEN_ISSUER: str = "hualienb2c.com"
    
    # Rate Limiting
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_PER_MINUTE: int = 100
    
    # Redis（可選，用於快取）
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: str = ""
    
    # Google Maps
    GOOGLE_MAPS_API_KEY: str = ""

    
    @property
    def cors_origins_list(self) -> List[str]:
        """將 CORS origins 字串轉換為列表，支持 Netlify 預覽部署"""
        origins = [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
        
        # 生產環境添加 Netlify 預覽域名支持
        if self.CORS_ALLOW_PREVIEW and self.ENVIRONMENT == "production":
            origins.append("https://*.netlify.app")
        
        return origins
    
    @property
    def is_production(self) -> bool:
        """檢查是否為生產環境"""
        return self.ENVIRONMENT == "production"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 創建全局設定實例
settings = Settings()
