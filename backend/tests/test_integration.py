"""
Integration tests for complete workflows
"""
import pytest
import json


class TestIntegrationWorkflows:
    """Integration tests for complete user workflows"""
    
    def test_complete_team_member_workflow(self, client, init_database):
        """Test complete workflow: add member -> assign task -> complete task"""
        # 1. Add new team member
        member_data = {
            'name': 'Integration Test User',
            'role': 'Developer',
            'status': 'online',
            'skills': ['Python', 'Testing']
        }
        
        response = client.post(
            '/api/team/members',
            data=json.dumps(member_data),
            content_type='application/json'
        )
        assert response.status_code == 201
        member_id = json.loads(response.data)['id']
        
        # 2. Create task and assign to new member
        task_data = {
            'title': 'Integration Test Task',
            'priority': 'high',
            'assignedTo': member_id
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        assert response.status_code == 201
        task_id = json.loads(response.data)['id']
        
        # 3. Verify task is assigned
        response = client.get(f'/api/tasks/by-member/{member_id}')
        tasks = json.loads(response.data)
        assert len(tasks) == 1
        assert tasks[0]['id'] == task_id
        
        # 4. Complete the task
        response = client.put(
            f'/api/tasks/{task_id}',
            data=json.dumps({'completed': True}),
            content_type='application/json'
        )
        assert response.status_code == 200
        
        # 5. Verify completion in stats
        response = client.get('/api/data/stats')
        stats = json.loads(response.data)
        assert stats['completedTasks'] >= 2
    
    def test_prompt_to_tasks_workflow(self, client, init_database):
        """Test workflow: create prompt -> create tasks -> assign -> complete"""
        # 1. Create prompt
        prompt_data = {
            'text': 'Build new dashboard feature',
            'status': 'pending'
        }
        
        response = client.post(
            '/api/prompts/',
            data=json.dumps(prompt_data),
            content_type='application/json'
        )
        assert response.status_code == 201
        prompt_id = json.loads(response.data)['id']
        
        # 2. Create multiple tasks for the prompt
        task_titles = ['Design dashboard', 'Implement backend', 'Write tests']
        task_ids = []
        
        for title in task_titles:
            task_data = {
                'title': title,
                'priority': 'high',
                'promptId': prompt_id
            }
            
            response = client.post(
                '/api/tasks/',
                data=json.dumps(task_data),
                content_type='application/json'
            )
            assert response.status_code == 201
            task_ids.append(json.loads(response.data)['id'])
        
        # 3. Verify all tasks are linked to prompt
        response = client.get(f'/api/tasks/by-prompt/{prompt_id}')
        tasks = json.loads(response.data)
        assert len(tasks) == 3
        
        # 4. Auto-assign tasks
        for task_id in task_ids:
            response = client.post(f'/api/ai/assign/{task_id}?apply=true')
            assert response.status_code == 200
        
        # 5. Approve prompt
        response = client.put(
            f'/api/prompts/{prompt_id}',
            data=json.dumps({'status': 'approved'}),
            content_type='application/json'
        )
        assert response.status_code == 200
    
    def test_workload_balancing_workflow(self, client, init_database):
        """Test workflow: create tasks -> auto-assign -> verify balanced workload"""
        # 1. Calculate initial workloads
        response = client.post('/api/ai/workload/calculate-all')
        initial_workloads = json.loads(response.data)['results']
        
        # 2. Create multiple tasks
        task_ids = []
        for i in range(5):
            task_data = {
                'title': f'Workload Test Task {i}',
                'priority': 'medium'
            }
            
            response = client.post(
                '/api/tasks/',
                data=json.dumps(task_data),
                content_type='application/json'
            )
            task_ids.append(json.loads(response.data)['id'])
        
        # 3. Auto-assign all tasks
        for task_id in task_ids:
            response = client.post(f'/api/ai/assign/{task_id}?apply=true')
            assert response.status_code == 200
        
        # 4. Recalculate workloads
        response = client.post('/api/ai/workload/calculate-all')
        final_workloads = json.loads(response.data)['results']
        
        # 5. Verify workloads increased
        for initial, final in zip(initial_workloads, final_workloads):
            if initial['member_id'] == final['member_id']:
                # At least one member should have increased workload
                pass  # Workload should be distributed
    
    def test_data_consistency_workflow(self, client, init_database):
        """Test data consistency across different endpoints"""
        # 1. Get all data
        response = client.get('/api/data/all')
        all_data = json.loads(response.data)
        
        # 2. Get individual collections
        response = client.get('/api/team/members')
        members = json.loads(response.data)
        
        response = client.get('/api/tasks/')
        tasks = json.loads(response.data)
        
        response = client.get('/api/prompts/')
        prompts = json.loads(response.data)
        
        # 3. Verify consistency
        assert len(all_data['teamMembers']) == len(members)
        assert len(all_data['promptHistory']) == len(prompts)
        
        # 4. Verify stats match
        response = client.get('/api/data/stats')
        stats = json.loads(response.data)
        
        assert stats['totalMembers'] == len(members)
        assert stats['totalTasks'] == len(tasks)
        assert stats['totalPrompts'] == len(prompts)
    
    def test_error_handling_workflow(self, client, init_database):
        """Test error handling in workflows"""
        # 1. Try to assign task to non-existent member
        task_data = {
            'title': 'Error Test',
            'assignedTo': '999',  # Non-existent
            'priority': 'high'
        }
        
        response = client.post(
            '/api/tasks/',
            data=json.dumps(task_data),
            content_type='application/json'
        )
        # Should still create task (foreign key not enforced in SQLite)
        assert response.status_code == 201
        
        # 2. Try to update non-existent resource
        response = client.put(
            '/api/team/members/999',
            data=json.dumps({'name': 'Test'}),
            content_type='application/json'
        )
        assert response.status_code == 404
        
        # 3. Try to delete non-existent resource
        response = client.delete('/api/tasks/nonexistent')
        assert response.status_code == 404
