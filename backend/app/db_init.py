from sqlalchemy.orm import Session
from . import models
from decimal import Decimal

def init_db(db: Session):
    # Check if we already have data
    if db.query(models.Product).first():
        return
    
    # Add sample products
    products = [
        models.Product(
            name="Laptop",
            description="High-performance laptop with 16GB RAM",
            price=Decimal("999.99"),
            category="Electronics",
            stock=50
        ),
        models.Product(
            name="Smartphone",
            description="Latest model with 5G support",
            price=Decimal("699.99"),
            category="Electronics",
            stock=100
        ),
        models.Product(
            name="Coffee Maker",
            description="Automatic drip coffee maker",
            price=Decimal("79.99"),
            category="Appliances",
            stock=30
        ),
        models.Product(
            name="Gaming Console",
            description="Next-gen gaming console with 1TB storage",
            price=Decimal("499.99"),
            category="Electronics",
            stock=25
        ),
        models.Product(
            name="Wireless Headphones",
            description="Noise-cancelling Bluetooth headphones",
            price=Decimal("199.99"),
            category="Electronics",
            stock=75
        ),
        models.Product(
            name="Smart Watch",
            description="Fitness tracking smartwatch with heart rate monitor",
            price=Decimal("299.99"),
            category="Electronics",
            stock=60
        ),
        models.Product(
            name="Blender",
            description="High-speed blender for smoothies",
            price=Decimal("89.99"),
            category="Appliances",
            stock=40
        ),
        models.Product(
            name="Air Fryer",
            description="Digital air fryer with multiple cooking modes",
            price=Decimal("129.99"),
            category="Appliances",
            stock=35
        ),
        models.Product(
            name="Robot Vacuum",
            description="Smart robot vacuum with mapping technology",
            price=Decimal("399.99"),
            category="Appliances",
            stock=20
        ),
        models.Product(
            name="Desk Chair",
            description="Ergonomic office chair with lumbar support",
            price=Decimal("249.99"),
            category="Furniture",
            stock=45
        ),
        models.Product(
            name="Bookshelf",
            description="Modern 5-tier bookshelf",
            price=Decimal("159.99"),
            category="Furniture",
            stock=30
        ),
        models.Product(
            name="Standing Desk",
            description="Electric height-adjustable desk",
            price=Decimal("449.99"),
            category="Furniture",
            stock=15
        )
    ]
    db.add_all(products)
    db.commit()
    
    # Add sample customers
    customers = [
        models.Customer(
            name="John Doe",
            email="john@example.com",
            phone="555-0100",
            address="123 Main St"
        ),
        models.Customer(
            name="Jane Smith",
            email="jane@example.com",
            phone="555-0101",
            address="456 Oak Ave"
        ),
        models.Customer(
            name="Michael Johnson",
            email="michael@example.com",
            phone="555-0102",
            address="789 Pine Rd"
        ),
        models.Customer(
            name="Sarah Williams",
            email="sarah@example.com",
            phone="555-0103",
            address="321 Maple Dr"
        ),
        models.Customer(
            name="David Brown",
            email="david@example.com",
            phone="555-0104",
            address="654 Cedar Ln"
        ),
        models.Customer(
            name="Emily Davis",
            email="emily@example.com",
            phone="555-0105",
            address="987 Birch St"
        )
    ]
    db.add_all(customers)
    db.commit()
    
    # Add sample orders
    orders = [
        models.Order(
            customer_id=1,
            total_amount=Decimal("1079.98"),
            status="completed"
        ),
        models.Order(
            customer_id=2,
            total_amount=Decimal("699.99"),
            status="completed"
        ),
        models.Order(
            customer_id=3,
            total_amount=Decimal("749.98"),
            status="processing"
        ),
        models.Order(
            customer_id=4,
            total_amount=Decimal("449.99"),
            status="completed"
        ),
        models.Order(
            customer_id=5,
            total_amount=Decimal("579.98"),
            status="processing"
        ),
        models.Order(
            customer_id=6,
            total_amount=Decimal("899.97"),
            status="pending"
        ),
        models.Order(
            customer_id=1,
            total_amount=Decimal("499.99"),
            status="completed"
        ),
        models.Order(
            customer_id=2,
            total_amount=Decimal("289.98"),
            status="completed"
        )
    ]
    for order in orders:
        db.add(order)
        db.commit()
    
    # Add order items
    order_items = [
        # First order (John Doe)
        models.OrderItem(
            order_id=1,
            product_id=1,
            quantity=1,
            unit_price=Decimal("999.99")
        ),
        models.OrderItem(
            order_id=1,
            product_id=3,
            quantity=1,
            unit_price=Decimal("79.99")
        ),
        # Second order (Jane Smith)
        models.OrderItem(
            order_id=2,
            product_id=2,
            quantity=1,
            unit_price=Decimal("699.99")
        ),
        # Third order (Michael Johnson)
        models.OrderItem(
            order_id=3,
            product_id=5,
            quantity=1,
            unit_price=Decimal("199.99")
        ),
        models.OrderItem(
            order_id=3,
            product_id=7,
            quantity=1,
            unit_price=Decimal("89.99")
        ),
        # Fourth order (Sarah Williams)
        models.OrderItem(
            order_id=4,
            product_id=12,
            quantity=1,
            unit_price=Decimal("449.99")
        ),
        # Fifth order (David Brown)
        models.OrderItem(
            order_id=5,
            product_id=8,
            quantity=1,
            unit_price=Decimal("129.99")
        ),
        models.OrderItem(
            order_id=5,
            product_id=10,
            quantity=1,
            unit_price=Decimal("249.99")
        ),
        # Sixth order (Emily Davis)
        models.OrderItem(
            order_id=6,
            product_id=6,
            quantity=3,
            unit_price=Decimal("299.99")
        ),
        # Seventh order (John Doe's second order)
        models.OrderItem(
            order_id=7,
            product_id=4,
            quantity=1,
            unit_price=Decimal("499.99")
        ),
        # Eighth order (Jane Smith's second order)
        models.OrderItem(
            order_id=8,
            product_id=7,
            quantity=1,
            unit_price=Decimal("89.99")
        ),
        models.OrderItem(
            order_id=8,
            product_id=8,
            quantity=1,
            unit_price=Decimal("129.99")
        )
    ]
    db.add_all(order_items)
    db.commit() 