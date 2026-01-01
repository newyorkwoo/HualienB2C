from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from app.core.config import settings
from app.core.database import get_db
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    """
    獲取當前登入用戶
    
    Args:
        token: JWT token
        db: 資料庫 session
    
    Returns:
        User: 當前用戶物件
    
    Raises:
        HTTPException: 認證失敗時拋出 401 錯誤
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="無法驗證憑證",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.id == int(user_id)).first()
    if user is None:
        raise credentials_exception
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="帳號已被停用"
        )
    
    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    獲取當前活躍用戶
    
    Args:
        current_user: 當前用戶
    
    Returns:
        User: 當前活躍用戶
    
    Raises:
        HTTPException: 用戶未啟用時拋出 403 錯誤
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="帳號未啟用"
        )
    return current_user


async def get_current_merchant(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    獲取當前商家用戶
    
    Args:
        current_user: 當前用戶
    
    Returns:
        User: 商家用戶
    
    Raises:
        HTTPException: 非商家用戶時拋出 403 錯誤
    """
    if current_user.role != "merchant":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="需要商家權限"
        )
    return current_user


async def get_current_admin(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    獲取當前管理員用戶
    
    Args:
        current_user: 當前用戶
    
    Returns:
        User: 管理員用戶
    
    Raises:
        HTTPException: 非管理員用戶時拋出 403 錯誤
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="需要管理員權限"
        )
    return current_user


def require_roles(*allowed_roles: str):
    """
    角色權限裝飾器工廠
    
    Args:
        allowed_roles: 允許的角色列表
    
    Returns:
        依賴函數
    """
    async def role_checker(current_user: User = Depends(get_current_active_user)) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"需要以下角色之一: {', '.join(allowed_roles)}"
            )
        return current_user
    
    return role_checker
