from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from api.dependencies import DBSession
from modules.auth.dependencies import get_current_user
from modules.users.model import User
from modules.products.schema import ProductCreate, ProductResponse, ProductUpdate, ProductDeleteResponse
from modules.products import service

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(data: ProductCreate, db: Session = DBSession, current_user: User = Depends(get_current_user)):
    return service.create_product(db, data)

@router.get("/", response_model=list[ProductResponse])
async def get_products(db: Session = DBSession):
    return service.get_all_products(db)

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: Session = DBSession):
    return service.get_product_by_id(db, product_id)

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, data: ProductUpdate, db: Session = DBSession, current_user: User = Depends(get_current_user)):
    return service.update_product(db, product_id, data)

@router.delete("/{product_id}", response_model=ProductDeleteResponse)
async def delete_product(product_id: int, db: Session = DBSession, current_user: User = Depends(get_current_user)):
    return service.delete_product(db, product_id)