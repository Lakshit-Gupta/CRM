import json
import os
from extensions import db
from models.team_member import TeamMember
from models.task import Task
from models.prompt import Prompt, TaskTemplate
from datetime import datetime

def initialize_database():
    """Initialize database with data from appData.json if tables are empty"""
    
    # Check if database is already populated
    if TeamMember.query.first() is not None:
        print("Database already initialized")
        return
    
    # Get the path to appData.json
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_path = os.path.join(os.path.dirname(base_dir), 'appData.json')
    
    if not os.path.exists(json_path):
        print(f"Warning: appData.json not found at {json_path}")
        return
    
    # Load data from JSON file
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("Initializing database with data from appData.json...")
    
    # Add team members
    # Define skills based on roles
    role_skills = {
        'Project Leader': ['Project Management', 'Leadership', 'Agile', 'Communication'],
        'Owner': ['Business Strategy', 'Leadership', 'Decision Making'],
        'Lead Developer': ['Python', 'JavaScript', 'Architecture', 'Code Review', 'Mentoring'],
        'UI/UX Designer': ['Figma', 'Adobe XD', 'User Research', 'Prototyping', 'Design Systems'],
        'Product Manager': ['Product Strategy', 'Roadmapping', 'Stakeholder Management', 'Analytics'],
        'Frontend Developer': ['React', 'TypeScript', 'CSS', 'Next.js', 'UI Development'],
        'Backend Developer': ['Python', 'Flask', 'API Design', 'Database', 'System Architecture'],
        'QA Engineer': ['Testing', 'Automation', 'Quality Assurance', 'Bug Tracking'],
        'DevOps Engineer': ['Docker', 'CI/CD', 'AWS', 'Kubernetes', 'Infrastructure']
    }
    
    for member_data in data.get('teamMembers', []):
        role = member_data['role']
        skills = role_skills.get(role, [])
        
        # Assign varied performance scores and workload
        import random
        random.seed(hash(member_data['id']))  # Consistent random values
        
        member = TeamMember(
            id=member_data['id'],
            name=member_data['name'],
            role=role,
            avatar=member_data.get('avatar', '/images/user/user-01.jpg'),
            status=member_data.get('status', 'offline'),
            skills=skills,
            workload_score=random.uniform(10.0, 60.0),  # Random workload 10-60
            performance_score=random.uniform(85.0, 100.0)  # Random performance 85-100
        )
        db.session.add(member)
    
    # Add task templates
    for template_data in data.get('taskTemplates', []):
        template = TaskTemplate(
            title=template_data['title'],
            assigned_to=template_data.get('assignedTo'),
            priority=template_data.get('priority', 'medium')
        )
        db.session.add(template)
    
    # Add prompts and their tasks
    for prompt_data in data.get('promptHistory', []):
        # Create prompt
        prompt = Prompt(
            id=prompt_data['id'],
            text=prompt_data['text'],
            timestamp=datetime.fromisoformat(prompt_data['timestamp'].replace('Z', '+00:00')),
            status=prompt_data.get('status', 'pending')
        )
        db.session.add(prompt)
        
        # Add tasks for this prompt
        for task_data in prompt_data.get('tasks', []):
            task = Task(
                id=task_data['id'],
                title=task_data['title'],
                assigned_to=task_data.get('assignedTo'),
                priority=task_data.get('priority', 'medium'),
                completed=task_data.get('completed', False),
                approved=task_data.get('approved', False),
                prompt_id=prompt_data['id'],
                auto_assigned=False,
                estimated_hours=None,
                required_skills=[]
            )
            db.session.add(task)
    
    # Commit all changes
    db.session.commit()
    print("Database initialized successfully!")
