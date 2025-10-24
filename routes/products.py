from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from models import db, Product, Supplier, Inventory, Warehouse, Transaction

products_bp = Blueprint('products', __name__, url_prefix='/products')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin():
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard.home'))
        return f(*args, **kwargs)
    return decorated_function

@products_bp.route('/', methods=['GET'])
@login_required
def list_products():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    
    query = Product.query
    if search:
        query = query.filter(Product.name.ilike(f'%{search}%') | Product.sku.ilike(f'%{search}%'))
    
    products = query.paginate(page=page, per_page=10)
    return render_template('products/list.html', products=products, search=search)

@products_bp.route('/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_product():
    suppliers = Supplier.query.filter_by(is_active=True).all()
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    
    if request.method == 'POST':
        name = request.form.get('name')
        sku = request.form.get('sku')
        description = request.form.get('description')
        supplier_id = request.form.get('supplier_id', type=int)
        price = request.form.get('price', type=float)
        min_stock = request.form.get('min_stock', type=int)
        category = request.form.get('category')
        
        if not all([name, sku, supplier_id, price]):
            flash('Required fields missing', 'danger')
            return redirect(url_for('products.create_product'))
        
        if Product.query.filter_by(sku=sku).first():
            flash('SKU already exists', 'danger')
            return redirect(url_for('products.create_product'))
        
        product = Product(
            name=name,
            sku=sku,
            description=description,
            supplier_id=supplier_id,
            price=price,
            min_stock_level=min_stock or 10,
            category=category
        )
        db.session.add(product)
        db.session.flush()
        
        for warehouse in warehouses:
            inventory = Inventory(product_id=product.id, warehouse_id=warehouse.id, quantity=0)
            db.session.add(inventory)
        
        db.session.commit()
        flash('Product created successfully', 'success')
        return redirect(url_for('products.list_products'))
    
    return render_template('products/create.html', suppliers=suppliers)

@products_bp.route('/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    product = Product.query.get_or_404(product_id)
    suppliers = Supplier.query.filter_by(is_active=True).all()
    
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.sku = request.form.get('sku')
        product.description = request.form.get('description')
        product.supplier_id = request.form.get('supplier_id', type=int)
        product.price = request.form.get('price', type=float)
        product.min_stock_level = request.form.get('min_stock', type=int) or 10
        product.category = request.form.get('category')
        
        db.session.commit()
        flash('Product updated successfully', 'success')
        return redirect(url_for('products.list_products'))
    
    return render_template('products/edit.html', product=product, suppliers=suppliers)

@products_bp.route('/<int:product_id>/view')
@login_required
def view_product(product_id):
    product = Product.query.get_or_404(product_id)
    inventory_data = Inventory.query.filter_by(product_id=product_id).all()
    return render_template('products/view.html', product=product, inventory_data=inventory_data)

@products_bp.route('/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    
    Inventory.query.filter_by(product_id=product_id).delete()
    Transaction.query.filter_by(product_id=product_id).delete()
    
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully', 'success')
    return redirect(url_for('products.list_products'))
