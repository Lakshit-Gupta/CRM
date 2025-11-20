"""
Debug routes for testing and development
"""
from flask import Blueprint, jsonify
from models.team_member import TeamMember
from models.task import Task
from models.prompt import Prompt

debug_bp = Blueprint('debug', __name__, url_prefix='/api/debug')

@debug_bp.route('/database', methods=['GET'])
def get_database_content():
    """
    Get all database content in JSON format for testing
    Returns team members, tasks, and prompts
    """
    try:
        # Get all team members
        team_members = TeamMember.query.all()
        team_members_data = [member.to_dict() for member in team_members]
        
        # Get all tasks
        tasks = Task.query.all()
        tasks_data = [task.to_dict() for task in tasks]
        
        # Get all prompts
        prompts = Prompt.query.all()
        prompts_data = [prompt.to_dict(include_tasks=True) for prompt in prompts]
        
        # Calculate some statistics
        stats = {
            'total_team_members': len(team_members_data),
            'total_tasks': len(tasks_data),
            'total_prompts': len(prompts_data),
            'completed_tasks': len([t for t in tasks_data if t['completed']]),
            'pending_tasks': len([t for t in tasks_data if not t['completed']]),
            'approved_prompts': len([p for p in prompts_data if p['status'] == 'approved']),
            'pending_prompts': len([p for p in prompts_data if p['status'] == 'pending']),
            'rejected_prompts': len([p for p in prompts_data if p['status'] == 'rejected']),
        }
        
        return jsonify({
            'success': True,
            'timestamp': datetime.now().isoformat(),
            'statistics': stats,
            'data': {
                'team_members': team_members_data,
                'tasks': tasks_data,
                'prompts': prompts_data
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@debug_bp.route('/team-members', methods=['GET'])
def get_team_members_debug():
    """Get only team members with detailed info"""
    try:
        team_members = TeamMember.query.all()
        data = []
        
        for member in team_members:
            member_dict = member.to_dict()
            # Add task count
            member_dict['task_count'] = len(member.tasks)
            member_dict['completed_tasks'] = len([t for t in member.tasks if t.completed])
            member_dict['pending_tasks'] = len([t for t in member.tasks if not t.completed])
            data.append(member_dict)
        
        return jsonify({
            'success': True,
            'count': len(data),
            'team_members': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@debug_bp.route('/tasks', methods=['GET'])
def get_tasks_debug():
    """Get only tasks with detailed info"""
    try:
        tasks = Task.query.all()
        data = [task.to_dict() for task in tasks]
        
        return jsonify({
            'success': True,
            'count': len(data),
            'tasks': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@debug_bp.route('/prompts', methods=['GET'])
def get_prompts_debug():
    """Get only prompts with their tasks"""
    try:
        prompts = Prompt.query.all()
        data = [prompt.to_dict(include_tasks=True) for prompt in prompts]
        
        return jsonify({
            'success': True,
            'count': len(data),
            'prompts': data
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@debug_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get database statistics"""
    try:
        team_members = TeamMember.query.all()
        tasks = Task.query.all()
        prompts = Prompt.query.all()
        
        # Team member stats
        team_stats = {
            'total': len(team_members),
            'online': len([m for m in team_members if m.status == 'online']),
            'busy': len([m for m in team_members if m.status == 'busy']),
            'offline': len([m for m in team_members if m.status == 'offline']),
            'avg_workload': sum([m.workload_score for m in team_members]) / len(team_members) if team_members else 0,
            'avg_performance': sum([m.performance_score for m in team_members]) / len(team_members) if team_members else 0,
        }
        
        # Task stats
        task_stats = {
            'total': len(tasks),
            'completed': len([t for t in tasks if t.completed]),
            'pending': len([t for t in tasks if not t.completed]),
            'approved': len([t for t in tasks if t.approved]),
            'high_priority': len([t for t in tasks if t.priority == 'high']),
            'medium_priority': len([t for t in tasks if t.priority == 'medium']),
            'low_priority': len([t for t in tasks if t.priority == 'low']),
            'auto_assigned': len([t for t in tasks if t.auto_assigned]),
        }
        
        # Prompt stats
        prompt_stats = {
            'total': len(prompts),
            'approved': len([p for p in prompts if p.status == 'approved']),
            'pending': len([p for p in prompts if p.status == 'pending']),
            'rejected': len([p for p in prompts if p.status == 'rejected']),
        }
        
        return jsonify({
            'success': True,
            'statistics': {
                'team_members': team_stats,
                'tasks': task_stats,
                'prompts': prompt_stats
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

from datetime import datetime
