"""
Tests for data routes
"""
import pytest
import json


class TestDataRoutes:
    """Test cases for data API endpoints"""
    
    def test_get_all_data(self, client, init_database):
        """Test GET /api/data/all - Get all data"""
        response = client.get('/api/data/all')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Check structure matches appData.json
        assert 'teamMembers' in data
        assert 'taskTemplates' in data
        assert 'activePrompt' in data
        assert 'promptHistory' in data
        
        # Verify data
        assert len(data['teamMembers']) == 3
        assert len(data['taskTemplates']) == 2
        assert len(data['promptHistory']) == 1
    
    def test_get_all_data_structure(self, client, init_database):
        """Test GET /api/data/all - Verify data structure"""
        response = client.get('/api/data/all')
        data = json.loads(response.data)
        
        # Check team member structure
        member = data['teamMembers'][0]
        assert 'id' in member
        assert 'name' in member
        assert 'role' in member
        assert 'avatar' in member
        assert 'status' in member
        assert 'skills' in member
        
        # Check task template structure
        template = data['taskTemplates'][0]
        assert 'title' in template
        assert 'assignedTo' in template
        assert 'priority' in template
        
        # Check prompt structure
        prompt = data['promptHistory'][0]
        assert 'id' in prompt
        assert 'text' in prompt
        assert 'timestamp' in prompt
        assert 'status' in prompt
        assert 'tasks' in prompt
    
    def test_get_stats(self, client, init_database):
        """Test GET /api/data/stats - Get project statistics"""
        response = client.get('/api/data/stats')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert 'totalMembers' in data
        assert 'totalTasks' in data
        assert 'completedTasks' in data
        assert 'pendingTasks' in data
        assert 'totalPrompts' in data
        assert 'completionRate' in data
        
        # Verify values
        assert data['totalMembers'] == 3
        assert data['totalTasks'] == 2
        assert data['completedTasks'] == 1
        assert data['pendingTasks'] == 1
        assert data['totalPrompts'] == 1
        assert data['completionRate'] == 50.0
    
    def test_get_stats_empty_database(self, client):
        """Test GET /api/data/stats - Empty database"""
        response = client.get('/api/data/stats')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert data['totalMembers'] == 0
        assert data['totalTasks'] == 0
        assert data['completedTasks'] == 0
        assert data['completionRate'] == 0
    
    def test_get_all_data_empty_database(self, client):
        """Test GET /api/data/all - Empty database"""
        response = client.get('/api/data/all')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        assert data['teamMembers'] == []
        assert data['taskTemplates'] == []
        assert data['promptHistory'] == []
        assert data['activePrompt'] is None
