from flask import Flask

from config import Config
from app.extensions import db
from app.routes.user_routes import user_routes


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    # migrate.init_app(app, db)

    app.register_blueprint(
        user_routes,
        url_prefix="/api"
    )

    return app