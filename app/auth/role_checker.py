from fastapi import Depends, HTTPException, status
from app.dependencies import get_current_user


def role_required(role: str):
    def checker(current_user=Depends(get_current_user)):
        if current_user.role != role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied"
            )
        return current_user

    return checker