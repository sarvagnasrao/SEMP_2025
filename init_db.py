from app import app, db
from models import User, Warehouse, Supplier, Product, Inventory

def init_database():
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("✓ Database tables created!")
        
        print("\nSetting up initial data...")
        
        if not Warehouse.query.first():
            warehouses = [
                Warehouse(name="Main Warehouse", location="Building A", city="New York", country="USA", capacity=10000),
                Warehouse(name="East Coast Hub", location="Building B", city="Boston", country="USA", capacity=5000),
                Warehouse(name="West Coast Hub", location="Building C", city="Los Angeles", country="USA", capacity=8000),
            ]
            for warehouse in warehouses:
                db.session.add(warehouse)
            db.session.commit()
            print("✓ Sample warehouses created!")
        
        if not User.query.filter_by(username='admin').first():
            admin = User(username='admin', email='admin@example.com', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            
            manager = User(username='manager', email='manager@example.com', role='manager')
            manager.set_password('manager123')
            db.session.add(manager)
            
            db.session.commit()
            print("✓ Users created!")
            print("  Admin - Username: admin | Password: admin123")
            print("  Manager - Username: manager | Password: manager123")
        
        if not Supplier.query.first():
            suppliers = [
                Supplier(name="TechCore Electronics", contact_person="John Smith", email="john@techcore.com", 
                        phone="+1-212-555-0001", address="123 Tech Street", city="New York", country="USA"),
                Supplier(name="Global Semiconductors", contact_person="Sarah Johnson", email="sarah@globalsemi.com",
                        phone="+1-408-555-0002", address="456 Silicon Valley", city="San Jose", country="USA"),
                Supplier(name="Future Components Ltd", contact_person="Michael Chen", email="michael@futurecomp.com",
                        phone="+44-20-7946-0958", address="789 Tech Park", city="London", country="UK"),
                Supplier(name="Asia Electronics Group", contact_person="Li Wei", email="li@asiaelectron.com",
                        phone="+86-10-1234-5678", address="999 Industrial Zone", city="Beijing", country="China"),
                Supplier(name="European Tech Supply", contact_person="Hans Mueller", email="hans@eutech.com",
                        phone="+49-30-555-0005", address="321 Innovation Drive", city="Berlin", country="Germany"),
            ]
            for supplier in suppliers:
                db.session.add(supplier)
            db.session.commit()
            print("✓ Sample suppliers created!")
        
        if not Product.query.first():
            suppliers = Supplier.query.all()
            warehouses = Warehouse.query.all()
            
            products_data = [
                {"name": "4K Smart TV 55-inch", "sku": "TV-4K-55", "supplier_idx": 0, "price": 599.99, "category": "Televisions"},
                {"name": "Laptop Pro 15 Intel i7", "sku": "LAP-PRO-15", "supplier_idx": 1, "price": 1299.99, "category": "Laptops"},
                {"name": "Wireless Keyboard & Mouse", "sku": "KBD-WLS-001", "supplier_idx": 2, "price": 89.99, "category": "Peripherals"},
                {"name": "27-inch Monitor Full HD", "sku": "MON-27FHD", "supplier_idx": 3, "price": 249.99, "category": "Monitors"},
                {"name": "SSD 1TB NVMe", "sku": "SSD-1TB-NV", "supplier_idx": 4, "price": 129.99, "category": "Storage"},
                {"name": "USB-C Hub Docking Station", "sku": "HUB-USBC", "supplier_idx": 0, "price": 79.99, "category": "Accessories"},
                {"name": "Mechanical Gaming Keyboard", "sku": "KBD-GAME-RGB", "supplier_idx": 1, "price": 159.99, "category": "Peripherals"},
                {"name": "Gaming Mouse with RGB", "sku": "MOUSE-GAME", "supplier_idx": 2, "price": 69.99, "category": "Peripherals"},
                {"name": "Wireless Charger Fast 30W", "sku": "CHG-WLS-30", "supplier_idx": 3, "price": 44.99, "category": "Accessories"},
                {"name": "Portable SSD 2TB External", "sku": "SSD-EXT-2TB", "supplier_idx": 4, "price": 199.99, "category": "Storage"},
            ]
            
            for prod_data in products_data:
                product = Product(
                    name=prod_data["name"],
                    sku=prod_data["sku"],
                    supplier_id=suppliers[prod_data["supplier_idx"]].id,
                    price=prod_data["price"],
                    category=prod_data["category"],
                    min_stock_level=10
                )
                db.session.add(product)
                db.session.flush()
                
                for warehouse in warehouses:
                    inventory = Inventory(product_id=product.id, warehouse_id=warehouse.id, quantity=0)
                    db.session.add(inventory)
            
            db.session.commit()
            print("✓ Sample products created!")
        
        print("\n✅ Database initialized successfully!")
        print("\nLogin Credentials:")
        print("━" * 50)
        print("ADMIN")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nMANAGER")
        print("  Username: manager")
        print("  Password: manager123")
        print("━" * 50)
        print("\n✓ Sample data included:")
        print("  - 5 Suppliers")
        print("  - 10 Products")
        print("  - 3 Warehouses")
        print("\nYou can now run: python app.py")

if __name__ == '__main__':
    init_database()
