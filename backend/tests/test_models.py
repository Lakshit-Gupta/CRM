"""
Tests for database models
"""
import pytest
from datetime import datetime
from models.team_member import TeamMember
from models.task import Task
from models.prompt import Prompt, TaskTemplate


class TestTeamMemberModel:
    """Test cases for TeamMember model"""
    
    def test_create_team_member(self, app, init_database):
        """Test creating a team member"""
        with app.app_context():
            member = TeamMember.query.get('1')
            
            assert member is not None
            assert member.name == 'John Doe'
            assert member.role == 'Developer'
            assert member.status == 'online'
            assert isinstance(member.skills, list)
    
    def test_team_member_to_dict(self, app, init_database):
        """Test TeamMember to_dict method"""
        with app.app_context():
            member = TeamMember.query.get('1')
            data = member.to_dict()
            
            assert data['id'] == '1'
            assert data['name'] == 'John Doe'
            assert 'skills' in data
            assert 'workload_score' in data
            assert 'performance_score' in data
    
    def test_team_member_relationships(self, app, init_database):
        """Test TeamMember task relationships"""
        with app.app_context():
            member = TeamMember.query.get('1')
            
            assert hasattr(member, 'tasks')
            assert len(member.tasks) == 1
            assert member.tasks[0].title == 'Implement login'


class TestTaskModel:
    """Test cases for Task model"""
    
    def test_create_task(self, app, init_database):
        """Test creating a task"""
        with app.app_context():
            task = Task.query.get('task-1')
            
            assert task is not None
            assert task.title == 'Implement login'
            assert task.priority == 'high'
            assert task.assigned_to == '1'
    
    def test_task_to_dict(self, app, init_database):
        """Test Task to_dict method"""
        with app.app_context():
            task = Task.query.get('task-1')
            data = task.to_dict()
            
            assert data['id'] == 'task-1'
            assert data['title'] == 'Implement login'
            assert data['assignedTo'] == '1'  # camelCase
            assert data['priority'] == 'high'
            assert 'requiredSkills' in data
    
    def test_task_relationships(self, app, init_database):
        """Test Task relationships"""
        with app.app_context():
            task = Task.query.get('task-1')
            
            # Test assignee relationship
            assert task.assignee is not None
            assert task.assignee.name == 'John Doe'
            
            # Test prompt relationship
            assert task.prompt is not None
            assert task.prompt.text == 'Build a new feature'


class TestPromptModel:
    """Test cases for Prompt model"""
    
    def test_create_prompt(self, app, init_database):
        """Test creating a prompt"""
        with app.app_context():
            prompt = Prompt.query.get('101')
            
            assert prompt is not None
            assert prompt.text == 'Build a new feature'
            assert prompt.status == 'approved'
    
    def test_prompt_to_dict(self, app, init_database):
        """Test Prompt to_dict method"""
        with app.app_context():
            prompt = Prompt.query.get('101')
            data = prompt.to_dict()
            
            assert data['id'] == '101'
            assert data['text'] == 'Build a new feature'
            assert 'tasks' in data
            assert len(data['tasks']) == 2
    
    def test_prompt_relationships(self, app, init_database):
        """Test Prompt task relationships"""
        with app.app_context():
            prompt = Prompt.query.get('101')
            
            assert hasattr(prompt, 'tasks')
            assert len(prompt.tasks) == 2


class TestTaskTemplateModel:
    """Test cases for TaskTemplate model"""
    
    def test_create_task_template(self, app, init_database):
        """Test creating a task template"""
        with app.app_context():
            templates = TaskTemplate.query.all()
            
            assert len(templates) == 2
            assert templates[0].title == 'Design UI mockups'
    
    def test_task_template_to_dict(self, app, init_database):
        """Test TaskTemplate to_dict method"""
        with app.app_context():
            template = TaskTemplate.query.first()
            data = template.to_dict()
            
            assert 'title' in data
            assert 'assignedTo' in data  # camelCase
            assert 'priority' in data
