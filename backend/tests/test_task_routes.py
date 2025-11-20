"""
Tests for task routes
"""
import pytest
import json


class TestTaskRoutes:
    """Test cases for task API endpoints"""
    
    def test_get_all_tasks(self, client, init_database):
        """Test GET /api/tasks/ - Get all tasks"""
        response = client.get('/api/tasks/')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 2
    
    def test_get_task_by_id(self, client, init_database):
        """Test GET /api/tasks/<id> - Get specific task"""
        response = client.get('/api/tasks/task-1')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == 'task-1'
        assert data['title'] == 'Implement login'
        assert data['priority'] == 'high'
        assert data['assignedTo'] == '1'
    
    def test_get_nonexistent_task(self, client, init_database):
        """Test GET /api/tasks/<id> - Task not found"""
        response = client.get('/api/tasks/nonexistent')
        
        assert response.status_code == 404
    
    def test_create_task(self, client, init_database, sample_task):
        """Test POST /api/tasks/ - Create new task"""
        response = client.post(
            '/api/tasks/',
            data=json.dumps(sample_task),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == sample_task['title']
        assert data['priority'] == sample_task['priority']
        assert 'id' in data
    
    def test_create_task_missing_title(self, client, init_database):
        """Test POST /api/tasks/ - Missing title"""
        task_data = {'priority': 'high'}
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_update_task(self, client, init_database):
        """Test PUT /api/tasks/<id> - Update task"""
        update_data = {
            'title': 'Updated Task',
            'completed': True,
            'priority': 'low'
        }
        
        response = client.put(
            '/api/tasks/task-1',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['title'] == 'Updated Task'
        assert data['completed'] == True
        assert data['priority'] == 'low'
    
    def test_update_nonexistent_task(self, client, init_database):
        """Test PUT /api/tasks/<id> - Task not found"""
        update_data = {'title': 'Test'}
        
        response = client.put(
            '/api/tasks/nonexistent',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_delete_task(self, client, init_database):
        """Test DELETE /api/tasks/<id> - Delete task"""
        response = client.delete('/api/tasks/task-2')
        
        assert response.status_code == 200
        
        # Verify task was deleted
        response = client.get('/api/tasks/')
        data = json.loads(response.data)
        assert len(data) == 1
    
    def test_delete_nonexistent_task(self, client, init_database):
        """Test DELETE /api/tasks/<id> - Task not found"""
        response = client.delete('/api/tasks/nonexistent')
        
        assert response.status_code == 404
    
    def test_get_tasks_by_member(self, client, init_database):
        """Test GET /api/tasks/by-member/<id> - Filter by member"""
        response = client.get('/api/tasks/by-member/1')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 1
        assert data[0]['assignedTo'] == '1'
    
    def test_get_tasks_by_prompt(self, client, init_database):
        """Test GET /api/tasks/by-prompt/<id> - Filter by prompt"""
        response = client.get('/api/tasks/by-prompt/101')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 2
        assert all(task['promptId'] == '101' for task in data)
    
    def test_get_task_templates(self, client, init_database):
        """Test GET /api/tasks/templates - Get all templates"""
        response = client.get('/api/tasks/templates')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 2
    
    def test_create_task_template(self, client, init_database):
        """Test POST /api/tasks/templates - Create template"""
        template_data = {
            'title': 'New Template',
            'assignedTo': '1',
            'priority': 'medium'
        }
        
        response = client.post(
            '/api/tasks/templates',
            data=json.dumps(template_data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['title'] == template_data['title']
    
    def test_create_task_with_custom_id(self, client, init_database):
        """Test POST /api/tasks/ - Create task with custom ID"""
        task_data = {
            'id': 'custom-task-1',
            'title': 'Custom Task',
            'priority': 'high'
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['id'] == 'custom-task-1'
    
    def test_task_completion_workflow(self, client, init_database):
        """Test task completion workflow"""
        # Create task
        task_data = {
            'title': 'Workflow Test',
            'priority': 'high',
            'assignedTo': '1'
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        task_id = json.loads(response.data)['id']
        
        # Mark as completed
        response = client.put(
            f'/api/tasks/{task_id}',
            data=json.dumps({'completed': True}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['completed'] == True
        
        # Mark as approved
        response = client.put(
            f'/api/tasks/{task_id}',
            data=json.dumps({'approved': True}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['approved'] == True
