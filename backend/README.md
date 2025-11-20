# Flask Backend for Project Management App

A RESTful API backend built with Flask for a Jira-like project management application.

## Features

- **Team Member Management**: Full CRUD operations for team members
- **Task Management**: Create, update, delete, and assign tasks
- **Prompt System**: Manage project prompts and associated tasks
- **Task Templates**: Reusable task templates
- **AI-Ready**: Prepared for future AI-based auto-assignment features
- **SQLite Database**: Easy setup with SQLAlchemy ORM
- **CORS Enabled**: Ready for React frontend integration

## Project Structure

```
backend/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── models/              # Database models
│   ├── __init__.py
│   ├── team_member.py   # TeamMember model
│   ├── task.py          # Task model
│   └── prompt.py        # Prompt and TaskTemplate models
├── routes/              # API routes
│   ├── __init__.py
│   ├── team_routes.py   # Team member endpoints
│   ├── task_routes.py   # Task endpoints
│   └── prompt_routes.py # Prompt endpoints
└── utils/               # Utility functions
    ├── __init__.py
    ├── init_db.py       # Database initialization
    └── ai_assigner.py   # AI assignment logic (placeholder)
```

## Installation

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

The server will start on `http://localhost:5000`

## API Endpoints

### Team Members

- `GET /api/team/members` - Get all team members
- `GET /api/team/members/<id>` - Get specific team member
- `POST /api/team/members` - Add new team member
- `PUT /api/team/members/<id>` - Update team member
- `DELETE /api/team/members/<id>` - Delete team member
- `GET /api/team/members/<id>/workload` - Get member workload info

### Tasks

- `GET /api/tasks/` - Get all tasks
- `GET /api/tasks/<id>` - Get specific task
- `POST /api/tasks/` - Create new task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task
- `GET /api/tasks/by-member/<member_id>` - Get tasks by member
- `GET /api/tasks/by-prompt/<prompt_id>` - Get tasks by prompt

### Task Templates

- `GET /api/tasks/templates` - Get all task templates
- `POST /api/tasks/templates` - Create task template

### Prompts

- `GET /api/prompts/` - Get all prompts
- `GET /api/prompts/<id>` - Get specific prompt
- `POST /api/prompts/` - Create new prompt
- `PUT /api/prompts/<id>` - Update prompt
- `DELETE /api/prompts/<id>` - Delete prompt
- `GET /api/prompts/active` - Get active prompt

## Database Schema

### TeamMember
- `id` (String, PK)
- `name` (String)
- `role` (String)
- `avatar` (String)
- `status` (String: online/offline/busy)
- `skills` (JSON array)
- `workload_score` (Float)
- `performance_score` (Float)

### Task
- `id` (String, PK)
- `title` (String)
- `assigned_to` (String, FK)
- `priority` (String: low/medium/high)
- `completed` (Boolean)
- `approved` (Boolean)
- `prompt_id` (String, FK)
- `auto_assigned` (Boolean)
- `estimated_hours` (Float)
- `required_skills` (JSON array)

### Prompt
- `id` (String, PK)
- `text` (Text)
- `timestamp` (DateTime)
- `status` (String: pending/approved/rejected)

### TaskTemplate
- `id` (Integer, PK)
- `title` (String)
- `assigned_to` (String)
- `priority` (String)

## Example API Usage

### Add a Team Member

```bash
curl -X POST http://localhost:5000/api/team/members \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "role": "Developer",
    "status": "online",
    "skills": ["Python", "React"]
  }'
```

### Create a Task

```bash
curl -X POST http://localhost:5000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Implement login feature",
    "assignedTo": "1",
    "priority": "high",
    "requiredSkills": ["React", "Authentication"]
  }'
```

## Future AI Features

The backend is prepared for AI-based auto-assignment with:
- Workload tracking per team member
- Skills matching system
- Performance scoring
- Task complexity estimation
- Auto-assignment confidence scoring

The `utils/ai_assigner.py` module contains placeholder logic that can be replaced with ML models.

## Frontend Integration

The backend automatically initializes with data from `appData.json` on first run. Update your React frontend to use these API endpoints instead of the hardcoded JSON file.

Example React fetch:
```javascript
// Get all team members
const response = await fetch('http://localhost:5000/api/team/members');
const members = await response.json();

// Add a team member
const response = await fetch('http://localhost:5000/api/team/members', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    name: 'Jane Smith',
    role: 'Designer',
    status: 'online'
  })
});
```

## Environment Variables

Create a `.env` file for production settings:

```
DATABASE_URL=sqlite:///project_management.db
SECRET_KEY=your-secret-key-here
AI_AUTO_ASSIGN_ENABLED=false
```

## License

MIT
