from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ProductCreate(BaseModel):
    name: str
    category: str
    sku: str
    price: float
    stock_quantity: int


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    stock_quantity: Optional[int] = None
    is_active: Optional[bool] = None



class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    sku: str
    price: float
    stock_quantity: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}

class ProductDeleteResponse(BaseModel):
    detail: str