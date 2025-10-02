import shutil
import os
from datetime import datetime
from fastapi import APIRouter, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Prediction, SeverityEnum, User
from app.schemas import PredictionOut
from app.routers.auth import get_current_user
from app.utils.ai_model import is_skin, classify_skin

router = APIRouter(prefix="/predict", tags=["Predict"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/", response_model=PredictionOut)
async def create_prediction(
    file: UploadFile,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        # 1️⃣ Check ảnh có phải da không
        if not is_skin(file_path):
            raise HTTPException(status_code=400, detail="Ảnh không phải ảnh da")

        # 2️⃣ Phân loại bệnh + severity
        result = classify_skin(file_path)

        new_pred = Prediction(
            user_id=current_user.id,
            image_path=file_path,
            disease=result["disease"],
            severity=result["severity"],
            confidence=result["confidence"],
        )
        db.add(new_pred)
        db.commit()
        db.refresh(new_pred)

        return new_pred


@router.get("/history", response_model=list[PredictionOut])
def get_prediction_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Lấy lịch sử dự đoán của user hiện tại.
    """
    history = (
        db.query(Prediction)
        .filter(Prediction.user_id == current_user.id)
        .order_by(Prediction.created_at.desc())
        .all()
    )
    return history


@router.get("/{prediction_id}", response_model=PredictionOut)
def get_prediction_detail(
    prediction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Xem chi tiết 1 dự đoán theo ID.
    """
    pred = (
        db.query(Prediction)
        .filter(Prediction.id == prediction_id, Prediction.user_id == current_user.id)
        .first()
    )
    if not pred:
        raise HTTPException(status_code=404, detail="Prediction not found")

    return pred
