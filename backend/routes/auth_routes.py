from flask import Blueprint, request, jsonify
import jwt as pyjwt
from datetime import datetime, timedelta
from config import Config
from extensions import db
from models.user import User
import logging

SECRET_KEY = Config.SECRET_KEY

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

# Configure logging
logging.basicConfig(level=logging.DEBUG)

@auth_bp.route("/signup", methods=["POST"])
def signup():
    """Register a new user"""
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    # Check if user already exists
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "User already exists"}), 400

    # Create new user
    new_user = User(email=email)
    new_user.set_password(password)
    
    try:
        db.session.add(new_user)
        db.session.commit()
        
        # Create token
        token = pyjwt.encode(
            {"email": email, "exp": datetime.utcnow() + timedelta(hours=8)},
            SECRET_KEY,
            algorithm="HS256"
        )
        
        logging.info(f"New user created: {email}")
        return jsonify({"token": token}), 200
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error creating user: {str(e)}")
        return jsonify({"error": "Failed to create user"}), 500

@auth_bp.route("/login", methods=["POST"])
def login():
    """Authenticate user and return token"""
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        logging.error("Email or password missing in request.")
        return jsonify({"error": "Email and password required"}), 400

    # Find user by email
    user = User.query.filter_by(email=email).first()
    
    if user and user.check_password(password):
        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        # Create token
        token = pyjwt.encode(
            {"email": email, "user_id": user.id, "exp": datetime.utcnow() + timedelta(hours=8)},
            SECRET_KEY,
            algorithm="HS256"
        )
        
        logging.info(f"User authenticated successfully: {email}")
        return jsonify({"token": token, "user": user.to_dict()}), 200

    logging.warning(f"Invalid login attempt for: {email}")
    return jsonify({"error": "Invalid email or password"}), 401

@auth_bp.route("/verify", methods=["GET"])
def verify():
    """Verify JWT token"""
    token = request.headers.get("Authorization")
    
    if not token:
        return jsonify({"error": "No token provided"}), 401
    
    # Remove 'Bearer ' prefix if present
    if token.startswith("Bearer "):
        token = token[7:]
    
    try:
        payload = pyjwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user = User.query.filter_by(email=payload["email"]).first()
        
        if user:
            return jsonify({"valid": True, "user": user.to_dict()}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except pyjwt.ExpiredSignatureError:
        return jsonify({"error": "Token expired"}), 401
    except pyjwt.InvalidTokenError:
        return jsonify({"error": "Invalid token"}), 401
