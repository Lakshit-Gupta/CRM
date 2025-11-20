# Frontend Integration Guide

## Overview
This guide will help you integrate your React frontend with the Flask backend API.

## Backend Setup (Already Done)
The backend is running on `http://localhost:5000` with the following features:
- ✅ RESTful API with CORS enabled
- ✅ Database initialized with data from `appData.json`
- ✅ Team member management
- ✅ Task management
- ✅ AI auto-assignment (placeholder)

## Step 1: Replace Hardcoded Data

### Before (using hardcoded JSON):
```javascript
import appData from './appData.json';

function App() {
  const [teamMembers, setTeamMembers] = useState(appData.teamMembers);
  const [taskTemplates, setTaskTemplates] = useState(appData.taskTemplates);
  const [promptHistory, setPromptHistory] = useState(appData.promptHistory);
  // ...
}
```

### After (using API):
```javascript
import { useState, useEffect } from 'react';

const API_URL = 'http://localhost:5000/api';

function App() {
  const [teamMembers, setTeamMembers] = useState([]);
  const [taskTemplates, setTaskTemplates] = useState([]);
  const [promptHistory, setPromptHistory] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    try {
      const response = await fetch(`${API_URL}/data/all`);
      const data = await response.json();
      
      setTeamMembers(data.teamMembers);
      setTaskTemplates(data.taskTemplates);
      setPromptHistory(data.promptHistory);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching data:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div>Loading...</div>;
  }

  // Rest of your component...
}
```

## Step 2: Create API Service File

Create a new file `src/services/api.js`:

```javascript
const API_URL = 'http://localhost:5000/api';

// Helper function for API calls
async function apiCall(endpoint, options = {}) {
  const response = await fetch(`${API_URL}${endpoint}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.error || 'API request failed');
  }

  return response.json();
}

// ============= DATA ENDPOINTS =============

export const getAllData = async () => {
  return apiCall('/data/all');
};

export const getStats = async () => {
  return apiCall('/data/stats');
};

// ============= TEAM MEMBER ENDPOINTS =============

export const getTeamMembers = async () => {
  return apiCall('/team/members');
};

export const getTeamMember = async (memberId) => {
  return apiCall(`/team/members/${memberId}`);
};

export const addTeamMember = async (memberData) => {
  return apiCall('/team/members', {
    method: 'POST',
    body: JSON.stringify(memberData),
  });
};

export const updateTeamMember = async (memberId, memberData) => {
  return apiCall(`/team/members/${memberId}`, {
    method: 'PUT',
    body: JSON.stringify(memberData),
  });
};

export const deleteTeamMember = async (memberId) => {
  return apiCall(`/team/members/${memberId}`, {
    method: 'DELETE',
  });
};

export const getMemberWorkload = async (memberId) => {
  return apiCall(`/team/members/${memberId}/workload`);
};

// ============= TASK ENDPOINTS =============

export const getTasks = async () => {
  return apiCall('/tasks/');
};

export const getTask = async (taskId) => {
  return apiCall(`/tasks/${taskId}`);
};

export const createTask = async (taskData) => {
  return apiCall('/tasks/', {
    method: 'POST',
    body: JSON.stringify(taskData),
  });
};

export const updateTask = async (taskId, taskData) => {
  return apiCall(`/tasks/${taskId}`, {
    method: 'PUT',
    body: JSON.stringify(taskData),
  });
};

export const deleteTask = async (taskId) => {
  return apiCall(`/tasks/${taskId}`, {
    method: 'DELETE',
  });
};

export const getTasksByMember = async (memberId) => {
  return apiCall(`/tasks/by-member/${memberId}`);
};

export const getTasksByPrompt = async (promptId) => {
  return apiCall(`/tasks/by-prompt/${promptId}`);
};

// ============= TASK TEMPLATE ENDPOINTS =============

export const getTaskTemplates = async () => {
  return apiCall('/tasks/templates');
};

export const createTaskTemplate = async (templateData) => {
  return apiCall('/tasks/templates', {
    method: 'POST',
    body: JSON.stringify(templateData),
  });
};

// ============= PROMPT ENDPOINTS =============

export const getPrompts = async () => {
  return apiCall('/prompts/');
};

export const getPrompt = async (promptId) => {
  return apiCall(`/prompts/${promptId}`);
};

export const createPrompt = async (promptData) => {
  return apiCall('/prompts/', {
    method: 'POST',
    body: JSON.stringify(promptData),
  });
};

export const updatePrompt = async (promptId, promptData) => {
  return apiCall(`/prompts/${promptId}`, {
    method: 'PUT',
    body: JSON.stringify(promptData),
  });
};

export const deletePrompt = async (promptId) => {
  return apiCall(`/prompts/${promptId}`, {
    method: 'DELETE',
  });
};

export const getActivePrompt = async () => {
  return apiCall('/prompts/active');
};

// ============= AI ENDPOINTS (Future Feature) =============

export const autoAssignTask = async (taskId, apply = false) => {
  return apiCall(`/ai/assign/${taskId}?apply=${apply}`, {
    method: 'POST',
  });
};

export const suggestAssignments = async (taskIds) => {
  return apiCall('/ai/suggest-assignments', {
    method: 'POST',
    body: JSON.stringify({ task_ids: taskIds }),
  });
};

export const calculateWorkload = async (memberId) => {
  return apiCall(`/ai/workload/calculate/${memberId}`);
};

