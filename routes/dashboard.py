from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from models import db, Inventory, Product, Transaction, Warehouse, User
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@dashboard_bp.route('/', methods=['GET'])
@login_required
def home():
    low_stock_alerts = []
    out_of_stock_alerts = []
    
    if current_user.is_staff() and current_user.warehouse_id:
        inventory_items = Inventory.query.filter_by(warehouse_id=current_user.warehouse_id).all()
    else:
        inventory_items = Inventory.query.all()
    
    for item in inventory_items:
        if item.quantity == 0:
            out_of_stock_alerts.append({
                'product': item.product,
                'warehouse': item.warehouse,
                'quantity': item.quantity
            })
        elif item.quantity <= item.product.min_stock_level:
            low_stock_alerts.append({
                'product': item.product,
                'warehouse': item.warehouse,
                'quantity': item.quantity,
                'min_level': item.product.min_stock_level
            })
    
    recent_transactions = Transaction.query.order_by(Transaction.created_at.desc()).limit(10).all()
    
    total_products = Product.query.filter_by(is_active=True).count()
    total_warehouses = Warehouse.query.filter_by(is_active=True).count()
    total_staff = User.query.filter_by(role='staff').count()
    
    total_inventory_value = db.session.query(
        func.sum(Product.price * Inventory.quantity)
    ).join(Inventory, Product.id == Inventory.product_id).scalar() or 0
    
    context = {
        'low_stock_alerts': low_stock_alerts,
        'out_of_stock_alerts': out_of_stock_alerts,
        'recent_transactions': recent_transactions,
        'total_products': total_products,
        'total_warehouses': total_warehouses,
        'total_staff': total_staff,
        'total_inventory_value': total_inventory_value,
    }
    
    return render_template('dashboard/home.html', **context)

@dashboard_bp.route('/users', methods=['GET', 'POST'])
@login_required
def manage_users():
    if not current_user.is_admin():
        from flask import flash, redirect, url_for
        flash('Admin access required', 'danger')
        return redirect(url_for('dashboard.home'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'create_user':
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            confirm_password = request.form.get('confirm_password')
            role = request.form.get('role')
            warehouse_id = request.form.get('warehouse_id', type=int)
            
            from flask import flash
            
            if not all([username, email, password, confirm_password, role]):
                flash('All fields are required', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            if password != confirm_password:
                flash('Passwords do not match', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            if len(password) < 6:
                flash('Password must be at least 6 characters', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            if User.query.filter_by(username=username).first():
                flash('Username already exists', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            if User.query.filter_by(email=email).first():
                flash('Email already exists', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            if role not in ['staff', 'manager', 'admin']:
                flash('Invalid role', 'danger')
                return redirect(url_for('dashboard.manage_users'))
            
            new_user = User(
                username=username,
                email=email,
                role=role,
                warehouse_id=warehouse_id if warehouse_id else None,
                is_active=True
            )
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            flash(f'User {username} created successfully with role {role}', 'success')
            return redirect(url_for('dashboard.manage_users'))
        
        user_id = request.form.get('user_id', type=int)
        user = User.query.get_or_404(user_id)
        
        if action == 'deactivate':
            user.is_active = False
            db.session.commit()
            from flask import flash
            flash('User deactivated', 'success')
        elif action == 'activate':
            user.is_active = True
            db.session.commit()
            from flask import flash
            flash('User activated', 'success')
        elif action == 'change_role':
            new_role = request.form.get('role')
            if new_role in ['staff', 'manager', 'admin']:
                user.role = new_role
                db.session.commit()
                from flask import flash
                flash('User role updated', 'success')
        elif action == 'assign_warehouse':
            warehouse_id = request.form.get('warehouse_id', type=int)
            user.warehouse_id = warehouse_id if warehouse_id else None
            db.session.commit()
            from flask import flash
            flash('Warehouse assigned', 'success')
        elif action == 'edit_user':
            new_username = request.form.get('username')
            new_email = request.form.get('email')
            
            if not new_username or not new_email:
                from flask import flash
                flash('Username and email are required', 'danger')
            else:
                existing_user_username = User.query.filter_by(username=new_username).first()
                if existing_user_username and existing_user_username.id != user.id:
                    from flask import flash
                    flash('Username already exists', 'danger')
                else:
                    existing_user_email = User.query.filter_by(email=new_email).first()
                    if existing_user_email and existing_user_email.id != user.id:
                        from flask import flash
                        flash('Email already exists', 'danger')
                    else:
                        user.username = new_username
                        user.email = new_email
                        db.session.commit()
                        from flask import flash
                        flash('User updated successfully', 'success')
        elif action == 'delete_user':
            if user.id == current_user.id:
                from flask import flash
                flash('Cannot delete your own account', 'danger')
            else:
                username = user.username
                db.session.delete(user)
                db.session.commit()
                from flask import flash
                flash(f'User {username} deleted successfully', 'success')
    
    page = request.args.get('page', 1, type=int)
    users = User.query.paginate(page=page, per_page=10)
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    
    return render_template('dashboard/users.html', users=users, warehouses=warehouses)

@dashboard_bp.route('/reports', methods=['GET'])
@login_required
def reports():
    warehouse_id = request.args.get('warehouse_id', type=int)
    
    if warehouse_id:
        inventory_items = Inventory.query.filter_by(warehouse_id=warehouse_id).all()
    else:
        inventory_items = Inventory.query.all()
    
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    
    total_value = 0
    for item in inventory_items:
        total_value += item.product.price * item.quantity
    
    return render_template('dashboard/reports.html', inventory_items=inventory_items, 
                         warehouses=warehouses, selected_warehouse=warehouse_id,
                         total_value=total_value)
