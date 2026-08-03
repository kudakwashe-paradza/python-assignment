from decimal import Decimal
from datetime import datetime
from database import SessionLocal, engine, Base
import apps.models as models


Base.metadata.create_all(bind=engine)

def seed_database():
    db = SessionLocal()
    try:
        print("🌱 Seeding database with test data...")

       
        cat_electronics = models.Category(category_name="Electronics", description="Gadgets and devices")
        cat_groceries = models.Category(category_name="Groceries", description="Daily food and household items")
        db.add_all([cat_electronics, cat_groceries])
        db.commit()

     
        sup_tech = models.Supplier(
            company_name="TechCorp Supplies",
            contact_name="John Doe",
            email="contact@techcorp.com",
            phone_number="+1234567890"
        )
        sup_foods = models.Supplier(
            company_name="FreshFoods Ltd",
            contact_name="Jane Smith",
            email="sales@freshfoods.com",
            phone_number="+0987654321"
        )
        db.add_all([sup_tech, sup_foods])
        db.commit()

        # 3. Products
        prod_mouse = models.Product(
            product_name="Wireless Mouse",
            sku="ELEC-001",
            price=Decimal("25.50"),
            stock_quantity=50,
            category_id=cat_electronics.category_id,
            supplier_id=sup_tech.supplier_id
        )
        prod_keyboard = models.Product(
            product_name="Mechanical Keyboard",
            sku="ELEC-002",
            price=Decimal("75.00"),
            stock_quantity=30,
            category_id=cat_electronics.category_id,
            supplier_id=sup_tech.supplier_id
        )
        prod_coffee = models.Product(
            product_name="Organic Coffee Beans 500g",
            sku="GROC-001",
            price=Decimal("12.00"),
            stock_quantity=100,
            category_id=cat_groceries.category_id,
            supplier_id=sup_foods.supplier_id
        )
        db.add_all([prod_mouse, prod_keyboard, prod_coffee])
        db.commit()

        # 4. Users (Cashiers / Managers)
        user_admin = models.User(
            employee_code="EMP001",
            first_name="Alice",
            last_name="Manager",
            role="Admin",
            password_hash="hashed_secret_password_1",
            is_active=True
        )
        user_cashier = models.User(
            employee_code="EMP002",
            first_name="Bob",
            last_name="Cashier",
            role="Cashier",
            password_hash="hashed_secret_password_2",
            is_active=True
        )
        db.add_all([user_admin, user_cashier])
        db.commit()

        # 5. Customers
        customer_1 = models.Customer(
            first_name="Charlie",
            last_name="Brown",
            email="charlie@example.com",
            phone_number="+1122334455"
        )
        customer_2 = models.Customer(
            first_name="Diana",
            last_name="Prince",
            email="diana@example.com",
            phone_number="+5544332211"
        )
        db.add_all([customer_1, customer_2])
        db.commit()

        # 6. Sale
        sale_1 = models.Sale(
            customer_id=customer_1.customer_id,
            user_id=user_cashier.user_id,
            subtotal_amount=Decimal("100.50"),
            tax_amount=Decimal("10.05"),
            discount_applied=Decimal("0.00"),
            total_amount=Decimal("110.55")
        )
        db.add(sale_1)
        db.commit()

        # 7. Sale Items
        item_1 = models.SaleItem(
            sale_id=sale_1.sale_id,
            product_id=prod_mouse.product_id,
            quantity_sold=1,
            unit_price=Decimal("25.50"),
            subtotal=Decimal("25.50")
        )
        item_2 = models.SaleItem(
            sale_id=sale_1.sale_id,
            product_id=prod_keyboard.product_id,
            quantity_sold=1,
            unit_price=Decimal("75.00"),
            subtotal=Decimal("75.00")
        )
        db.add_all([item_1, item_2])

        # 8. Payment
        payment_1 = models.Payment(
            sale_id=sale_1.sale_id,
            amount_paid=Decimal("110.55"),
            payment_method="Card"
        )
        db.add(payment_1)

        # 9. Receipt
        receipt_1 = models.Receipt(
            sale_id=sale_1.sale_id,
            receipt_number="REC-2026-0001",
            notes="Thank you for shopping!"
        )
        db.add(receipt_1)

        db.commit()
        print("✅ Database successfully populated with test data!")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()