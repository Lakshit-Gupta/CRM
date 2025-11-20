"""
Tests for AI routes
"""
import pytest
import json


class TestAIRoutes:
    """Test cases for AI API endpoints"""
    
    def test_auto_assign_task(self, client, init_database):
        """Test POST /api/ai/assign/<task_id> - Auto-assign task"""
        response = client.post('/api/ai/assign/task-1')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert 'task_id' in data
        assert 'assigned_to' in data
        assert 'member_name' in data
        assert 'confidence' in data
        assert 'reason' in data
        assert data['applied'] == False
    
    def test_auto_assign_task_with_apply(self, client, init_database):
        """Test POST /api/ai/assign/<task_id>?apply=true - Apply assignment"""
        # Create unassigned task
        task_data = {
            'title': 'Unassigned Task',
            'priority': 'high'
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        task_id = json.loads(response.data)['id']
        
        # Auto-assign with apply
        response = client.post(f'/api/ai/assign/{task_id}?apply=true')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['applied'] == True
        
        # Verify task was assigned
        response = client.get(f'/api/tasks/{task_id}')
        task = json.loads(response.data)
        assert task['assignedTo'] is not None
        assert task['autoAssigned'] == True
    
    def test_auto_assign_nonexistent_task(self, client, init_database):
        """Test POST /api/ai/assign/<task_id> - Task not found"""
        response = client.post('/api/ai/assign/nonexistent')
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_suggest_assignments(self, client, init_database):
        """Test POST /api/ai/suggest-assignments - Batch suggestions"""
        request_data = {
            'task_ids': ['task-1', 'task-2']
        }
        
        response = client.post(
            '/api/ai/suggest-assignments',
            data=json.dumps(request_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert 'suggestions' in data
        assert 'count' in data
        assert len(data['suggestions']) == 2
        assert data['count'] == 2
    
    def test_suggest_assignments_empty_list(self, client, init_database):
        """Test POST /api/ai/suggest-assignments - Empty task list"""
        request_data = {'task_ids': []}
        
        response = client.post(
            '/api/ai/suggest-assignments',
            data=json.dumps(request_data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_calculate_workload(self, client, init_database):
        """Test GET /api/ai/workload/calculate/<member_id> - Calculate workload"""
        response = client.get('/api/ai/workload/calculate/1')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert data['member_id'] == '1'
        assert data['name'] == 'John Doe'
        assert 'workload_score' in data
        assert isinstance(data['workload_score'], (int, float))
    
    def test_calculate_workload_nonexistent_member(self, client, init_database):
        """Test GET /api/ai/workload/calculate/<member_id> - Member not found"""
        response = client.get('/api/ai/workload/calculate/999')
        
        assert response.status_code == 404
    
    def test_calculate_all_workloads(self, client, init_database):
        """Test POST /api/ai/workload/calculate-all - Calculate all workloads"""
        response = client.post('/api/ai/workload/calculate-all')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert 'results' in data
        assert 'count' in data
        assert len(data['results']) == 3
        assert data['count'] == 3
        
        # Verify each result has required fields
        for result in data['results']:
            assert 'member_id' in result
            assert 'name' in result
            assert 'workload_score' in result
    
    def test_workload_calculation_accuracy(self, client, init_database):
        """Test workload calculation is accurate"""
        # Member 1 has 1 active task
        response = client.get('/api/ai/workload/calculate/1')
        data = json.loads(response.data)
        assert data['workload_score'] == 10.0  # 1 task * 10 points
        
        # Member 2 has 0 active tasks (task is completed)
        response = client.get('/api/ai/workload/calculate/2')
        data = json.loads(response.data)
        assert data['workload_score'] == 0.0
        
        # Member 3 has 0 tasks
        response = client.get('/api/ai/workload/calculate/3')
        data = json.loads(response.data)
        assert data['workload_score'] == 0.0
    
    def test_auto_assign_chooses_lowest_workload(self, client, init_database):
        """Test auto-assign chooses member with lowest workload"""
        # Create new task
        task_data = {
            'title': 'Test Assignment',
            'priority': 'high'
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        task_id = json.loads(response.data)['id']
        
        # Auto-assign
        response = client.post(f'/api/ai/assign/{task_id}')
        data = json.loads(response.data)
        
        # Should assign to member with lowest workload (member 2 or 3)
        assert data['assigned_to'] in ['2', '3']
