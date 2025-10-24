# Inventory Management System

A comprehensive web application for managing inventory across multiple warehouses for electronics vendors.

## Features

- **Role-based Access Control**: Admin, Manager, and Staff roles with different permissions
- **Product Management**: Create, edit, and manage products with SKU, price, and supplier association
- **Supplier Management**: Manage suppliers and track all products from each supplier
- **Warehouse Management**: Handle multiple warehouse locations and staff assignments
- **Inventory Tracking**: Real-time incoming/outgoing stock management with transaction history
- **Low Stock Alerts**: Dashboard alerts for out-of-stock and low-stock items
- **User Management**: Admin controls for user roles, warehouse assignments, and status
- **Reports**: Comprehensive inventory reports and analytics

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Initialize Database

```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 3. Create Admin User (Optional)

```bash
python
>>> from app import app, db
>>> from models import User
>>> with app.app_context():
...     admin = User(username='admin', email='admin@example.com', role='admin')
...     admin.set_password('admin123')
...     db.session.add(admin)
...     db.session.commit()
...     print("Admin user created!")
>>> exit()
```

### 4. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Default Credentials

- **Username**: admin
- **Password**: admin123

## Project Structure

```
.
├── app.py                 # Main Flask application
├── models.py             # Database models
├── requirements.txt      # Python dependencies
├── routes/               # Flask blueprints for different modules
│   ├── auth.py          # Authentication routes
│   ├── products.py      # Product management
│   ├── suppliers.py     # Supplier management
│   ├── warehouses.py    # Warehouse management
│   ├── inventory.py     # Inventory tracking
│   └── dashboard.py     # Dashboard and reports
└── templates/           # HTML templates
    ├── base.html        # Base template with navigation
    ├── auth/            # Login/Register pages
    ├── products/        # Product pages
    ├── suppliers/       # Supplier pages
    ├── warehouses/      # Warehouse pages
    ├── inventory/       # Inventory pages
    └── dashboard/       # Dashboard pages
```

## User Roles

### Admin
- Full system access
- User management
- Product and supplier management
- Warehouse management
- View all reports

### Manager
- Create and edit suppliers
- View all inventory across warehouses
- View reports
- Cannot manage users or system settings

### Staff
- Add/remove stock from assigned warehouse only
- View inventory in assigned warehouse
- Cannot manage products, suppliers, or warehouses

## Database Models

- **User**: System users with roles and warehouse assignments
- **Product**: Electronics items with SKU, price, and supplier
- **Supplier**: Product suppliers with contact information
- **Warehouse**: Storage locations with capacity tracking
- **Inventory**: Product quantities per warehouse
- **Transaction**: Incoming/outgoing stock records with user tracking

## Features in Detail

### Alert System
- Red alerts for out-of-stock items
- Yellow alerts for low-stock items (below minimum level)
- Green status for healthy inventory levels

### Transactions
- Complete audit trail of all inventory movements
- User and timestamp tracking for each transaction
- Searchable and filterable transaction history

### Reports
- Total inventory value calculations
- Warehouse-specific reports
- Stock level summaries

## Future Enhancements

- Barcode scanning for faster stock management
- Email notifications for low stock
- Export inventory to CSV/Excel
- Advanced analytics and forecasting
- Mobile app for warehouse staff
- Supplier performance metrics
