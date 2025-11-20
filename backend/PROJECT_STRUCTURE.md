# Flask Backend - Project Structure

```
backend/
├── app.py                          # Main Flask application entry point
├── extensions.py                   # Flask extensions (SQLAlchemy)
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
│
├── models/                         # Database models
│   ├── __init__.py
│   ├── team_member.py             # TeamMember model
│   ├── task.py                    # Task model
│   └── prompt.py                  # Prompt & TaskTemplate models
│
├── routes/                         # API route blueprints
│   ├── __init__.py
│   ├── team_routes.py             # Team member CRUD endpoints
│   ├── task_routes.py             # Task CRUD endpoints
│   ├── prompt_routes.py           # Prompt CRUD endpoints
│   ├── data_routes.py             # Unified data endpoint
│   └── ai_routes.py               # AI auto-assignment endpoints
│
├── utils/                          # Utility functions
│   ├── __init__.py
│   ├── init_db.py                 # Database initialization
│   └── ai_assigner.py             # AI assignment logic (placeholder)
│
├── project_management.db           # SQLite database (auto-generated)
├── test_api.py                     # API test suite
│
├── README.md                       # Complete documentation
├── QUICKSTART.md                   # Quick start guide
└── FRONTEND_INTEGRATION.md         # Frontend integration guide
```

## File Descriptions

### Core Files
- **app.py**: Flask application factory, blueprint registration, database initialization
- **extensions.py**: Centralized Flask extensions to avoid circular imports
- **config.py**: Configuration class with database and AI settings

### Models (Database Schema)
- **team_member.py**: Team member model with skills, workload, and performance tracking
- **task.py**: Task model with assignment, priority, and AI fields
- **prompt.py**: Prompt and TaskTemplate models for project management

### Routes (API Endpoints)
- **team_routes.py**: `/api/team/*` - Team member management
- **task_routes.py**: `/api/tasks/*` - Task operations
- **prompt_routes.py**: `/api/prompts/*` - Prompt management
- **data_routes.py**: `/api/data/*` - Unified data and statistics
- **ai_routes.py**: `/api/ai/*` - AI auto-assignment features

### Utilities
- **init_db.py**: Loads initial data from `appData.json`
- **ai_assigner.py**: Placeholder for AI-based task assignment

### Documentation
- **README.md**: Complete API documentation and setup guide
- **QUICKSTART.md**: Quick setup and testing guide
- **FRONTEND_INTEGRATION.md**: React integration guide with examples

## Database Schema

### TeamMember
```
id (String, PK)
name (String)
role (String)
avatar (String)
status (String: online/offline/busy)
skills (JSON)
workload_score (Float)
performance_score (Float)
created_at (DateTime)
updated_at (DateTime)
```

### Task
```
id (String, PK)
title (String)
assigned_to (String, FK -> TeamMember)
priority (String: low/medium/high)
completed (Boolean)
approved (Boolean)
prompt_id (String, FK -> Prompt)
auto_assigned (Boolean)
estimated_hours (Float)
required_skills (JSON)
created_at (DateTime)
updated_at (DateTime)
```

### Prompt
```
id (String, PK)
text (Text)
timestamp (DateTime)
status (String: pending/approved/rejected)
created_at (DateTime)
```

### TaskTemplate
```
id (Integer, PK)
title (String)
assigned_to (String)
priority (String)
created_at (DateTime)
```

## API Endpoints Summary

### Data Endpoints
- `GET /api/data/all` - Get all data (replaces appData.json)
- `GET /api/data/stats` - Get project statistics

### Team Member Endpoints
- `GET /api/team/members` - List all members
- `GET /api/team/members/<id>` - Get specific member
- `POST /api/team/members` - Add new member
- `PUT /api/team/members/<id>` - Update member
- `DELETE /api/team/members/<id>` - Delete member
- `GET /api/team/members/<id>/workload` - Get member workload

### Task Endpoints
- `GET /api/tasks/` - List all tasks
- `GET /api/tasks/<id>` - Get specific task
- `POST /api/tasks/` - Create new task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task
- `GET /api/tasks/by-member/<member_id>` - Get tasks by member
- `GET /api/tasks/by-prompt/<prompt_id>` - Get tasks by prompt

### Task Template Endpoints
- `GET /api/tasks/templates` - List all templates
- `POST /api/tasks/templates` - Create template

### Prompt Endpoints
- `GET /api/prompts/` - List all prompts
- `GET /api/prompts/<id>` - Get specific prompt
- `POST /api/prompts/` - Create new prompt
- `PUT /api/prompts/<id>` - Update prompt
- `DELETE /api/prompts/<id>` - Delete prompt
- `GET /api/prompts/active` - Get active prompt

### AI Endpoints (Future Feature)
- `POST /api/ai/assign/<task_id>` - Auto-assign task
- `POST /api/ai/suggest-assignments` - Suggest assignments for multiple tasks
- `GET /api/ai/workload/calculate/<member_id>` - Calculate member workload
- `POST /api/ai/workload/calculate-all` - Calculate all workloads

## Technology Stack

- **Flask 3.0.0**: Web framework
- **Flask-SQLAlchemy 3.1.1**: ORM for database operations
- **Flask-CORS 4.0.0**: Cross-origin resource sharing
- **SQLite**: Database (can be replaced with PostgreSQL)
- **Python 3.12+**: Programming language

## Future Enhancements

1. **AI Auto-Assignment**: Implement ML model for intelligent task assignment
2. **WebSocket Support**: Real-time updates for collaborative features
3. **Authentication**: User authentication and authorization
4. **File Uploads**: Support for avatars and attachments
5. **Notifications**: Email/push notifications for task updates
6. **Analytics**: Advanced project analytics and reporting
7. **PostgreSQL**: Migration to production database
8. **Docker**: Containerization for easy deployment
