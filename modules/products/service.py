# modules/products/service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException

from modules.products.model import Product
from modules.products.schema import ProductCreate, ProductUpdate
from config import logger


def get_product_by_id(db: Session, product_id: int) -> Product:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def get_all_products(db: Session) -> list[Product]:
    return db.query(Product).all()


def create_product(db: Session, data: ProductCreate) -> Product:
    existing = db.query(Product).filter(Product.sku == data.sku).first()
    if existing:
        raise HTTPException(status_code=400, detail="Product with this SKU already exists")

    product = Product(
        name=data.name,
        category=data.category,
        sku=data.sku,
        price=data.price,
        stock_quantity=data.stock_quantity,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    logger.info(f"New product created: {product.id}")
    return product


def update_product(db: Session, product_id: int, data: ProductUpdate) -> Product:
    product = get_product_by_id(db, product_id)

    # Only update fields that were explicitly sent
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)
    logger.info(f"Product updated: {product.id}")
    return product


def delete_product(db: Session, product_id: int) -> dict:
    product = get_product_by_id(db, product_id)
    db.delete(product)
    db.commit()
    logger.info(f"Product deleted: {product_id}")
    return {"detail": "Product deleted successfully"}