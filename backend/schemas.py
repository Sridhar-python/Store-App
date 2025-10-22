from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CategoryBase(BaseModel):
    name: str
    parent_id: Optional[int] = None

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int
    class Config:
        orm_mode = True

class ProductBase(BaseModel):
    name: str
    category_id: int
    gender: str
    age_group: str
    price: float
    stock: int

class Product(ProductBase):
    id: int
    class Config:
        orm_mode = True

class BillItemBase(BaseModel):
    product_id: int
    quantity: int

class BillBase(BaseModel):
    bill_no: str
    customer_name: str
    phone: str

class Bill(BillBase):
    id: int
    total: float
    date: datetime
    class Config:
        orm_mode = True
