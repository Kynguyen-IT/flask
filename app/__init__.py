from flask import Flask
from app.config import Config
from app.extensions import db, migrate, ma

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Init Extensions
    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)

    # Register Blueprints
    from app.modules.users.routes import users_bp
    app.register_blueprint(users_bp)

    return app