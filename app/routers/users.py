from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, relationship
from ..database import get_db
from ..models import User
from .auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

# =========================
# GET CURRENT USER INFO
# =========================
@router.get("/me")
def read_users_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }

# Ví dụ quan hệ với bảng Prediction
predictions = relationship("Prediction", back_populates="user", cascade="all, delete")
