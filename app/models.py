from sqlalchemy import Column, Integer, String, Float, ForeignKey, Enum, DateTime, func,Text
from .database import Base
from sqlalchemy.orm import relationship
import enum
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

class Suggestion(Base):
    __tablename__ = "suggestions"

    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String(100), index=True, nullable=False)
    advice = Column(Text, nullable=False)


class SeverityEnum(str, enum.Enum):
    mild = "mild"
    moderate = "moderate"
    severe = "severe"


class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    image_path = Column(String(255), nullable=False)
    disease = Column(String(100), nullable=False)
    severity = Column(Enum(SeverityEnum), nullable=False)
    confidence = Column(Float, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="predictions")


# Thêm quan hệ ở User:
User.predictions = relationship("Prediction", back_populates="user")