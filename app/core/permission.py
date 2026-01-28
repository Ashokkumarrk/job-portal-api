from fastapi import Depends, HTTPException
from app.core.deps import get_current_user
from app.models.user import User

def require_roles(allowed_roles: list[int]):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role_id not in allowed_roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return current_user
    return role_checker
