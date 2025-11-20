from flask import Blueprint, request, jsonify
from extensions import db
from models.team_member import TeamMember
from datetime import datetime
import time

team_bp = Blueprint('team', __name__)

@team_bp.route('/members', methods=['GET'])
def get_team_members():
    """Get all team members"""
    members = TeamMember.query.all()
    return jsonify([member.to_dict() for member in members]), 200

@team_bp.route('/members/<member_id>', methods=['GET'])
def get_team_member(member_id):
    """Get a specific team member"""
    member = TeamMember.query.get(member_id)
    if not member:
        return jsonify({'error': 'Team member not found'}), 404
    return jsonify(member.to_dict()), 200

@team_bp.route('/members', methods=['POST'])
def add_team_member():
    """Add a new team member"""
    data = request.get_json()
    
    # Validate required fields
    if not data.get('name') or not data.get('role'):
        return jsonify({'error': 'Name and role are required'}), 400
    
    # Generate ID if not provided
    member_id = data.get('id') or str(int(time.time() * 1000))
    
    # Check if member with this ID already exists
    if TeamMember.query.get(member_id):
        return jsonify({'error': 'Team member with this ID already exists'}), 409
    
    # Auto-assign random workload and performance scores
    import random
    workload_score = random.uniform(10.0, 60.0)  # Random workload 10-60
    performance_score = random.uniform(85.0, 100.0)  # Random performance 85-100
    
    # Create new team member
    new_member = TeamMember(
        id=member_id,
        name=data['name'],
        role=data['role'],
        avatar=data.get('avatar', '/images/user/user-01.jpg'),
        status=data.get('status', 'offline'),
        skills=data.get('skills', []),
        workload_score=workload_score,
        performance_score=performance_score
    )
    
    db.session.add(new_member)
    db.session.commit()
    
    return jsonify(new_member.to_dict()), 201

@team_bp.route('/members/<member_id>', methods=['PUT'])
def update_team_member(member_id):
    """Update an existing team member"""
    member = TeamMember.query.get(member_id)
    if not member:
        return jsonify({'error': 'Team member not found'}), 404
    
    data = request.get_json()
    
    # Update fields
    if 'name' in data:
        member.name = data['name']
    if 'role' in data:
        member.role = data['role']
    if 'avatar' in data:
        member.avatar = data['avatar']
    if 'status' in data:
        member.status = data['status']
    if 'skills' in data:
        member.skills = data['skills']
    if 'workload_score' in data:
        member.workload_score = data['workload_score']
    if 'performance_score' in data:
        member.performance_score = data['performance_score']
    
    member.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify(member.to_dict()), 200

@team_bp.route('/members/<member_id>', methods=['DELETE'])
def delete_team_member(member_id):
    """Delete a team member"""
    member = TeamMember.query.get(member_id)
    if not member:
        return jsonify({'error': 'Team member not found'}), 404
    
    db.session.delete(member)
    db.session.commit()
    
    return jsonify({'message': 'Team member deleted successfully'}), 200

@team_bp.route('/members/<member_id>/workload', methods=['GET'])
def get_member_workload(member_id):
    """Get workload information for a team member (useful for AI auto-assignment)"""
    member = TeamMember.query.get(member_id)
    if not member:
        return jsonify({'error': 'Team member not found'}), 404
    
    # Count active tasks
    active_tasks = len([task for task in member.tasks if not task.completed])
    
    return jsonify({
        'member_id': member_id,
        'name': member.name,
        'active_tasks': active_tasks,
        'workload_score': member.workload_score,
        'performance_score': member.performance_score,
        'skills': member.skills
    }), 200
