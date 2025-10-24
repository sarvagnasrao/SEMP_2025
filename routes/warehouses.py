from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from models import db, Warehouse, User, Inventory

warehouses_bp = Blueprint('warehouses', __name__, url_prefix='/warehouses')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin():
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard.home'))
        return f(*args, **kwargs)
    return decorated_function

@warehouses_bp.route('/', methods=['GET'])
@login_required
def list_warehouses():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    
    query = Warehouse.query.filter_by(is_active=True)
    if search:
        query = query.filter(Warehouse.name.ilike(f'%{search}%') | Warehouse.city.ilike(f'%{search}%'))
    
    warehouses = query.paginate(page=page, per_page=10)
    return render_template('warehouses/list.html', warehouses=warehouses, search=search)

@warehouses_bp.route('/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_warehouse():
    if request.method == 'POST':
        name = request.form.get('name')
        location = request.form.get('location')
        city = request.form.get('city')
        country = request.form.get('country')
        capacity = request.form.get('capacity', type=int)
        
        if not all([name, location, city]):
            flash('Required fields missing', 'danger')
            return redirect(url_for('warehouses.create_warehouse'))
        
        if Warehouse.query.filter_by(name=name).first():
            flash('Warehouse name already exists', 'danger')
            return redirect(url_for('warehouses.create_warehouse'))
        
        warehouse = Warehouse(
            name=name,
            location=location,
            city=city,
            country=country,
            capacity=capacity
        )
        db.session.add(warehouse)
        db.session.commit()
        flash('Warehouse created successfully', 'success')
        return redirect(url_for('warehouses.list_warehouses'))
    
    return render_template('warehouses/create.html')

@warehouses_bp.route('/<int:warehouse_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_warehouse(warehouse_id):
    warehouse = Warehouse.query.get_or_404(warehouse_id)
    
    if request.method == 'POST':
        warehouse.name = request.form.get('name')
        warehouse.location = request.form.get('location')
        warehouse.city = request.form.get('city')
        warehouse.country = request.form.get('country')
        warehouse.capacity = request.form.get('capacity', type=int)
        
        db.session.commit()
        flash('Warehouse updated successfully', 'success')
        return redirect(url_for('warehouses.list_warehouses'))
    
    return render_template('warehouses/edit.html', warehouse=warehouse)

@warehouses_bp.route('/<int:warehouse_id>/view')
@login_required
def view_warehouse(warehouse_id):
    warehouse = Warehouse.query.get_or_404(warehouse_id)
    staff = User.query.filter_by(warehouse_id=warehouse_id).all()
    inventory = Inventory.query.filter_by(warehouse_id=warehouse_id).all()
    
    total_items = sum([inv.quantity for inv in inventory])
    
    return render_template('warehouses/view.html', warehouse=warehouse, staff=staff, inventory=inventory, total_items=total_items)

@warehouses_bp.route('/<int:warehouse_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_warehouse(warehouse_id):
    warehouse = Warehouse.query.get_or_404(warehouse_id)
    warehouse.is_active = False
    db.session.commit()
    flash('Warehouse deleted successfully', 'success')
    return redirect(url_for('warehouses.list_warehouses'))
