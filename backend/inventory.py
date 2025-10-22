from models import Category, Product
from database import session

def add_category(name, parent_id=None):
    cat = Category(name=name, parent_id=parent_id)
    session.add(cat)
    session.commit()
    print(f"✅ Category '{name}' added.")

def add_product(name, category_id, price, stock, gender=None, age_group=None):
    prod = Product(name=name, category_id=category_id, price=price, stock=stock, gender=gender, age_group=age_group)
    session.add(prod)
    session.commit()
    print(f"✅ Product '{name}' added.")

def list_products():
    products = session.query(Product).all()
    for p in products:
        cat_name = p.category.name if p.category else "None"
        print(f"[{p.id}] {p.name} | ₹{p.price} | Stock: {p.stock} | Category: {cat_name}")

def update_stock(product_id, qty_change):
    product = session.get(Product, product_id)
    if product:
        product.stock += qty_change
        session.commit()
        print(f"🔄 Stock updated for {product.name}: {product.stock}")
