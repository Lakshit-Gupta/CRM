from flask import Flask
from flask_cors import CORS
from extensions import db
from config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Register blueprints
    from routes.team_routes import team_bp
    from routes.task_routes import task_bp
    from routes.prompt_routes import prompt_bp
    from routes.data_routes import data_bp
    from routes.ai_routes import ai_bp
    from routes.debug_routes import debug_bp
    from routes.auth_routes import auth_bp
    
    app.register_blueprint(team_bp, url_prefix='/api/team')
    app.register_blueprint(task_bp, url_prefix='/api/tasks')
    app.register_blueprint(prompt_bp, url_prefix='/api/prompts')
    app.register_blueprint(data_bp, url_prefix='/api/data')
    app.register_blueprint(ai_bp, url_prefix='/api/ai')
    app.register_blueprint(debug_bp)  # Debug routes at /api/debug
    app.register_blueprint(auth_bp)  # Auth routes at /api/auth


    
    # Create tables
    with app.app_context():
        db.create_all()
        # Initialize with data from appData.json if database is empty (skip during testing)
        if not app.config.get('TESTING'):
            from utils.init_db import initialize_database
            initialize_database()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)

