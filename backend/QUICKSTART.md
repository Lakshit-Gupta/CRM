# Quick Start Guide

## 1. Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Run the Server

```bash
python app.py
```

Server runs on: http://localhost:5000

## 3. Test the API

### Get all data (replaces appData.json):
```bash
curl http://localhost:5000/api/data/all
```

### Add a team member:
```bash
curl -X POST http://localhost:5000/api/team/members ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"John Doe\",\"role\":\"Developer\",\"status\":\"online\"}"
```

### Get all team members:
```bash
curl http://localhost:5000/api/team/members
```

### Create a task:
```bash
curl -X POST http://localhost:5000/api/tasks/ ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"New Feature\",\"priority\":\"high\"}"
```

### Auto-assign a task (AI):
```bash
curl -X POST "http://localhost:5000/api/ai/assign/task-101-1?apply=true"
```

## 4. Frontend Integration

Replace your hardcoded `appData.json` import with:

```javascript
// In your React app
const API_URL = 'http://localhost:5000/api';

// Get all data
const fetchData = async () => {
  const response = await fetch(`${API_URL}/data/all`);
  const data = await response.json();
  return data;
};

// Add team member
const addTeamMember = async (memberData) => {
  const response = await fetch(`${API_URL}/team/members`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(memberData)
  });
  return await response.json();
};
```

## Key Endpoints

- **GET** `/api/data/all` - Get all data (replaces appData.json)
- **GET** `/api/data/stats` - Get project statistics
- **POST** `/api/team/members` - Add team member
- **GET** `/api/team/members` - Get all team members
- **POST** `/api/tasks/` - Create task
- **POST** `/api/ai/assign/<task_id>?apply=true` - Auto-assign task
- **POST** `/api/ai/workload/calculate-all` - Update all workloads

See README.md for complete API documentation.
