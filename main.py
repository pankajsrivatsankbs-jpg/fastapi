from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, get_db, Base
from models import Product
from schemas import ProductCreate, ProductResponse
from typing import List

Base.metadata.create_all(engine)

app = FastAPI()

# reusable dependency
def get_product_or_404(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="product not found")
    return product

# CREATE
@app.post("/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# READ ALL
@app.get("/products", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

# READ ONE
@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product: Product = Depends(get_product_or_404)):
    return product

# UPDATE
@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(
    data: ProductCreate,
    product: Product = Depends(get_product_or_404),
    db: Session = Depends(get_db)
):
    product.name     = data.name
    product.category = data.category
    product.price    = data.price
    product.stock    = data.stock
    db.commit()
    db.refresh(product)
    return product

# DELETE
@app.delete("/products/{product_id}")
def delete_product(
    product: Product = Depends(get_product_or_404),
    db: Session = Depends(get_db)
):
    db.delete(product)
    db.commit()
    return {"message": f"product {product.id} deleted"}

