"""
Pytest configuration and fixtures for testing
"""
import pytest
import os
import sys
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from extensions import db
from models.team_member import TeamMember
from models.task import Task
from models.prompt import Prompt, TaskTemplate


@pytest.fixture(scope='session')
def app():
    """Create application for testing"""
    # Create app with testing config
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # In-memory database
    app.config['WTF_CSRF_ENABLED'] = False
    
    return app


@pytest.fixture(scope='function')
def database(app):
    """
    Base database fixture that handles creating and dropping tables.
    This ensures tables exist for all tests.
    """
    with app.app_context():
        db.create_all()
        yield db
        db.session.remove()
        db.drop_all()


@pytest.fixture(scope='function')
def client(app, database):
    """
    Create test client.
    Depends on database fixture to ensure tables exist.
    """
    with app.test_client() as client:
        yield client


@pytest.fixture(scope='function')
def init_database(app, database):
    """
    Initialize database with test data.
    Depends on database fixture which handles table creation.
    """
    # Add test team members
    members = [
        TeamMember(
            id='1',
            name='John Doe',
            role='Developer',
            avatar='/images/user/user-01.jpg',
            status='online',
            skills=['Python', 'Flask'],
            workload_score=30.0,
            performance_score=95.0
        ),
        TeamMember(
            id='2',
            name='Jane Smith',
            role='Designer',
            avatar='/images/user/user-02.jpg',
            status='busy',
            skills=['UI/UX', 'Figma'],
            workload_score=50.0,
            performance_score=90.0
        ),
        TeamMember(
            id='3',
            name='Bob Johnson',
            role='QA Engineer',
            avatar='/images/user/user-03.jpg',
            status='offline',
            skills=['Testing', 'Automation'],
            workload_score=20.0,
            performance_score=85.0
        )
    ]
    
    for member in members:
        db.session.add(member)
    
    # Add test task templates
    templates = [
        TaskTemplate(
            title='Design UI mockups',
            assigned_to='2',
            priority='high'
        ),
        TaskTemplate(
            title='Write unit tests',
            assigned_to='3',
            priority='medium'
        )
    ]
    
    for template in templates:
        db.session.add(template)
    
    # Add test prompt
    prompt = Prompt(
        id='101',
        text='Build a new feature',
        timestamp=datetime.utcnow(),
        status='approved'
    )
    db.session.add(prompt)
    
    # Add test tasks
    tasks = [
        Task(
            id='task-1',
            title='Implement login',
            assigned_to='1',
            priority='high',
            completed=False,
            approved=True,
            prompt_id='101',
            auto_assigned=False,
            estimated_hours=8.0,
            required_skills=['Python', 'Authentication']
        ),
        Task(
            id='task-2',
            title='Design homepage',
            assigned_to='2',
            priority='medium',
            completed=True,
            approved=True,
            prompt_id='101',
            auto_assigned=False,
            estimated_hours=6.0,
            required_skills=['UI/UX']
        )
    ]
    
    for task in tasks:
        db.session.add(task)
    
    db.session.commit()
    
    yield db
    
    # No need to drop tables here, database fixture handles it
    # Just clean up the session
    db.session.rollback()


@pytest.fixture
def sample_team_member():
    """Sample team member data for testing"""
    return {
        'name': 'Test User',
        'role': 'Tester',
        'status': 'online',
        'skills': ['Testing', 'Python']
    }


@pytest.fixture
def sample_task():
    """Sample task data for testing"""
    return {
        'title': 'Test Task',
        'priority': 'high',
        'assignedTo': '1',
        'requiredSkills': ['Python']
    }


@pytest.fixture
def sample_prompt():
    """Sample prompt data for testing"""
    return {
        'text': 'Create a test feature',
        'status': 'pending'
    }
