from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.security import hash_password, verify_password, create_token
from app.core.config import settings
from app.core.deps import get_db
from app.models.user import User
from app.schemas.auth import RegisterIn, TokenOut
from uuid import uuid4


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenOut)
def register(payload: RegisterIn, db: Session = Depends(get_db)):
    exists = db.query(User).filter(User.email == payload.email).first()
    if exists:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(id=uuid4(), email=payload.email, password_hash=hash_password(payload.password), full_name=payload.full_name)
    db.add(user)
    db.commit()
    token = create_token(str(user.id), settings.jwt_secret, settings.jwt_expire_minutes)
    return TokenOut(access_token=token)


@router.post("/login", response_model=TokenOut)
def login(payload: RegisterIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token(str(user.id), settings.jwt_secret, settings.jwt_expire_minutes)
    return TokenOut(access_token=token)
