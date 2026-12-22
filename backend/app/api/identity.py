import secrets
from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db
from app.core.security import DUMMY_HASH, hash_token, password_hasher, verify_csrf, verify_password
from app.models.identity import User, UserSession

router = APIRouter(tags=["identity"])
COOKIE = "royal_session"


class Credentials(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)


class Profile(BaseModel):
    id: str
    email: EmailStr
    locale: str


class SessionCreated(BaseModel):
    csrf_token: str


def current_session(request: Request, db: Session = Depends(get_db)) -> UserSession:
    token = request.cookies.get(COOKIE, "")
    session = db.get(UserSession, hash_token(token)) if token else None
    if session and session.expires_at.tzinfo is None:
        expires_at = session.expires_at.replace(tzinfo=UTC)
    else:
        expires_at = session.expires_at if session else None
    if not session or expires_at <= datetime.now(UTC):
        raise HTTPException(401, "authentication_required")
    return session


@router.post("/users", response_model=Profile, status_code=201)
def register(data: Credentials, db: Session = Depends(get_db)):
    user = User(
        email=str(data.email).strip().lower(), password_hash=password_hasher.hash(data.password)
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "email_unavailable") from None
    return Profile(id=user.id, email=user.email, locale=user.locale)


@router.post("/sessions", response_model=SessionCreated, status_code=201)
def login(data: Credentials, request: Request, response: Response, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == str(data.email).strip().lower()))
    valid = verify_password(user.password_hash if user else DUMMY_HASH, data.password)
    if not user or not valid:
        raise HTTPException(401, "invalid_credentials")
    old_token = request.cookies.get(COOKIE)
    if old_token:
        old_session = db.get(UserSession, hash_token(old_token))
        if old_session:
            db.delete(old_session)
    token, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
    settings = get_settings()
    db.add(
        UserSession(
            token_hash=hash_token(token),
            user_id=user.id,
            csrf_hash=hash_token(csrf),
            expires_at=datetime.now(UTC) + timedelta(hours=settings.session_hours),
        )
    )
    db.commit()
    response.set_cookie(
        COOKIE,
        token,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        max_age=settings.session_hours * 3600,
        path="/",
    )
    response.headers["Cache-Control"] = "no-store"
    return SessionCreated(csrf_token=csrf)


@router.get("/users/me", response_model=Profile)
def me(session: UserSession = Depends(current_session), db: Session = Depends(get_db)):
    user = db.get(User, session.user_id)
    if not user:
        raise HTTPException(401, "authentication_required")
    return Profile(id=user.id, email=user.email, locale=user.locale)


@router.delete("/sessions/current", status_code=204)
def logout(
    request: Request, session: UserSession = Depends(current_session), db: Session = Depends(get_db)
):
    if not verify_csrf(request.headers.get("X-CSRF-Token", ""), session.csrf_hash):
        raise HTTPException(403, "invalid_csrf")
    db.delete(session)
    db.commit()
    response = Response(status_code=204)
    response.delete_cookie(
        COOKIE, path="/", secure=get_settings().cookie_secure, httponly=True, samesite="lax"
    )
    return response
