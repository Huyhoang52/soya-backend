from fastapi import FastAPI
from . import models
from .database import engine,Base
from .routers import auth, predict,users,suggestions

# Tạo bảng trong DB
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Soya API by Hoang")

# Gắn router
app.include_router(auth.router)
app.include_router(predict.router)
app.include_router(users.router)
app.include_router(suggestions.router)
@app.get("/")
def root():
    return {"message": "Welcome to Soya API 🚀"}
