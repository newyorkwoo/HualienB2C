import redis
from typing import Optional, Any, Callable
import json
import logging
import hashlib
from functools import wraps
from app.core.config import settings

logger = logging.getLogger(__name__)

# Redis 連接配置
try:
    redis_client = redis.Redis(
        host=getattr(settings, 'REDIS_HOST', 'localhost'),
        port=getattr(settings, 'REDIS_PORT', 6379),
        db=getattr(settings, 'REDIS_DB', 0),
        password=getattr(settings, 'REDIS_PASSWORD', None),
        decode_responses=True,
        socket_connect_timeout=5,
        socket_timeout=5,
        retry_on_timeout=True,
        health_check_interval=30
    )
    # 測試連接
    redis_client.ping()
    REDIS_AVAILABLE = True
    logger.info("Redis connection established")
except Exception as e:
    logger.warning(f"Redis not available: {e}")
    REDIS_AVAILABLE = False
    redis_client = None


class CacheService:
    """快取服務 - 優化版"""
    
    # 默認過期時間（秒）
    DEFAULT_EXPIRE = 300  # 5分鐘
    SHORT_EXPIRE = 60     # 1分鐘
    LONG_EXPIRE = 3600    # 1小時
    
    @staticmethod
    def generate_key(prefix: str, *args, **kwargs) -> str:
        """生成緩存鍵"""
        key_parts = [prefix] + [str(arg) for arg in args]
        if kwargs:
            key_parts.append(hashlib.md5(json.dumps(kwargs, sort_keys=True).encode()).hexdigest()[:8])
        return ":".join(key_parts)
    
    @staticmethod
    def get(key: str) -> Optional[str]:
        """獲取快取"""
        if not REDIS_AVAILABLE:
            return None
        try:
            return redis_client.get(key)
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None
    
    @staticmethod
    def set(key: str, value: str, expire: int = DEFAULT_EXPIRE):
        """設置快取"""
        if not REDIS_AVAILABLE:
            return False
        try:
            return redis_client.setex(key, expire, value)
        except Exception as e:
            logger.error(f"Cache set error: {e}")
            return False
    
    @staticmethod
    def delete(key: str):
        """刪除快取"""
        if not REDIS_AVAILABLE:
            return False
        try:
            return redis_client.delete(key)
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
            return False
    
    @staticmethod
    def get_json(key: str) -> Optional[dict]:
        """獲取 JSON 快取"""
        data = CacheService.get(key)
        if data:
            try:
                return json.loads(data)
            except:
                return None
        return None
    
    @staticmethod
    def set_json(key: str, value: dict, expire: int = 300):
        """設置 JSON 快取"""
        try:
            return CacheService.set(key, json.dumps(value), expire)
        except:
            return False
    
    @staticmethod
    def invalidate_pattern(pattern: str):
        """刪除符合模式的所有快取"""
        if not REDIS_AVAILABLE:
            return False
        try:
            keys = redis_client.keys(pattern)
            if keys:
                return redis_client.delete(*keys)
            return True
        except Exception as e:
            logger.error(f"Cache invalidate error: {e}")
            return False
    
    @staticmethod
    def cache_aside(key: str, fetch_func: Callable, expire: int = DEFAULT_EXPIRE) -> Any:
        """
        Cache-Aside 模式
        1. 先查緩存
        2. 緩存命中則返回
        3. 緩存未命中則調用 fetch_func 獲取數據並緩存
        """
        if not REDIS_AVAILABLE:
            return fetch_func()
        
        try:
            # 嘗試從緩存獲取
            cached = redis_client.get(key)
            if cached:
                return json.loads(cached)
            
            # 緩存未命中，獲取數據
            data = fetch_func()
            if data is not None:
                redis_client.setex(key, expire, json.dumps(data))
            return data
        except Exception as e:
            logger.error(f"Cache aside error: {e}")
            return fetch_func()


# 快取鍵生成器 - 優化版
class CacheKeys:
    """快取鍵管理"""
    
    PREFIX = {
        'merchant': 'mer',
        'product': 'prd',
        'order': 'ord',
        'user': 'usr'
    }
    
    @staticmethod
    def merchant_list(page: int, per_page: int, **filters) -> str:
        filter_str = "_".join([f"{k}_{v}" for k, v in sorted(filters.items()) if v])
        return f"{CacheKeys.PREFIX['merchant']}:list:p{page}_pp{per_page}_{filter_str}"
    
    @staticmethod
    def merchant_detail(merchant_id: int) -> str:
        return f"{CacheKeys.PREFIX['merchant']}:{merchant_id}"
    
    @staticmethod
    def product_list(page: int, per_page: int, **filters) -> str:
        filter_str = "_".join([f"{k}_{v}" for k, v in sorted(filters.items()) if v])
        return f"{CacheKeys.PREFIX['product']}:list:p{page}_pp{per_page}_{filter_str}"
    
    @staticmethod
    def product_detail(product_id: int) -> str:
        return f"{CacheKeys.PREFIX['product']}:{product_id}"
    
    @staticmethod
    def merchant_stats(merchant_id: int) -> str:
        return f"{CacheKeys.PREFIX['merchant']}:{merchant_id}:stats"
    
    @staticmethod
    def product_stats(product_id: int) -> str:
        return f"{CacheKeys.PREFIX['product']}:{product_id}:stats"


# 快取裝飾器
def cache_result(key_func, expire: int = CacheService.DEFAULT_EXPIRE):
    """快取結果裝飾器"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            # 生成快取鍵
            cache_key = key_func(*args, **kwargs)
            
            # 嘗試從快取獲取
            cached = CacheService.get_json(cache_key)
            if cached is not None:
                logger.debug(f"Cache hit: {cache_key}")
                return cached
            
            # 執行函數
            result = await func(*args, **kwargs)
            
            # 儲存到快取
            CacheService.set_json(cache_key, result, expire)
            logger.debug(f"Cache set: {cache_key}")
            
            return result
        return wrapper
    return decorator
