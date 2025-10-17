from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')

    db.init_app(app)

    from app.routes.views import views_bp
    from app.routes.items import items_bp
    from app.routes.payment import payment_bp

    app.register_blueprint(views_bp)
    app.register_blueprint(items_bp)
    app.register_blueprint(payment_bp)

    return app