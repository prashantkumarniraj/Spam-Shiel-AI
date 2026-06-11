"""
Spam Shield AI - Flask Application
AI-powered Spam Email Classifier Web Application
"""

import os
from flask import Flask
from flask_login import LoginManager
from config import DevelopmentConfig
from models.user import db, User
from routes.auth import auth_bp
from routes.main import main_bp
from routes.analyzer import analyzer_bp


def create_app(config_class=DevelopmentConfig):
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize database
    db.init_app(app)
    
    # Initialize login manager
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(analyzer_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Page not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return {'error': 'Internal server error'}, 500
    
    @app.before_request
    def before_request():
        """Before each request"""
        pass
    
    @app.after_request
    def after_request(response):
        """After each request"""
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        return response
    
    return app


if __name__ == '__main__':
    app = create_app()
    host = os.environ.get('HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', 5000))

    # Check if model files exist
    model_files = ['model/spam_model.pkl', 'model/vectorizer.pkl']
    if not all(os.path.exists(f) for f in model_files):
        print("⚠️  Model files not found!")
        print("Train the model first by running:")
        print("  python -m model.train")
        print("Then start the app with: python app.py")
    else:
        print("✓ Model files found")
    
    print("\n🚀 Starting Spam Shield AI application...")
    print(f"📍 Access the app at: http://localhost:{port}")
    print("Press CTRL+C to stop the server\n")

    app.run(debug=True, host=host, port=port)
