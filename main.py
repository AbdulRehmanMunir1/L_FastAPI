from fastapi import FastAPI, Depends
from models import Product, ProductCreate
from database import session, engine
import db_models 
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import List

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

db_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Hello World"}

products = [
    Product(id=1, name="Iphone", price=99, description="Iphone 17 pro.", category="Mobile"),
    Product(id=2, name="DELL", price=1299, description="Asus gaming laptop.", category="Laptop"),
    Product(id=3, name="Asus", price=1999, description="Asus gaming laptop.", category="Laptop"), 
    Product(id=4, name="Hp", price=920, description="Asus gaming laptop.", category="Laptop")
]



def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


# db init
def db_init():
    db = session()
    count = 0
    count = db.query(db_models.Product).count()
    if count == 0:
        for product in products:
            db.add(db_models.Product(**product.dict()))
        db.commit()
    
db_init()

@app.get("/products", response_model=List[Product])
def get_products(db: Session = Depends(get_db)):
    db_products = db.query(db_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(db: Session = Depends(get_db), id: int = 1):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if product:
        return product
    return {"message": "Product not found"}, 404


@app.post("/products")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = db_models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return {"message": "Product added successfully"}, 201


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if product:
        db.delete(product)
        db.commit()
        return {"message": f"Deleted product {id} successfully"}
    return {"message": "Product not found"}, 404


@app.put("/products/{id}")
def update_product(id: int, updated_product: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(db_models.Product).filter(db_models.Product.id == id).first()
    if product:
        for key, value in updated_product.dict().items():
            setattr(product, key, value)
        db.commit()
        db.refresh(product)
        return {"message": f"Updated product {id} successfully"}
    return {"message": "Product not found"}, 404
