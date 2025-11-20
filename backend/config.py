import os
from datetime import timedelta

class Config:
    """Flask configuration"""
    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///project_management.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Secret key for sessions
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # JSON settings
    JSON_SORT_KEYS = False
    
    # CORS settings
    CORS_HEADERS = 'Content-Type'
    
    # Future AI settings (placeholder for auto-assignment feature)
    AI_AUTO_ASSIGN_ENABLED = os.environ.get('AI_AUTO_ASSIGN_ENABLED', 'False').lower() == 'true'
    AI_MODEL_ENDPOINT = os.environ.get('AI_MODEL_ENDPOINT', '')
