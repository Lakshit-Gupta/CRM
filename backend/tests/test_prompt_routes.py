"""
Tests for prompt routes
"""
import pytest
import json


class TestPromptRoutes:
    """Test cases for prompt API endpoints"""
    
    def test_get_all_prompts(self, client, init_database):
        """Test GET /api/prompts/ - Get all prompts"""
        response = client.get('/api/prompts/')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) == 1
    
    def test_get_prompt_by_id(self, client, init_database):
        """Test GET /api/prompts/<id> - Get specific prompt"""
        response = client.get('/api/prompts/101')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == '101'
        assert data['text'] == 'Build a new feature'
        assert 'tasks' in data
        assert len(data['tasks']) == 2
    
    def test_get_nonexistent_prompt(self, client, init_database):
        """Test GET /api/prompts/<id> - Prompt not found"""
        response = client.get('/api/prompts/999')
        
        assert response.status_code == 404
    
    def test_create_prompt(self, client, init_database, sample_prompt):
        """Test POST /api/prompts/ - Create new prompt"""
        response = client.post(
            '/api/prompts/',
            data=json.dumps(sample_prompt),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['text'] == sample_prompt['text']
        assert data['status'] == sample_prompt['status']
        assert 'id' in data
    
    def test_create_prompt_missing_text(self, client, init_database):
        """Test POST /api/prompts/ - Missing text"""
        prompt_data = {'status': 'pending'}
        
        response = client.post(
            '/api/prompts/',
            data=json.dumps(prompt_data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_update_prompt(self, client, init_database):
        """Test PUT /api/prompts/<id> - Update prompt"""
        update_data = {
            'text': 'Updated feature request',
            'status': 'approved'
        }
        
        response = client.put(
            '/api/prompts/101',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['text'] == 'Updated feature request'
        assert data['status'] == 'approved'
    
    def test_update_nonexistent_prompt(self, client, init_database):
        """Test PUT /api/prompts/<id> - Prompt not found"""
        update_data = {'text': 'Test'}
        
        response = client.put(
            '/api/prompts/999',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_delete_prompt(self, client, init_database):
        """Test DELETE /api/prompts/<id> - Delete prompt"""
        response = client.delete('/api/prompts/101')
        
        assert response.status_code == 200
        
        # Verify prompt was deleted
        response = client.get('/api/prompts/')
        data = json.loads(response.data)
        assert len(data) == 0
    
    def test_delete_nonexistent_prompt(self, client, init_database):
        """Test DELETE /api/prompts/<id> - Prompt not found"""
        response = client.delete('/api/prompts/999')
        
        assert response.status_code == 404
    
    def test_get_active_prompt(self, client, init_database):
        """Test GET /api/prompts/active - Get active prompt"""
        # Create a pending prompt
        prompt_data = {
            'text': 'Active prompt test',
            'status': 'pending'
        }
        
        client.post(
            '/api/prompts/',
            data=json.dumps(prompt_data),
            content_type='application/json'
        )
        
        response = client.get('/api/prompts/active')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data is not None
        assert data['status'] == 'pending'
    
    def test_get_active_prompt_none(self, client, init_database):
        """Test GET /api/prompts/active - No active prompt"""
        # Update existing prompt to approved
        client.put(
            '/api/prompts/101',
            data=json.dumps({'status': 'approved'}),
            content_type='application/json'
        )
        
        response = client.get('/api/prompts/active')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data is None
    
    def test_prompt_status_workflow(self, client, init_database):
        """Test prompt status workflow"""
        # Create prompt
        prompt_data = {
            'text': 'Workflow test',
            'status': 'pending'
        }
        
        response = client.post(
            '/api/prompts/',
            data=json.dumps(prompt_data),
            content_type='application/json'
        )
        prompt_id = json.loads(response.data)['id']
        
        # Approve prompt
        response = client.put(
            f'/api/prompts/{prompt_id}',
            data=json.dumps({'status': 'approved'}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'approved'
        
        # Reject prompt
        response = client.put(
            f'/api/prompts/{prompt_id}',
            data=json.dumps({'status': 'rejected'}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'rejected'
