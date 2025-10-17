from flask import Blueprint, render_template
from app.models.item import Item

views_bp = Blueprint('views', __name__)

@views_bp.route('/')
def index():
    items = Item.query.order_by(Item.price).all()
    return render_template('index.html', data=items)

@views_bp.route('/about')
def about():
    return render_template('about.html')

@views_bp.route('/contacts')
def contacts():
    return render_template('contacts.html')