from flask import Blueprint, request, jsonify
from extensions import db
from models.task import Task
from models.prompt import TaskTemplate
from datetime import datetime
import time

task_bp = Blueprint('tasks', __name__)

@task_bp.route('/templates', methods=['GET'])
def get_task_templates():
    """Get all task templates"""
    templates = TaskTemplate.query.all()
    return jsonify([template.to_dict() for template in templates]), 200

@task_bp.route('/templates', methods=['POST'])
def create_task_template():
    """Create a new task template"""
    data = request.get_json()
    
    if not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    
    template = TaskTemplate(
        title=data['title'],
        assigned_to=data.get('assignedTo'),
        priority=data.get('priority', 'medium')
    )
    
    db.session.add(template)
    db.session.commit()
    
    return jsonify(template.to_dict()), 201

@task_bp.route('/', methods=['GET'])
def get_all_tasks():
    """Get all tasks"""
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks]), 200

@task_bp.route('/<task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task"""
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify(task.to_dict()), 200

@task_bp.route('/', methods=['POST'])
def create_task():
    """Create a new task"""
    data = request.get_json()
    
    if not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    
    # Generate ID if not provided
    task_id = data.get('id') or f"task-{int(time.time() * 1000)}"
    
    task = Task(
        id=task_id,
        title=data['title'],
        assigned_to=data.get('assignedTo'),
        priority=data.get('priority', 'medium'),
        completed=data.get('completed', False),
        approved=data.get('approved', False),
        prompt_id=data.get('promptId'),
        auto_assigned=data.get('autoAssigned', False),
        estimated_hours=data.get('estimatedHours'),
        required_skills=data.get('requiredSkills', [])
    )
    
    db.session.add(task)
    db.session.commit()
    
    return jsonify(task.to_dict()), 201

@task_bp.route('/<task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    data = request.get_json()
    
    # Update fields
    if 'title' in data:
        task.title = data['title']
    if 'assignedTo' in data:
        task.assigned_to = data['assignedTo']
    if 'priority' in data:
        task.priority = data['priority']
    if 'completed' in data:
        task.completed = data['completed']
    if 'approved' in data:
        task.approved = data['approved']
    if 'promptId' in data:
        task.prompt_id = data['promptId']
    if 'estimatedHours' in data:
        task.estimated_hours = data['estimatedHours']
    if 'requiredSkills' in data:
        task.required_skills = data['requiredSkills']
    
    task.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify(task.to_dict()), 200

@task_bp.route('/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    db.session.delete(task)
    db.session.commit()
    
    return jsonify({'message': 'Task deleted successfully'}), 200

@task_bp.route('/by-member/<member_id>', methods=['GET'])
def get_tasks_by_member(member_id):
    """Get all tasks assigned to a specific team member"""
    tasks = Task.query.filter_by(assigned_to=member_id).all()
    return jsonify([task.to_dict() for task in tasks]), 200

@task_bp.route('/by-prompt/<prompt_id>', methods=['GET'])
def get_tasks_by_prompt(prompt_id):
    """Get all tasks associated with a specific prompt"""
    tasks = Task.query.filter_by(prompt_id=prompt_id).all()
    return jsonify([task.to_dict() for task in tasks]), 200
