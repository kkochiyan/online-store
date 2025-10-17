from flask import Blueprint, render_template, request, redirect
from app import db
from app.models.item import Item

items_bp = Blueprint('items', __name__)

@items_bp.route('/create', methods=['POST', 'GET'])
def create():
    if request.method == 'POST':
        title = request.form['title']
        price = request.form['price']
        description = request.form['description']

        item = Item(title=title, price=price, description=description)

        try:
            db.session.add(item)
            db.session.commit()
            return redirect('/')
        except:
            return 'Произошла ошибка :('
    else:
        return render_template('create.html')