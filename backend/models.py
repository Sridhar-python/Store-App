from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base, engine

# ---------------------------
# CATEGORY TABLE
# ---------------------------
class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    parent_id = Column(Integer, ForeignKey('categories.id'), nullable=True)

    # Relationships
    parent = relationship('Category', remote_side=[id], backref='children')
    products = relationship('Product', back_populates='category')
   
    

# ---------------------------
# PRODUCT TABLE
# ---------------------------
class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'))
    gender = Column(String)
    age_group = Column(String)
    price = Column(Float)
    stock = Column(Integer)

    category = relationship('Category', back_populates='products')
    bill_items = relationship('BillItem', back_populates='product')

# ---------------------------
# BILL TABLE
# ---------------------------
class Bill(Base):
    __tablename__ = 'bills'

    id = Column(Integer, primary_key=True)
    bill_no = Column(String, unique=True)
    customer_name = Column(String)
    phone = Column(String)
    total = Column(Float)
    date = Column(DateTime, default=datetime.now)

    items = relationship('BillItem', back_populates='bill')

# ---------------------------
# BILL ITEM TABLE
# ---------------------------
class BillItem(Base):
    __tablename__ = 'bill_items'

    id = Column(Integer, primary_key=True)
    bill_id = Column(Integer, ForeignKey('bills.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer)
    price = Column(Float)

    bill = relationship('Bill', back_populates='items')
    product = relationship('Product', back_populates='bill_items')

# ---------------------------
# CREATE TABLES
# ---------------------------
if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("✅ Database and all tables created successfully.")
