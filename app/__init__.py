# app/__init__.py
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Initialize the database extension instance
# Keeping it globally accessible, to be bound to the app inside the factory
db = SQLAlchemy()

def create_app():
    """Application factory function to initialize and configure the Flask app."""
    app = Flask(__name__)
    
    # Configuration setup
    # Using an absolute path inside the 'instance' directory for the SQLite database
    db_path = os.path.join(app.instance_path, 'notes.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Security key for flash messages and session management (simple for local dev)
    app.config['SECRET_KEY'] = 'dev_secret_key_change_in_production'
    
    # Link the database instance to this specific application instance
    db.init_app(app)
    
    # Register blueprints (routes) inside the app context to prevent circular imports
    with app.app_context():
        from app import routes
        app.register_blueprint(routes.bp)
        
        # Automatically create the SQLite database tables if they don't exist yet
        db.create_all()
        
    return app