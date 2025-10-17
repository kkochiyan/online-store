from flask import Blueprint, redirect
from cloudipsp import Api, Checkout
from app.models.item import Item

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/buy/<int:id>')
def item_buy(id):
    item = Item.query.get(id)

    api = Api(merchant_id=1396424, secret_key='test')
    checkout = Checkout(api=api)
    data = {
        "currency": "USD",
        "amount": str(item.price) + "00"
    }
    url = checkout.url(data).get('checkout_url')
    return redirect(url)