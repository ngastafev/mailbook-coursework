from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select
from database import get_db
from models import User, UserResponse
from generator import generate_users

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(title="MailBook", lifespan=lifespan)

@app.get("/work_email/{login}", response_model=UserResponse)
async def get_email(login: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.login == login))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return UserResponse(login=user.login, email=user.email)

@app.get("/health")
async def health():
    return {"status": "ok"}
