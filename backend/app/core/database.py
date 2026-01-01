from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# 高並發資料庫引擎配置
engine = create_engine(
    settings.DATABASE_URL,
    # 連接池配置 - 支援高並發
    poolclass=QueuePool,
    pool_size=50,              # 基礎連接池大小（增加到 50）
    max_overflow=100,          # 最大溢出連接數（增加到 100）
    pool_pre_ping=True,        # 連接前檢查有效性
    pool_recycle=3600,         # 1小時後回收連接
    pool_timeout=30,           # 連接超時時間（秒）
    
    # 連接參數優化
    connect_args={
        "connect_timeout": 10,
        "options": "-c statement_timeout=30000"  # SQL 語句超時 30 秒
    },
    
    # 性能優化
    echo=settings.DEBUG,
    echo_pool=False,           # 生產環境關閉連接池日誌
    
    # 執行選項
    execution_options={
        "isolation_level": "READ COMMITTED"  # 使用讀已提交隔離級別，減少鎖競爭
    }
)


# 監聽連接池事件（用於調試）
@event.listens_for(engine, "connect")
def receive_connect(dbapi_conn, connection_record):
    """連接建立時的回調"""
    logger.debug("Database connection established")


@event.listens_for(engine, "checkout")
def receive_checkout(dbapi_conn, connection_record, connection_proxy):
    """從連接池取出連接時的回調"""
    logger.debug("Connection checked out from pool")


# 創建 SessionLocal 類別
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False  # 提交後不過期對象，減少額外查詢
)

# 創建 Base 類別
Base = declarative_base()


def get_db():
    """
    資料庫依賴注入
    用於 FastAPI 的 Depends
    
    使用 try-finally 確保連接正確釋放
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def get_db_connection_info():
    """
    獲取資料庫連接池資訊
    用於監控和調試
    """
    pool = engine.pool
    return {
        "pool_size": pool.size(),
        "checked_in": pool.checkedin(),
        "checked_out": pool.checkedout(),
        "overflow": pool.overflow(),
        "total_connections": pool.size() + pool.overflow()
    }
