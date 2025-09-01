from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    description: str
    category: str

class Product(ProductCreate):
    id: int

    class Config:
        orm_mode = True
