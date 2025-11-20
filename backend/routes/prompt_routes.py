from flask import Blueprint, request, jsonify
from extensions import db
from models.prompt import Prompt
from datetime import datetime
import time

prompt_bp = Blueprint('prompts', __name__)

@prompt_bp.route('/', methods=['GET'])
def get_prompts():
    """Get all prompts (prompt history)"""
    prompts = Prompt.query.order_by(Prompt.timestamp.desc()).all()
    return jsonify([prompt.to_dict() for prompt in prompts]), 200

@prompt_bp.route('/<prompt_id>', methods=['GET'])
def get_prompt(prompt_id):
    """Get a specific prompt"""
    prompt = Prompt.query.get(prompt_id)
    if not prompt:
        return jsonify({'error': 'Prompt not found'}), 404
    return jsonify(prompt.to_dict()), 200

@prompt_bp.route('/', methods=['POST'])
def create_prompt():
    """Create a new prompt"""
    data = request.get_json()
    
    if not data.get('text'):
        return jsonify({'error': 'Prompt text is required'}), 400
    
    # Generate ID if not provided
    prompt_id = data.get('id') or str(int(time.time() * 1000))
    
    prompt = Prompt(
        id=prompt_id,
        text=data['text'],
        status=data.get('status', 'pending'),
        timestamp=datetime.fromisoformat(data['timestamp'].replace('Z', '+00:00')) if data.get('timestamp') else datetime.utcnow()
    )
    
    db.session.add(prompt)
    db.session.commit()
    
    return jsonify(prompt.to_dict()), 201

@prompt_bp.route('/<prompt_id>', methods=['PUT'])
def update_prompt(prompt_id):
    """Update a prompt (e.g., approve/reject)"""
    prompt = Prompt.query.get(prompt_id)
    if not prompt:
        return jsonify({'error': 'Prompt not found'}), 404
    
    data = request.get_json()
    
    if 'text' in data:
        prompt.text = data['text']
    if 'status' in data:
        prompt.status = data['status']
    
    db.session.commit()
    
    return jsonify(prompt.to_dict()), 200

@prompt_bp.route('/<prompt_id>', methods=['DELETE'])
def delete_prompt(prompt_id):
    """Delete a prompt"""
    prompt = Prompt.query.get(prompt_id)
    if not prompt:
        return jsonify({'error': 'Prompt not found'}), 404
    
    db.session.delete(prompt)
    db.session.commit()
    
    return jsonify({'message': 'Prompt deleted successfully'}), 200

@prompt_bp.route('/active', methods=['GET'])
def get_active_prompt():
    """Get the currently active prompt (if any)"""
    # This could be stored in a separate table or cache
    # For now, return the most recent pending prompt
    prompt = Prompt.query.filter_by(status='pending').order_by(Prompt.timestamp.desc()).first()
    
    if not prompt:
        return jsonify(None), 200
    
    return jsonify(prompt.to_dict()), 200
