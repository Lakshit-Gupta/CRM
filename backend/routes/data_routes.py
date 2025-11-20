from flask import Blueprint, jsonify
from models.team_member import TeamMember
from models.task import Task
from models.prompt import Prompt, TaskTemplate

data_bp = Blueprint('data', __name__)

@data_bp.route('/all', methods=['GET'])
def get_all_data():
    """
    Get all data in the same format as appData.json
    This endpoint returns everything the frontend needs in one call
    """
    # Get all team members
    team_members = TeamMember.query.all()
    
    # Get all task templates
    task_templates = TaskTemplate.query.all()
    
    # Get all prompts with their tasks
    prompts = Prompt.query.order_by(Prompt.timestamp.desc()).all()
    
    # Format the response to match appData.json structure
    response = {
        'teamMembers': [member.to_dict() for member in team_members],
        'taskTemplates': [template.to_dict() for template in task_templates],
        'activePrompt': None,  # Could be implemented to track active prompt
        'promptHistory': [prompt.to_dict() for prompt in prompts]
    }
    
    return jsonify(response), 200

@data_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get overall statistics about the project"""
    total_members = TeamMember.query.count()
    total_tasks = Task.query.count()
    completed_tasks = Task.query.filter_by(completed=True).count()
    pending_tasks = total_tasks - completed_tasks
    total_prompts = Prompt.query.count()
    
    return jsonify({
        'totalMembers': total_members,
        'totalTasks': total_tasks,
        'completedTasks': completed_tasks,
        'pendingTasks': pending_tasks,
        'totalPrompts': total_prompts,
        'completionRate': round((completed_tasks / total_tasks * 100) if total_tasks > 0 else 0, 2)
    }), 200
