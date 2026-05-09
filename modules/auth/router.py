from fastapi import APIRouter
from sqlalchemy.orm import Session

from api.dependencies import DBSession
from modules.auth.schema import UserLogin, TokenResponse
from modules.auth import service

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login/", response_model=TokenResponse, status_code=200)
async def login(data: UserLogin, db: Session = DBSession):
    return service.authenticate_user(db, data)