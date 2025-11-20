import requests
import json

BASE_URL = 'http://localhost:5000/api'

def test_get_all_data():
    """Test getting all data"""
    print("\n=== Testing GET /api/data/all ===")
    response = requests.get(f'{BASE_URL}/data/all')
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Team Members: {len(data['teamMembers'])}")
    print(f"Task Templates: {len(data['taskTemplates'])}")
    print(f"Prompt History: {len(data['promptHistory'])}")
    return data

def test_add_team_member():
    """Test adding a team member"""
    print("\n=== Testing POST /api/team/members ===")
    new_member = {
        "name": "Test User",
        "role": "QA Tester",
        "status": "online",
        "skills": ["Testing", "Automation"]
    }
    response = requests.post(f'{BASE_URL}/team/members', json=new_member)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        member = response.json()
        print(f"Created member: {member['name']} (ID: {member['id']})")
        return member
    else:
        print(f"Error: {response.text}")
        return None

def test_get_team_members():
    """Test getting all team members"""
    print("\n=== Testing GET /api/team/members ===")
    response = requests.get(f'{BASE_URL}/team/members')
    print(f"Status: {response.status_code}")
    members = response.json()
    print(f"Total members: {len(members)}")
    for member in members[:3]:  # Show first 3
        print(f"  - {member['name']}: {member['role']}")
    return members

def test_create_task():
    """Test creating a task"""
    print("\n=== Testing POST /api/tasks/ ===")
    new_task = {
        "title": "Test API Integration",
        "priority": "high",
        "assignedTo": "2",
        "requiredSkills": ["Python", "Flask"]
    }
    response = requests.post(f'{BASE_URL}/tasks/', json=new_task)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        task = response.json()
        print(f"Created task: {task['title']} (ID: {task['id']})")
        return task
    else:
        print(f"Error: {response.text}")
        return None

def test_ai_auto_assign():
    """Test AI auto-assignment"""
    print("\n=== Testing POST /api/ai/assign/<task_id> ===")
    # First create a task
    new_task = {
        "title": "AI Assignment Test Task",
        "priority": "medium"
    }
    response = requests.post(f'{BASE_URL}/tasks/', json=new_task)
    task = response.json()
    task_id = task['id']
    
    # Now try to auto-assign it
    response = requests.post(f'{BASE_URL}/ai/assign/{task_id}?apply=true')
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Assigned to: {result['member_name']} (Confidence: {result['confidence']})")
        print(f"Reason: {result['reason']}")
        return result
    else:
        print(f"Error: {response.text}")
        return None

def test_get_stats():
    """Test getting project statistics"""
    print("\n=== Testing GET /api/data/stats ===")
    response = requests.get(f'{BASE_URL}/data/stats')
    print(f"Status: {response.status_code}")
    stats = response.json()
    print(f"Total Members: {stats['totalMembers']}")
    print(f"Total Tasks: {stats['totalTasks']}")
    print(f"Completed Tasks: {stats['completedTasks']}")
    print(f"Completion Rate: {stats['completionRate']}%")
    return stats

if __name__ == '__main__':
    print("=" * 60)
    print("Flask Backend API Test Suite")
    print("=" * 60)
    
    try:
        # Run tests
        test_get_all_data()
        test_get_team_members()
        test_add_team_member()
        test_create_task()
        test_ai_auto_assign()
        test_get_stats()
        
        print("\n" + "=" * 60)
        print("All tests completed successfully! ✓")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the server.")
        print("Make sure the Flask server is running on http://localhost:5000")
    except Exception as e:
        print(f"\n❌ Error: {e}")
