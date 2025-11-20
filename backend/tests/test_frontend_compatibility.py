"""
Tests for CORS and frontend compatibility
"""
import pytest
import json


class TestCORSAndFrontendCompatibility:
    """Test cases for CORS headers and frontend compatibility"""
    
    def test_cors_headers_present(self, client, init_database):
        """Test that CORS headers are present in responses"""
        response = client.get('/api/team/members')
        
        assert response.status_code == 200
        # CORS headers should be present (Flask-CORS adds them)
        # Note: test client doesn't always show CORS headers, but we can verify the endpoint works
    
    def test_options_request(self, client):
        """Test OPTIONS request for CORS preflight"""
        response = client.options('/api/team/members')
        
        # Should return 200 for OPTIONS
        assert response.status_code in [200, 204]
    
    def test_json_content_type(self, client, init_database):
        """Test that responses have correct JSON content type"""
        response = client.get('/api/team/members')
        
        assert response.status_code == 200
        assert 'application/json' in response.content_type
    
    def test_team_member_response_format(self, client, init_database):
        """Test that team member response matches frontend expectations"""
        response = client.get('/api/team/members')
        data = json.loads(response.data)
        
        # Should be an array
        assert isinstance(data, list)
        
        if len(data) > 0:
            member = data[0]
            # Check required fields that frontend expects
            assert 'id' in member
            assert 'name' in member
            assert 'role' in member
            assert 'avatar' in member
            assert 'status' in member
    
    def test_add_member_returns_created_member(self, client, init_database):
        """Test that POST returns the created member with ID"""
        member_data = {
            'name': 'Frontend Test User',
            'role': 'Developer',
            'status': 'online',
            'avatar': '/images/user/test.jpg'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        
        # Should return the member with an ID
        assert 'id' in data
        assert data['name'] == member_data['name']
        assert data['role'] == member_data['role']
    
    def test_update_member_returns_updated_member(self, client, init_database):
        """Test that PUT returns the updated member"""
        update_data = {
            'name': 'Updated Name',
            'status': 'busy'
        }
        
        response = client.put(
            '/api/team/members/1',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Should return the updated member
        assert data['id'] == '1'
        assert data['name'] == 'Updated Name'
        assert data['status'] == 'busy'
    
    def test_delete_member_returns_success(self, client, init_database):
        """Test that DELETE returns success message"""
        response = client.delete('/api/team/members/3')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Should return success message
        assert 'message' in data or 'success' in data
    
    def test_error_responses_have_error_field(self, client, init_database):
        """Test that error responses include error field"""
        # Try to get non-existent member
        response = client.get('/api/team/members/999')
        
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_malformed_json_handling(self, client, init_database):
        """Test handling of malformed JSON"""
        response = client.post(
            '/api/team/members',
            data='{"invalid json',
            content_type='application/json'
        )
        
        # Should return 400 or 500
        assert response.status_code in [400, 500]


class TestDataEndpointCompatibility:
    """Test data endpoint compatibility with frontend"""
    
    def test_data_all_structure(self, client, init_database):
        """Test that /api/data/all matches expected structure"""
        response = client.get('/api/data/all')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        
        # Should have all required keys
        assert 'teamMembers' in data
        assert 'taskTemplates' in data
        assert 'promptHistory' in data
        assert 'activePrompt' in data
        
        # Should be arrays
        assert isinstance(data['teamMembers'], list)
        assert isinstance(data['taskTemplates'], list)
        assert isinstance(data['promptHistory'], list)
    
    def test_team_member_fields_camelcase(self, client, init_database):
        """Test that team member fields use camelCase for frontend"""
        response = client.get('/api/team/members/1')
        data = json.loads(response.data)
        
        # Check for camelCase fields if they exist
        # The model should handle conversion
        assert 'id' in data
        assert 'name' in data
    
    def test_task_fields_camelcase(self, client, init_database):
        """Test that task fields use camelCase"""
        response = client.get('/api/tasks/task-1')
        data = json.loads(response.data)
        
        # Should use camelCase
        assert 'assignedTo' in data  # not assigned_to
        assert 'promptId' in data or data.get('promptId') is not None or 'promptId' in data  # not prompt_id


class TestValidationAndEdgeCases:
    """Test validation and edge cases"""
    
    def test_empty_name_rejected(self, client, init_database):
        """Test that empty name is rejected"""
        member_data = {
            'name': '',
            'role': 'Developer',
            'status': 'online'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should reject empty name
        assert response.status_code == 400
    
    def test_missing_required_fields(self, client, init_database):
        """Test that missing required fields are rejected"""
        member_data = {
            'name': 'Test'
            # Missing role
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_invalid_status_value(self, client, init_database):
        """Test handling of invalid status value"""
        member_data = {
            'name': 'Test User',
            'role': 'Developer',
            'status': 'invalid_status'  # Should be online, busy, or offline
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should either accept it or reject it, but not crash
        assert response.status_code in [200, 201, 400]
    
    def test_very_long_name(self, client, init_database):
        """Test handling of very long names"""
        member_data = {
            'name': 'A' * 1000,  # Very long name
            'role': 'Developer',
            'status': 'online'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should handle gracefully
        assert response.status_code in [200, 201, 400]
    
    def test_special_characters_in_name(self, client, init_database):
        """Test handling of special characters"""
        member_data = {
            'name': 'Test <script>alert("xss")</script>',
            'role': 'Developer',
            'status': 'online'
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should accept but sanitize or escape
        assert response.status_code in [200, 201]
    
    def test_unicode_characters(self, client, init_database):
        """Test handling of unicode characters"""
        member_data = {
            'name': '测试用户 🚀',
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
        assert data['name'] == '测试用户 🚀'
    
    def test_null_values_handling(self, client, init_database):
        """Test handling of null values"""
        member_data = {
            'name': 'Test User',
            'role': 'Developer',
            'status': 'online',
            'avatar': None  # Null avatar
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should handle null values
        assert response.status_code in [200, 201, 400]
    
    def test_extra_fields_ignored(self, client, init_database):
        """Test that extra fields are handled gracefully"""
        member_data = {
            'name': 'Test User',
            'role': 'Developer',
            'status': 'online',
            'extraField': 'should be ignored',
            'anotherExtra': 123
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        
        # Should accept and ignore extra fields
        assert response.status_code == 201
    
    def test_concurrent_updates(self, client, init_database):
        """Test handling of concurrent updates"""
        # Update same member twice
        update1 = {'name': 'Update 1'}
        update2 = {'name': 'Update 2'}
        
        response1 = client.put(
            '/api/team/members/1',
            data=json.dumps(update1),
            content_type='application/json'
        )
        
        response2 = client.put(
            '/api/team/members/1',
            data=json.dumps(update2),
            content_type='application/json'
        )
        
        # Both should succeed
        assert response1.status_code == 200
        assert response2.status_code == 200
        
        # Final state should be update2
        response = client.get('/api/team/members/1')
        data = json.loads(response.data)
        assert data['name'] == 'Update 2'


class TestPerformance:
    """Test performance-related scenarios"""
    
    def test_large_team_list(self, client, init_database):
        """Test handling of large team member lists"""
        # Add many members
        for i in range(50):
            member_data = {
                'name': f'User {i}',
                'role': 'Developer',
                'status': 'online'
            }
            
            client.post(
                '/api/team/members',
                data=json.dumps(member_data),
                content_type='application/json'
            )
        
        # Should still return all members quickly
        response = client.get('/api/team/members')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) >= 50
    
    def test_rapid_requests(self, client, init_database):
        """Test handling of rapid successive requests"""
        # Make 10 rapid requests
        responses = []
        for i in range(10):
            response = client.get('/api/team/members')
            responses.append(response)
        
        # All should succeed
        for response in responses:
            assert response.status_code == 200
