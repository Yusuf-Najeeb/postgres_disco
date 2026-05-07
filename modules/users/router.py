from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from api.dependencies import DBSession
from modules.users.schema import UserCreate, UserResponse
from modules.users import service

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(data: UserCreate, db: Session = DBSession):
    return service.create_user(db, data)

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = DBSession):
    return service.get_user_by_id(db, user_id)

@router.patch("/{user_id}/deactivate", response_model=UserResponse)
async def deactivate_user(user_id: int, db: Session = DBSession):
    return service.deactivate_user(db, user_id)