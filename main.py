from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from db import get_db, engine
from models import Base, ProductModel
from schemas import Product, ProductCreate, ProductUpdate, ProductResponse
from config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API",
    description="API for managing products",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
    max_age=3600,
)

@app.get(
        '/products',
        status_code=status.HTTP_200_OK,
        tags=["products"],
        summary="Get all products",
        description="Retrieve a list of all products in the database"
)
async def get_all_products(db: Session = Depends(get_db)) -> list[ProductResponse]:
    products = db.query(ProductModel).all()
    return products

@app.get(
        '/products/{product_id}',
        status_code=status.HTTP_200_OK,
        tags=["products"],
        summary="Get product by id"
)
async def get_product_by_product_id(product_id: int, db: Session = Depends(get_db)) -> ProductResponse:
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if not product: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product with id {product_id} not found.")
    return product

@app.post(
        '/products',
        status_code=status.HTTP_201_CREATED,
        tags=["products"],
        summary="Create new product"
)
async def add_product(data: ProductCreate, db: Session = Depends(get_db)) -> ProductResponse:
    new_product = ProductModel(**data.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@app.put(
        '/products/{product_id}',
        status_code=status.HTTP_200_OK,
        tags=["products"],
        summary="Update a product"
)
async def update_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)) -> ProductResponse:
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product with id {product_id} not found.")
    
    product.name = data.name
    product.description = data.description
    product.price = data.price
    product.quantity = data.quantity
    db.commit()
    db.refresh(product)
    return product
    
@app.delete(
        '/products/{product_id}',
        status_code=status.HTTP_204_NO_CONTENT,
        tags=["products"],
        summary="Delete a product"
)
async def delete_product(product_id: int, db: Session = Depends(get_db)) -> None:
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product with id {product_id} not found.")

    db.delete(product)
    db.commit()
    return product