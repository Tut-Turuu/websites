from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    # Регистрация blueprint'ов
    from app.routes import (main_bp, content_types_bp, countries_bp, 
                           encodings_bp, languages_bp, owner_types_bp,
                           owners_bp, sites_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(content_types_bp)
    app.register_blueprint(countries_bp)
    app.register_blueprint(encodings_bp)
    app.register_blueprint(languages_bp)
    app.register_blueprint(owner_types_bp)
    app.register_blueprint(owners_bp)
    app.register_blueprint(sites_bp)
    
    return app