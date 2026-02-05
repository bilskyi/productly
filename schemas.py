from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal

class ProductBase(BaseModel):
    """Base Product schema"""
    name: str = Field(min_length=1, max_length=255, description="Product name")
    description: str = Field(min_length=1, description="Product description")
    price: Decimal = Field(gt=0, decimal_places=2, description="Product price (must be positive)")
    quantity: int = Field(ge=0, description="Product quantity (must be non-negative)")


class ProductCreate(ProductBase):
    """Shema for creating a new product"""
    pass


class ProductUpdate(ProductBase):
    """Shema for updating product"""
    name: Optional[str] = Field(min_length=1, max_length=255, description="Product name")
    description: Optional[str] = Field(min_length=1, description="Product description")
    price: Optional[Decimal] = Field(gt=0, decimal_places=2, description="Product price (must be positive)")
    quantity: Optional[int] = Field(ge=0, description="Product quantity (must be non-negative)")


class Product(BaseModel):
    """Legacy schema for backward compatibility"""
    id: int


class ProductResponse(ProductBase):
    """Schema for product responses"""
    id: int = Field(..., description="Product ID")

    class Config:
        from_attributes = True