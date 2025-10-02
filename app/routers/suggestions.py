from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Suggestion
from ..schemas import SuggestionOut
from .users import get_current_user

router = APIRouter(
    prefix="/suggestions",
    tags=["Suggestions"]
)

@router.get("/{disease}", response_model=SuggestionOut)
def get_suggestion(disease: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    suggestion = db.query(Suggestion).filter(Suggestion.disease_name == disease).first()
    if not suggestion:
        raise HTTPException(status_code=404, detail="No suggestion found for this disease")
    return suggestion