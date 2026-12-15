import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import AuthSession, User


class AuthService:
    ITERATIONS = 390000

    @classmethod
    def hash_password(cls, password: str) -> str:
        salt = secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("ascii"), cls.ITERATIONS)
        return f"pbkdf2_sha256${cls.ITERATIONS}${salt}${digest.hex()}"

    @classmethod
    def verify_password(cls, password: str, stored_hash: str) -> bool:
        try:
            algorithm, iterations, salt, digest = stored_hash.split("$", 3)
            if algorithm != "pbkdf2_sha256":
                return False
            candidate = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt.encode("ascii"),
                int(iterations),
            ).hex()
            return hmac.compare_digest(candidate, digest)
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_password(password: str) -> None:
        if len(password) < 8:
            raise HTTPException(status_code=422, detail="Password must be at least 8 characters.")
        if not any(char.isupper() for char in password):
            raise HTTPException(status_code=422, detail="Password must contain an uppercase letter.")
        if not any(char.isdigit() for char in password):
            raise HTTPException(status_code=422, detail="Password must contain a number.")

    def signup(self, db: Session, full_name: str, email: str, password: str) -> dict:
        full_name = full_name.strip()
        email = email.strip().lower()
        if len(full_name) < 2:
            raise HTTPException(status_code=422, detail="Please enter your full name.")
        if "@" not in email or "." not in email:
            raise HTTPException(status_code=422, detail="Please enter a valid email address.")
        self.validate_password(password)

        existing = db.scalar(select(User).where(User.email == email))
        if existing:
            raise HTTPException(status_code=409, detail="An account already exists with this email.")

        user = User(full_name=full_name, email=email, password_hash=self.hash_password(password))
        db.add(user)
        db.commit()
        db.refresh(user)
        return self._create_session(db, user)

    def login(self, db: Session, email: str, password: str) -> dict:
        email = email.strip().lower()
        user = db.scalar(select(User).where(User.email == email))
        if not user or not self.verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password.",
            )
        return self._create_session(db, user)

    def _create_session(self, db: Session, user: User) -> dict:
        expires = datetime.now(timezone.utc) + timedelta(hours=24)
        auth_session = AuthSession(user_id=user.user_id, expires_at=expires)
        db.add(auth_session)
        db.commit()
        db.refresh(auth_session)
        return {
            "session_token": auth_session.session_id,
            "expires_at": expires.isoformat(),
            "user": {
                "user_id": user.user_id,
                "full_name": user.full_name,
                "email": user.email,
            },
        }

    def current_user(self, db: Session, session_token: str) -> User:
        auth_session = db.get(AuthSession, session_token)
        if not auth_session:
            raise HTTPException(status_code=401, detail="Your session is invalid. Please sign in again.")
        expires = auth_session.expires_at
        if expires.tzinfo is None:
            expires = expires.replace(tzinfo=timezone.utc)
        if expires <= datetime.now(timezone.utc):
            db.delete(auth_session)
            db.commit()
            raise HTTPException(status_code=401, detail="Your session has expired. Please sign in again.")
        user = db.get(User, auth_session.user_id)
        if not user:
            raise HTTPException(status_code=401, detail="Your account could not be found.")
        return user

    def logout(self, db: Session, session_token: str) -> None:
        auth_session = db.get(AuthSession, session_token)
        if auth_session:
            db.delete(auth_session)
            db.commit()
