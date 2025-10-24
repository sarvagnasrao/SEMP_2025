from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os


app = Flask(__name__)
from config import DevelopmentConfig
app.config.from_object(DevelopmentConfig)

from models import db, User, Product, Supplier, Warehouse, Inventory, Transaction
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
from routes.auth import auth_bp
from routes.products import products_bp
from routes.suppliers import suppliers_bp
from routes.warehouses import warehouses_bp
from routes.inventory import inventory_bp
from routes.dashboard import dashboard_bp

app.register_blueprint(auth_bp)
app.register_blueprint(products_bp)
app.register_blueprint(suppliers_bp)
app.register_blueprint(warehouses_bp)
app.register_blueprint(inventory_bp)
app.register_blueprint(dashboard_bp)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    return redirect(url_for('auth.login'))

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Product': Product, 'Supplier': Supplier, 'Warehouse': Warehouse, 'Inventory': Inventory, 'Transaction': Transaction}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
