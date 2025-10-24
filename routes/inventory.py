from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Inventory, Product, Warehouse, Transaction
from datetime import datetime

inventory_bp = Blueprint('inventory', __name__, url_prefix='/inventory')

@inventory_bp.route('/', methods=['GET'])
@login_required
def list_inventory():
    warehouse_id = request.args.get('warehouse_id', type=int)
    product_id = request.args.get('product_id', type=int)
    
    query = Inventory.query
    if warehouse_id:
        query = query.filter_by(warehouse_id=warehouse_id)
    if product_id:
        query = query.filter_by(product_id=product_id)
    
    inventory_items = query.all()
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    products = Product.query.filter_by(is_active=True).all()
    
    return render_template('inventory/list.html', inventory_items=inventory_items, 
                         warehouses=warehouses, products=products,
                         selected_warehouse=warehouse_id, selected_product=product_id)

@inventory_bp.route('/incoming', methods=['GET', 'POST'])
@login_required
def incoming():
    if current_user.is_staff() and not current_user.warehouse_id:
        flash('You have not been assigned to a warehouse. Please contact admin.', 'danger')
        return redirect(url_for('dashboard.home'))
    
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    products = Product.query.filter_by(is_active=True).all()
    
    if current_user.is_staff() and current_user.warehouse_id:
        warehouses = [w for w in warehouses if w.id == current_user.warehouse_id]
    
    if request.method == 'POST':
        product_id = request.form.get('product_id', type=int)
        warehouse_id = request.form.get('warehouse_id', type=int)
        quantity = request.form.get('quantity', type=int)
        notes = request.form.get('notes')
        
        if not all([product_id, warehouse_id, quantity]) or quantity <= 0:
            flash('Invalid input', 'danger')
            return redirect(url_for('inventory.incoming'))
        
        if current_user.is_staff() and current_user.warehouse_id != warehouse_id:
            flash('You can only add to your assigned warehouse', 'danger')
            return redirect(url_for('inventory.incoming'))
        
        inventory = Inventory.query.filter_by(product_id=product_id, warehouse_id=warehouse_id).first()
        if inventory:
            inventory.quantity += quantity
        else:
            inventory = Inventory(product_id=product_id, warehouse_id=warehouse_id, quantity=quantity)
            db.session.add(inventory)
        
        transaction = Transaction(
            product_id=product_id,
            warehouse_id=warehouse_id,
            user_id=current_user.id,
            transaction_type='incoming',
            quantity=quantity,
            notes=notes
        )
        db.session.add(transaction)
        db.session.commit()
        
        flash(f'Added {quantity} items successfully', 'success')
        return redirect(url_for('inventory.list_inventory'))
    
    return render_template('inventory/incoming.html', warehouses=warehouses, products=products)

@inventory_bp.route('/outgoing', methods=['GET', 'POST'])
@login_required
def outgoing():
    if current_user.is_staff() and not current_user.warehouse_id:
        flash('You have not been assigned to a warehouse. Please contact admin.', 'danger')
        return redirect(url_for('dashboard.home'))
    
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    products = Product.query.filter_by(is_active=True).all()
    
    if current_user.is_staff() and current_user.warehouse_id:
        warehouses = [w for w in warehouses if w.id == current_user.warehouse_id]
    
    if request.method == 'POST':
        product_id = request.form.get('product_id', type=int)
        warehouse_id = request.form.get('warehouse_id', type=int)
        quantity = request.form.get('quantity', type=int)
        notes = request.form.get('notes')
        
        if not all([product_id, warehouse_id, quantity]) or quantity <= 0:
            flash('Invalid input', 'danger')
            return redirect(url_for('inventory.outgoing'))
        
        if current_user.is_staff() and current_user.warehouse_id != warehouse_id:
            flash('You can only remove from your assigned warehouse', 'danger')
            return redirect(url_for('inventory.outgoing'))
        
        inventory = Inventory.query.filter_by(product_id=product_id, warehouse_id=warehouse_id).first()
        if not inventory or inventory.quantity < quantity:
            flash('Insufficient inventory', 'danger')
            return redirect(url_for('inventory.outgoing'))
        
        inventory.quantity -= quantity
        
        transaction = Transaction(
            product_id=product_id,
            warehouse_id=warehouse_id,
            user_id=current_user.id,
            transaction_type='outgoing',
            quantity=quantity,
            notes=notes
        )
        db.session.add(transaction)
        db.session.commit()
        
        flash(f'Removed {quantity} items successfully', 'success')
        return redirect(url_for('inventory.list_inventory'))
    
    return render_template('inventory/outgoing.html', warehouses=warehouses, products=products)

@inventory_bp.route('/transactions', methods=['GET'])
@login_required
def transactions():
    page = request.args.get('page', 1, type=int)
    warehouse_id = request.args.get('warehouse_id', type=int)
    transaction_type = request.args.get('type', type=str)
    
    query = Transaction.query
    if warehouse_id:
        query = query.filter_by(warehouse_id=warehouse_id)
    if transaction_type:
        query = query.filter_by(transaction_type=transaction_type)
    
    transactions = query.order_by(Transaction.created_at.desc()).paginate(page=page, per_page=20)
    warehouses = Warehouse.query.filter_by(is_active=True).all()
    
    return render_template('inventory/transactions.html', transactions=transactions, 
                         warehouses=warehouses, selected_warehouse=warehouse_id, 
                         selected_type=transaction_type)
