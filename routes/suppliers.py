from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from models import db, Supplier, Product

suppliers_bp = Blueprint('suppliers', __name__, url_prefix='/suppliers')

def admin_or_manager_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not (current_user.is_admin() or current_user.is_manager()):
            flash('Manager access required', 'danger')
            return redirect(url_for('dashboard.home'))
        return f(*args, **kwargs)
    return decorated_function

@suppliers_bp.route('/', methods=['GET'])
@login_required
def list_suppliers():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    
    query = Supplier.query.filter_by(is_active=True)
    if search:
        query = query.filter(Supplier.name.ilike(f'%{search}%') | Supplier.city.ilike(f'%{search}%'))
    
    suppliers = query.paginate(page=page, per_page=10)
    return render_template('suppliers/list.html', suppliers=suppliers, search=search)

@suppliers_bp.route('/create', methods=['GET', 'POST'])
@login_required
@admin_or_manager_required
def create_supplier():
    if request.method == 'POST':
        name = request.form.get('name')
        contact_person = request.form.get('contact_person')
        email = request.form.get('email')
        phone = request.form.get('phone')
        address = request.form.get('address')
        city = request.form.get('city')
        country = request.form.get('country')
        
        if not name:
            flash('Supplier name is required', 'danger')
            return redirect(url_for('suppliers.create_supplier'))
        
        if Supplier.query.filter_by(name=name).first():
            flash('Supplier name already exists', 'danger')
            return redirect(url_for('suppliers.create_supplier'))
        
        supplier = Supplier(
            name=name,
            contact_person=contact_person,
            email=email,
            phone=phone,
            address=address,
            city=city,
            country=country
        )
        db.session.add(supplier)
        db.session.commit()
        flash('Supplier created successfully', 'success')
        return redirect(url_for('suppliers.list_suppliers'))
    
    return render_template('suppliers/create.html')

@suppliers_bp.route('/<int:supplier_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_or_manager_required
def edit_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    
    if request.method == 'POST':
        supplier.name = request.form.get('name')
        supplier.contact_person = request.form.get('contact_person')
        supplier.email = request.form.get('email')
        supplier.phone = request.form.get('phone')
        supplier.address = request.form.get('address')
        supplier.city = request.form.get('city')
        supplier.country = request.form.get('country')
        
        db.session.commit()
        flash('Supplier updated successfully', 'success')
        return redirect(url_for('suppliers.list_suppliers'))
    
    return render_template('suppliers/edit.html', supplier=supplier)

@suppliers_bp.route('/<int:supplier_id>/view')
@login_required
def view_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    products = Product.query.filter_by(supplier_id=supplier_id).all()
    return render_template('suppliers/view.html', supplier=supplier, products=products)

@suppliers_bp.route('/<int:supplier_id>/delete', methods=['POST'])
@login_required
@admin_or_manager_required
def delete_supplier(supplier_id):
    supplier = Supplier.query.get_or_404(supplier_id)
    supplier.is_active = False
    db.session.commit()
    flash('Supplier deleted successfully', 'success')
    return redirect(url_for('suppliers.list_suppliers'))
