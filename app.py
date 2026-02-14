from flask import Flask, render_template
from flask_cors import CORS
from config import Config
from models.base import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize Extensions
    db.init_app(app)
    CORS(app)
    
    # Register Routes
    from routes.auth_routes import auth_bp
    from routes.dashboard_routes import dashboard_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
    
    @app.route('/')
    def index():
        return render_template('index.html')
        
    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        # Auto-create tables for dev convenience, though migrations are better for prod
        db.create_all()
    app.run(debug=True, port=5000)
