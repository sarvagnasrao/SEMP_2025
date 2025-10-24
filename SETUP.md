# Setup Guide - Inventory Management System

## Quick Start (5 minutes)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database

```bash
python init_db.py
```

This will:
- Create the SQLite database
- Set up all tables
- Create sample warehouses
- Create an admin user (username: `admin`, password: `admin123`)

### Step 3: Run the Application

```bash
python app.py
```

The app will start on `http://localhost:5000`

### Step 4: Login

1. Go to `http://localhost:5000`
2. Login with:
   - **Username**: admin
   - **Password**: admin123

## Detailed Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation Steps

#### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- Flask 2.3.2
- Flask-SQLAlchemy 3.0.5
- Flask-Login 0.6.2
- Werkzeug 2.3.6
- python-dotenv 1.0.0

#### 2. Configure Database

Edit `config.py` if you want to change database settings (optional):

```python
SQLALCHEMY_DATABASE_URI = 'sqlite:///inventory.db'  # SQLite database file
```

#### 3. Initialize Database and Create Admin User

Run the initialization script:

```bash
python init_db.py
```

This creates:
- `inventory.db` - SQLite database file
- All necessary tables
- Sample warehouses
- Admin user account

#### 4. Start the Application

```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

### First Time Setup Tasks

After logging in as admin:

#### 1. Create Suppliers
- Navigate to **Suppliers**
- Click **+ Add Supplier**
- Add your electronics suppliers

Example suppliers:
- Electronics Inc.
- Tech Components Ltd.
- Semiconductor Supply Co.

#### 2. Create Products
- Navigate to **Products**
- Click **+ Add Product**
- Select a supplier and fill in product details

Example products:
- Laptop (SKU: LAP-001)
- Monitor (SKU: MON-001)
- Keyboard (SKU: KEY-001)

#### 3. Create/Manage Warehouses
- Navigate to **Warehouses**
- Sample warehouses are pre-created
- You can edit or add more warehouses

#### 4. Manage Staff
- Navigate to **Users** (Admin only)
- Create new staff users
- Assign them to warehouses
- Set their roles

#### 5. Add Stock
- Navigate to **Inventory**
- Click **+ Incoming Stock**
- Select warehouse, product, and quantity
- Stock is now tracked

### User Roles and Permissions

#### Admin
- ✅ Create/edit/delete products
- ✅ Manage suppliers
- ✅ Create/manage warehouses
- ✅ Manage user accounts and roles
- ✅ View all inventory across warehouses
- ✅ View all reports

#### Manager
- ✅ View all inventory
- ✅ Create/edit suppliers
- ✅ View reports
- ❌ Cannot manage products or warehouses
- ❌ Cannot manage users

#### Staff
- ✅ Add/remove stock from assigned warehouse
- ✅ View transactions
- ✅ View inventory in their warehouse
- ❌ Cannot manage products/suppliers/warehouses
- ❌ Cannot access other warehouses

## Troubleshooting

### Issue: "No module named 'flask'"

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Database file not created

**Solution:**
```bash
python init_db.py
```

### Issue: Can't login

**Solutions:**
- Check username is `admin`
- Check password is `admin123`
- Verify database was initialized: `python init_db.py`

### Issue: Port 5000 already in use

**Solution:**
Edit `app.py` and change the port:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)
```

### Issue: Templates not found

**Solution:**
Make sure you're in the correct directory:
```bash
cd "d:\Users\Anon\Documents\SE MP 2"
python app.py
```

## Environment Setup (Optional)

Create a `.env` file for configuration:

```
FLASK_ENV=development
FLASK_APP=app.py
SECRET_KEY=your-secret-key-here
```

Load it in your shell before running:

**Windows CMD:**
```bash
set FLASK_ENV=development
python app.py
```

**Windows PowerShell:**
```powershell
$env:FLASK_ENV="development"
python app.py
```

**Linux/Mac:**
```bash
export FLASK_ENV=development
python app.py
```

## Project Structure

```
.
├── app.py                 # Main Flask app
├── models.py             # Database models
├── config.py             # Configuration
├── init_db.py           # Database initialization script
├── requirements.txt      # Python dependencies
├── routes/              # Flask blueprints
│   ├── auth.py
│   ├── products.py
│   ├── suppliers.py
│   ├── warehouses.py
│   ├── inventory.py
│   └── dashboard.py
└── templates/           # HTML templates
    ├── base.html
    ├── auth/
    ├── products/
    ├── suppliers/
    ├── warehouses/
    ├── inventory/
    └── dashboard/
```

## Features Available

- ✅ User authentication and role-based access
- ✅ Product management with suppliers
- ✅ Multi-warehouse inventory tracking
- ✅ Real-time low-stock and out-of-stock alerts
- ✅ Complete transaction history
- ✅ User and staff management
- ✅ Inventory reports
- ✅ Responsive web UI

## Next Steps

1. Create your suppliers
2. Add your products
3. Set up your warehouses and staff
4. Start managing inventory!

## Support

For issues or questions, check:
- `README.md` - Feature documentation
- `models.py` - Database structure
- `routes/` - API endpoints

## Security Notes

⚠️ **Important for Production:**
- Change `SECRET_KEY` in `config.py`
- Use PostgreSQL instead of SQLite
- Enable HTTPS
- Set `DEBUG = False`
- Use environment variables for sensitive data
