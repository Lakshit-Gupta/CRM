"""
Tests for team member routes
"""
import pytest
import json


class TestTeamMemberRoutes:
    """Test cases for team member API endpoints"""
    
    def test_get_all_team_members(self, client, init_database):
        """Test GET /api/team/members - Get all team members"""
        response = client.get('/api/team/members')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 3
        assert data[0]['name'] == 'John Doe'
    
    def test_get_team_member_by_id(self, client, init_database):
        """Test GET /api/team/members/<id> - Get specific team member"""
        response = client.get('/api/team/members/1')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == '1'
        assert data['name'] == 'John Doe'
        assert data['role'] == 'Developer'
        assert 'skills' in data
        assert 'workload_score' in data
    
    def test_get_nonexistent_team_member(self, client, init_database):
        """Test GET /api/team/members/<id> - Member not found"""
        response = client.get('/api/team/members/999')
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_add_team_member(self, client, init_database, sample_team_member):
        """Test POST /api/team/members - Add new team member"""
        response = client.post(
            '/api/team/members',
            data=json.dumps(sample_team_member),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['name'] == sample_team_member['name']
        assert data['role'] == sample_team_member['role']
        assert 'id' in data
        
        # Verify member was added
        response = client.get('/api/team/members')
        data = json.loads(response.data)
        assert len(data) == 4
    
    def test_add_team_member_missing_fields(self, client, init_database):
        """Test POST /api/team/members - Missing required fields"""
        incomplete_member = {'name': 'Test'}  # Missing role
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(incomplete_member),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_team_member(self, client, init_database):
        """Test PUT /api/team/members/<id> - Update team member"""
        update_data = {
            'name': 'John Updated',
            'status': 'busy',
            'skills': ['Python', 'Flask', 'React']
        }
        
        response = client.put(
            '/api/team/members/1',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['name'] == 'John Updated'
        assert data['status'] == 'busy'
        assert len(data['skills']) == 3
    
    def test_update_nonexistent_team_member(self, client, init_database):
        """Test PUT /api/team/members/<id> - Member not found"""
        update_data = {'name': 'Test'}
        
        response = client.put(
            '/api/team/members/999',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_delete_team_member(self, client, init_database):
        """Test DELETE /api/team/members/<id> - Delete team member"""
        response = client.delete('/api/team/members/3')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Verify member was deleted
        response = client.get('/api/team/members')
        data = json.loads(response.data)
        assert len(data) == 2
    
    def test_delete_nonexistent_team_member(self, client, init_database):
        """Test DELETE /api/team/members/<id> - Member not found"""
        response = client.delete('/api/team/members/999')
        
        assert response.status_code == 404
    
    def test_get_member_workload(self, client, init_database):
        """Test GET /api/team/members/<id>/workload - Get member workload"""
        response = client.get('/api/team/members/1/workload')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['member_id'] == '1'
        assert data['name'] == 'John Doe'
        assert 'active_tasks' in data
        assert 'workload_score' in data
        assert 'skills' in data
    
    def test_add_team_member_with_custom_id(self, client, init_database):
        """Test POST /api/team/members - Add member with custom ID"""
        member_data = {
            'id': 'custom-123',
            'name': 'Custom User',
            'role': 'Developer',
            'status': 'online'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['id'] == 'custom-123'
    
    def test_add_duplicate_team_member_id(self, client, init_database):
        """Test POST /api/team/members - Duplicate ID error"""
        member_data = {
            'id': '1',  # Already exists
            'name': 'Duplicate',
            'role': 'Developer'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        assert response.status_code == 409
        data = json.loads(response.data)
        assert 'error' in data
