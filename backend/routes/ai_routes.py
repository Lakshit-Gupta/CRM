from flask import Blueprint, request, jsonify
from extensions import db
from models.task import Task
from models.team_member import TeamMember
from models.prompt import Prompt
from utils.ai_assigner import TaskAssigner
from agents.task_agent import get_agent
from datetime import datetime
import time

ai_bp = Blueprint('ai', __name__)

@ai_bp.route('/process-prompt', methods=['POST'])
def process_prompt():
    """
    Main endpoint for agentic AI system
    
    Accepts a user prompt, uses LangChain/LangGraph to:
    1. Query team member database
    2. Decompose prompt into subtasks
    3. Assign tasks to team members with reasoning
    
    Request body:
    {
        "text": "User prompt text"
    }
    
    Response:
    {
        "success": true,
        "prompt_id": "123",
        "assignments": [
            {
                "title": "Task title",
                "assigned_to": "member_id",
                "member_name": "Member Name",
                "priority": "high",
                "estimated_hours": 8.0,
                "required_skills": ["skill1", "skill2"],
                "reasoning": "Why this member was chosen",
                "confidence": 0.85
            }
        ]
    }
    """
    try:
        data = request.get_json()
        prompt_text = data.get('text')
        
        if not prompt_text:
            return jsonify({'error': 'Prompt text is required'}), 400
        
        # Create prompt record
        prompt_id = str(int(time.time() * 1000))
        prompt = Prompt(
            id=prompt_id,
            text=prompt_text,
            status='pending',
            timestamp=datetime.utcnow()
        )
        db.session.add(prompt)
        db.session.flush()  # Get the ID without committing
        
        # Get the agentic AI system
        agent = get_agent()
        
        # Process the prompt
        result = agent.process_prompt(prompt_text)
        
        if not result['success']:
            db.session.rollback()
            return jsonify({
                'success': False,
                'error': result.get('error', 'Unknown error occurred')
            }), 500
        
        # Create task records from assignments
        created_tasks = []
        for assignment in result['assignments']:
            task_id = f"{prompt_id}-{len(created_tasks) + 1}"
            
            task = Task(
                id=task_id,
                title=assignment['title'],
                assigned_to=assignment['assigned_to'],
                priority=assignment.get('priority', 'medium'),
                completed=False,
                approved=False,
                prompt_id=prompt_id,
                auto_assigned=True,
                estimated_hours=assignment.get('estimated_hours'),
                required_skills=assignment.get('required_skills', []),
                ai_reasoning=assignment.get('reasoning', '')
            )
            
            db.session.add(task)
            created_tasks.append(task.to_dict())
        
        # Commit all changes
        db.session.commit()
        
        return jsonify({
            'success': True,
            'prompt_id': prompt_id,
            'assignments': created_tasks,
            'total_tasks': len(created_tasks)
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@ai_bp.route('/accept-assignment/<prompt_id>', methods=['POST'])
def accept_assignment(prompt_id):
    """
    Accept all task assignments for a prompt
    Updates prompt status to 'approved' and task approved flags to True
    """
    try:
        prompt = Prompt.query.get(prompt_id)
        if not prompt:
            return jsonify({'error': 'Prompt not found'}), 404
        
        # Update prompt status
        prompt.status = 'approved'
        
        # Update all associated tasks
        for task in prompt.tasks:
            task.approved = True
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Assignment accepted',
            'prompt_id': prompt_id,
            'tasks_approved': len(prompt.tasks)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@ai_bp.route('/reject-assignment/<prompt_id>', methods=['POST'])
def reject_assignment(prompt_id):
    """
    Reject all task assignments for a prompt
    Updates prompt status to 'rejected'
    """
    try:
        prompt = Prompt.query.get(prompt_id)
        if not prompt:
            return jsonify({'error': 'Prompt not found'}), 404
        
        # Update prompt status
        prompt.status = 'rejected'
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Assignment rejected',
            'prompt_id': prompt_id
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@ai_bp.route('/retry-assignment/<prompt_id>', methods=['POST'])
def retry_assignment(prompt_id):
    """
    Retry task assignment for a prompt
    Deletes existing tasks and re-processes the prompt
    """
    try:
        prompt = Prompt.query.get(prompt_id)
        if not prompt:
            return jsonify({'error': 'Prompt not found'}), 404
        
        # Delete existing tasks
        Task.query.filter_by(prompt_id=prompt_id).delete()
        
        # Reset prompt status
        prompt.status = 'pending'
        db.session.flush()
        
        # Get the agentic AI system
        agent = get_agent()
        
        # Re-process the prompt
        result = agent.process_prompt(prompt.text)
        
        if not result['success']:
            db.session.rollback()
            return jsonify({
                'success': False,
                'error': result.get('error', 'Unknown error occurred')
            }), 500
        
        # Create new task records
        created_tasks = []
        for assignment in result['assignments']:
            task_id = f"{prompt_id}-{len(created_tasks) + 1}"
            
            task = Task(
                id=task_id,
                title=assignment['title'],
                assigned_to=assignment['assigned_to'],
                priority=assignment.get('priority', 'medium'),
                completed=False,
                approved=False,
                prompt_id=prompt_id,
                auto_assigned=True,
                estimated_hours=assignment.get('estimated_hours'),
                required_skills=assignment.get('required_skills', []),
                ai_reasoning=assignment.get('reasoning', '')
            )
            
            db.session.add(task)
            created_tasks.append(task.to_dict())
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'prompt_id': prompt_id,
            'assignments': created_tasks,
            'total_tasks': len(created_tasks)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# Legacy endpoints (kept for backward compatibility)

@ai_bp.route('/assign/<task_id>', methods=['POST'])
def auto_assign_task(task_id):
    """
    Auto-assign a task to the best team member using AI
    This is a placeholder that will be enhanced with ML models
    """
    result = TaskAssigner.auto_assign_task(task_id)
    
    if 'error' in result:
        return jsonify(result), 404
    
    # Optionally apply the assignment
    apply_assignment = request.args.get('apply', 'false').lower() == 'true'
    
    if apply_assignment:
        task = Task.query.get(task_id)
        task.assigned_to = result['assigned_to']
        task.auto_assigned = True
        db.session.commit()
        result['applied'] = True
    else:
        result['applied'] = False
    
    return jsonify(result), 200

@ai_bp.route('/suggest-assignments', methods=['POST'])
def suggest_assignments():
    """
    Suggest assignments for multiple tasks
    
    Request body:
    {
        "task_ids": ["task-1", "task-2", "task-3"]
    }
    """
    data = request.get_json()
    task_ids = data.get('task_ids', [])
    
    if not task_ids:
        return jsonify({'error': 'No task IDs provided'}), 400
    
    suggestions = TaskAssigner.suggest_assignments(task_ids)
    
    return jsonify({
        'suggestions': suggestions,
        'count': len(suggestions)
    }), 200

@ai_bp.route('/workload/calculate/<member_id>', methods=['GET'])
def calculate_workload(member_id):
    """Calculate and update workload for a team member"""
    member = TeamMember.query.get(member_id)
    if not member:
        return jsonify({'error': 'Team member not found'}), 404
    
    workload = TaskAssigner.calculate_workload(member_id)
    
    # Update the member's workload score
    member.workload_score = workload
    db.session.commit()
    
    return jsonify({
        'member_id': member_id,
        'name': member.name,
        'workload_score': workload
    }), 200

@ai_bp.route('/workload/calculate-all', methods=['POST'])
def calculate_all_workloads():
    """Calculate and update workload for all team members"""
    members = TeamMember.query.all()
    results = []
    
    for member in members:
        workload = TaskAssigner.calculate_workload(member.id)
        member.workload_score = workload
        results.append({
            'member_id': member.id,
            'name': member.name,
            'workload_score': workload
        })
    
    db.session.commit()
    
    return jsonify({
        'results': results,
        'count': len(results)
    }), 200

