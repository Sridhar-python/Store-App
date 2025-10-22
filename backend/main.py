from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base
import crud
import schemas

app = FastAPI(title="Toy Store Management API")

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Category routes
@app.post("/categories/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db, name=category.name, parent_id=category.parent_id)

@app.get("/categories/", response_model=list[schemas.Category])
def list_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)

# Product routes
@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductBase, db: Session = Depends(get_db)):
    return crud.create_product(db, **product.dict())

@app.get("/products/", response_model=list[schemas.Product])
def list_products(db: Session = Depends(get_db)):
    return crud.get_products(db)

# Bill routes
@app.post("/bills/", response_model=schemas.Bill)
def create_bill(bill: schemas.BillBase, db: Session = Depends(get_db)):
    return crud.create_bill(db, **bill.dict())

@app.post("/bills/{bill_id}/items/")
def add_bill_item(bill_id: int, item: schemas.BillItemBase, db: Session = Depends(get_db)):
    return crud.add_bill_item(db, bill_id=bill_id, product_id=item.product_id, quantity=item.quantity)
