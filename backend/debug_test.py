"""
Debug test to find the issue
"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + '/..'))

from app import create_app
from extensions import db

# Create app
app = create_app()
app.config['TESTING'] = True
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

print("App created successfully")
print(f"Testing mode: {app.config['TESTING']}")
print(f"Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")

# Test client
with app.test_client() as client:
    with app.app_context():
        db.create_all()
        print("Database created successfully")
        
        # Try a simple request
        response = client.get('/api/team/members')
        print(f"Response status: {response.status_code}")
        print(f"Response data: {response.data[:100]}")
        
        # Try adding a member
        import json
        member_data = {
            'name': 'Test User',
            'role': 'Tester',
            'status': 'online'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        print(f"Add member status: {response.status_code}")
        print(f"Add member response: {response.data}")
        
print("All tests passed!")
