from fastapi import APIRouter, Depends, Header
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["authentication"])


class SignupRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=1, max_length=128)


@router.post("/signup")
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    return AuthService().signup(db, payload.full_name, payload.email, payload.password)


@router.post("/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    return AuthService().login(db, payload.email, payload.password)


@router.post("/logout")
def logout(authorization: str = Header(default=""), db: Session = Depends(get_db)):
    token = authorization.removeprefix("Bearer ").strip()
    if token:
        AuthService().logout(db, token)
    return {"status": "logged_out"}


@router.get("/me")
def me(authorization: str = Header(default=""), db: Session = Depends(get_db)):
    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        from fastapi import HTTPException
        raise HTTPException(status_code=401, detail="Please sign in.")
    user = AuthService().current_user(db, token)
    return {"user_id": user.user_id, "full_name": user.full_name, "email": user.email}