export const calculateAllWorkloads = async () => {
  return apiCall('/ai/workload/calculate-all', {
    method: 'POST',
  });
};
```

## Step 3: Update Your Components

### Example: Add Team Member Component

```javascript
import { useState } from 'react';
import { addTeamMember } from './services/api';

function AddTeamMemberForm({ onMemberAdded }) {
  const [formData, setFormData] = useState({
    name: '',
    role: '',
    status: 'offline',
    skills: [],
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    try {
      const newMember = await addTeamMember(formData);
      console.log('Member added:', newMember);
      
      // Notify parent component
      onMemberAdded(newMember);
      
      // Reset form
      setFormData({ name: '', role: '', status: 'offline', skills: [] });
    } catch (error) {
      console.error('Error adding member:', error);
      alert('Failed to add team member');
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Name"
        value={formData.name}
        onChange={(e) => setFormData({ ...formData, name: e.target.value })}
        required
      />
      <input
        type="text"
        placeholder="Role"
        value={formData.role}
        onChange={(e) => setFormData({ ...formData, role: e.target.value })}
        required
      />
      <select
        value={formData.status}
        onChange={(e) => setFormData({ ...formData, status: e.target.value })}
      >
        <option value="online">Online</option>
        <option value="offline">Offline</option>
        <option value="busy">Busy</option>
      </select>
      <button type="submit">Add Team Member</button>
    </form>
  );
}
```

### Example: Task Management

```javascript
import { createTask, updateTask } from './services/api';

// Create a new task
const handleCreateTask = async () => {
  const taskData = {
    title: 'New Feature Implementation',
    priority: 'high',
    assignedTo: '2', // Team member ID
    requiredSkills: ['React', 'TypeScript'],
  };

  try {
    const newTask = await createTask(taskData);
    console.log('Task created:', newTask);
    // Update your state...
  } catch (error) {
    console.error('Error creating task:', error);
  }
};

// Update task status
const handleCompleteTask = async (taskId) => {
  try {
    const updatedTask = await updateTask(taskId, { completed: true });
    console.log('Task completed:', updatedTask);
    // Update your state...
  } catch (error) {
    console.error('Error updating task:', error);
  }
};
```

## Step 4: AI Auto-Assignment (Future Feature)

When you're ready to implement AI auto-assignment:

```javascript
import { autoAssignTask } from './services/api';

const handleAutoAssign = async (taskId) => {
  try {
    // Get suggestion without applying
    const suggestion = await autoAssignTask(taskId, false);
    console.log('Suggested assignment:', suggestion);
    
    // Show confirmation to user
    const confirmed = window.confirm(
      `Assign to ${suggestion.member_name}? (Confidence: ${suggestion.confidence})`
    );
    
    if (confirmed) {
      // Apply the assignment
      const result = await autoAssignTask(taskId, true);
      console.log('Task assigned:', result);
      // Update your state...
    }
  } catch (error) {
    console.error('Error auto-assigning task:', error);
  }
};
```

## Step 5: Environment Variables

Create a `.env` file in your React project:

```env
REACT_APP_API_URL=http://localhost:5000/api
```

Update your API service:

```javascript
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';
```

## Step 6: Error Handling

Add proper error handling:

```javascript
import { useState, useEffect } from 'react';
import { getAllData } from './services/api';

function App() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const result = await getAllData();
        setData(result);
        setError(null);
      } catch (err) {
        setError(err.message);
        console.error('Failed to fetch data:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;
  if (!data) return <div>No data available</div>;

  // Render your app...
}
```

## Step 7: Real-time Updates (Optional)

For real-time updates, you can:

1. **Polling**: Fetch data periodically
```javascript
useEffect(() => {
  const interval = setInterval(() => {
    fetchAllData();
  }, 5000); // Refresh every 5 seconds

  return () => clearInterval(interval);
}, []);
```

2. **WebSockets**: (Future enhancement - would need to add to backend)

## Testing

1. Start the Flask backend:
```bash
cd backend
python app.py
```

2. Start your React frontend:
```bash
npm start
```

3. Test the integration:
   - Add a team member
   - Create a task
   - Update task status
   - View statistics

## Common Issues

### CORS Errors
If you see CORS errors, make sure:
- Flask-CORS is installed: `pip install Flask-CORS`
- Backend is running on port 5000
- Frontend is making requests to the correct URL

### Data Format Differences
The API returns data in camelCase (e.g., `assignedTo`) to match JavaScript conventions, while the database uses snake_case. The models handle this conversion automatically.

### Database Not Initialized
If you don't see data:
1. Delete `backend/project_management.db`
2. Restart the Flask server
3. It will reinitialize from `appData.json`

## Next Steps

1. ✅ Replace hardcoded `appData.json` with API calls
2. ✅ Implement add team member functionality
3. ✅ Add task creation and updates
4. 🔄 Add loading states and error handling
5. 🔄 Implement optimistic UI updates
6. 🔄 Add toast notifications for actions
7. 🔮 Prepare for AI auto-assignment feature

## API Endpoint Reference

See [README.md](README.md) for complete API documentation.

### Quick Reference:
- `GET /api/data/all` - Get all data (replaces appData.json)
- `POST /api/team/members` - Add team member
- `GET /api/team/members` - Get all team members
- `POST /api/tasks/` - Create task
- `PUT /api/tasks/<id>` - Update task
- `POST /api/ai/assign/<task_id>?apply=true` - Auto-assign task

## Support

If you encounter any issues:
1. Check the Flask server logs
2. Check browser console for errors
3. Verify the API endpoint in the network tab
4. Test the endpoint directly with `test_api.py`

Happy coding! 🚀
