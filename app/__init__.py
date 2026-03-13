from flask import Flask
from .extensions import db, migrate, ma
from flask_cors import CORS
from .routes import blueprints

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)
    from . import models
    CORS(app)

    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    return app
