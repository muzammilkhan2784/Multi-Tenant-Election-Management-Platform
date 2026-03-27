from flask import Flask
from app.config import Config
from app.db import close_db
from app.routes.auth_routes import auth_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(auth_bp)

    app.teardown_appcontext(close_db)

    return app