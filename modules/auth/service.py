from modules.auth.schema import UserLogin, TokenResponse
from modules.auth.security import verify_password, create_access_token
from modules.users.service import get_user_by_email
from sqlalchemy.orm import Session
from fastapi import HTTPException


def authenticate_user(db: Session, data: UserLogin) -> TokenResponse | None:
    user_db = get_user_by_email(db, data.email)
    if not user_db:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not verify_password(data.password, user_db.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    access_token = create_access_token({"sub": user_db.email})
    return TokenResponse(access_token=access_token)
    