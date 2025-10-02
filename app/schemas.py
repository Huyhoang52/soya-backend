from pydantic import BaseModel, EmailStr, constr
from datetime import datetime
from enum import Enum

class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: constr(min_length=6, max_length=72)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        orm_mode = True

class SuggestionOut(BaseModel):
    id: int
    disease_name: str
    advice: str

    class Config:
        orm_mode = True

class SeverityEnum(str, Enum):
    mild = "mild"
    moderate = "moderate"
    severe = "severe"


class PredictionBase(BaseModel):
    disease: str
    severity: SeverityEnum
    confidence: float


class PredictionCreate(PredictionBase):
    image_path: str


class PredictionOut(PredictionBase):
    id: int
    image_path: str
    created_at: datetime

    class Config:
        orm_mode = True
class Token(BaseModel):
    access_token: str
    token_type: str