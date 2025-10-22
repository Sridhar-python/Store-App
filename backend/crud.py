from sqlalchemy.orm import Session
from models import Category, Product, Bill, BillItem
from datetime import datetime

# Category CRUD
def create_category(db: Session, name: str, parent_id=None):
    category = Category(name=name, parent_id=parent_id)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

def get_categories(db: Session):
    return db.query(Category).all()

# Product CRUD
def create_product(db: Session, **kwargs):
    product = Product(**kwargs)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_products(db: Session):
    return db.query(Product).all()

# Bill CRUD
def create_bill(db: Session, bill_no: str, customer_name: str, phone: str):
    bill = Bill(bill_no=bill_no, customer_name=customer_name, phone=phone, total=0, date=datetime.now())
    db.add(bill)
    db.commit()
    db.refresh(bill)
    return bill

def add_bill_item(db: Session, bill_id: int, product_id: int, quantity: int):
    bill = db.query(Bill).filter_by(id=bill_id).first()
    product = db.query(Product).filter_by(id=product_id).first()
    price = product.price * quantity
    item = BillItem(bill_id=bill.id, product_id=product.id, quantity=quantity, price=price)
    bill.total += price
    db.add(item)
    db.commit()
    return item
