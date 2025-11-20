# Project Showcase - Integrated CRM with Authentication & AI Agents

A comprehensive CRM system integrating three powerful features:
- **Core CRM**: Team management, task tracking, data visualization
- **JWT Authentication**: Secure user signup, login, and session management
- **AI Agents**: LangChain/LangGraph powered intelligent assistants using OpenAI

## 🎯 Features

### Authentication System
- ✅ User signup with email/password
- ✅ Secure login with JWT tokens
- ✅ SQLite-based user storage with password hashing
- ✅ Token verification for protected routes

### CRM Features
- 📊 Team member management
- 📋 Task tracking and assignment
- 📈 Data visualization with charts
- 📅 Calendar integration
- 🎨 Modern responsive UI with dark mode

### AI Agent System
- 🤖 LangChain integration for intelligent workflows
- 🔄 LangGraph for complex agent orchestration
- 🧠 OpenAI GPT-4 powered responses
- 📝 Prompt engineering utilities
- 🔍 Data analysis capabilities

## 🛠️ Technology Stack

### Backend
- **Framework**: Flask 3.0.0
- **Database**: SQLite with SQLAlchemy 3.1.1
- **Authentication**: JWT (PyJWT 2.10.1) + werkzeug password hashing
- **AI/ML**: 
  - LangChain 0.1.0
  - LangGraph 0.0.20
  - OpenAI 1.6.1
- **Package Manager**: uv

### Frontend
- **Framework**: Next.js 15 (TypeScript)
- **Styling**: Tailwind CSS
- **UI Components**: Custom component library
- **State Management**: React Context API

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js 18+
- uv (Python package manager)
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Activate virtual environment** (already exists in `.venv`)
   ```bash
   # Windows
   .\.venv\Scripts\Activate.ps1
   
   # Linux/Mac
   source .venv/bin/activate
   ```

3. **Install dependencies** (if needed)
   ```bash
   uv pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the backend directory:
   ```env
   FLASK_APP=app.py
   FLASK_ENV=development
   SECRET_KEY=your-secret-key-here
   JWT_SECRET_KEY=your-jwt-secret-here
   OPENAI_API_KEY=your-openai-api-key-here
   DATABASE_URL=sqlite:///instance/crm.db
   ```

5. **Initialize the database**
   ```bash
   python
   >>> from app import app, db
   >>> with app.app_context():
   ...     db.create_all()
   >>> exit()
   ```

6. **Run the backend**
   ```bash
   python app.py
   ```
   Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Set up environment variables**
   Create `.env.local` file:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:5000/api
   ```

4. **Run the development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```
   Frontend will run on `http://localhost:3000`

## 🚀 Quick Start

1. **Start Backend**
   ```bash
   cd backend
   .\.venv\Scripts\Activate.ps1
   python app.py
   ```

2. **Start Frontend** (in new terminal)
   ```bash
   cd frontend
   npm run dev
   ```

3. **Access the application**
   - Open browser to `http://localhost:3000`
   - Sign up for a new account
   - Explore CRM features and AI agents

## 📁 Project Structure

```
Project_Showcase_Final/
├── backend/
│   ├── .venv/                 # Python virtual environment (managed by uv)
│   ├── instance/              # SQLite database files
│   ├── models/                # Database models (Team, Task, User)
│   │   ├── __init__.py
│   │   ├── team.py
│   │   ├── task.py
│   │   └── user.py           # User authentication model
│   ├── routes/                # API route blueprints
│   │   ├── __init__.py
│   │   ├── team_routes.py
│   │   ├── task_routes.py
│   │   ├── prompt_routes.py
│   │   ├── data_routes.py
│   │   ├── ai_routes.py
│   │   ├── debug_routes.py
│   │   └── auth_routes.py    # Authentication endpoints
│   ├── agents/                # LangChain/LangGraph agents
│   ├── utils/                 # Utility functions
│   ├── app.py                 # Main Flask application
│   ├── config.py              # Configuration settings
│   ├── extensions.py          # Flask extensions (db, cors)
│   └── requirements.txt       # Python dependencies
│
└── frontend/
    ├── src/
    │   ├── app/               # Next.js pages
    │   │   ├── (admin)/       # Protected admin pages
    │   │   └── (full-width-pages)/
    │   │       └── (auth)/    # Signin/Signup pages
    │   ├── components/        # React components
    │   │   ├── auth/          # SignInForm, SignUpForm
    │   │   ├── modals/        # Modal components
    │   │   ├── tables/        # Data tables
    │   │   └── ui/            # UI components
    │   ├── context/           # React Context providers
    │   ├── services/          # API service layer
    │   └── hooks/             # Custom React hooks
    ├── public/                # Static assets
    ├── package.json
    └── next.config.ts
```

## 🔐 Authentication API

### Signup
```bash
POST /api/auth/signup
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword123",
  "name": "John Doe"
}

Response: {
  "message": "User created successfully",
  "user": { "id": 1, "email": "user@example.com", "name": "John Doe" },
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Login
```bash
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword123"
}

Response: {
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": { "id": 1, "email": "user@example.com", "name": "John Doe" }
}
```

### Verify Token
```bash
POST /api/auth/verify
Content-Type: application/json
Authorization: Bearer <token>

Response: {
  "valid": true,
  "user": { "id": 1, "email": "user@example.com" }
}
```

## 🤖 AI Agent API

### Prompt Execution
```bash
POST /api/ai/prompt
Content-Type: application/json

{
  "prompt": "Analyze team performance for Q4",
  "context": { "team_id": 1 }
}

Response: {
  "result": "AI-generated analysis...",
  "metadata": { ... }
}
```

## 📝 Environment Variables

### Backend (.env)
| Variable | Description | Required |
|----------|-------------|----------|
| `FLASK_APP` | Entry point for Flask | Yes |
| `FLASK_ENV` | Environment (development/production) | Yes |
| `SECRET_KEY` | Flask secret key | Yes |
| `JWT_SECRET_KEY` | JWT token signing key | Yes |
| `OPENAI_API_KEY` | OpenAI API key for AI features | Yes |
| `DATABASE_URL` | SQLite database path | No (defaults to sqlite:///instance/crm.db) |

### Frontend (.env.local)
| Variable | Description | Required |
|----------|-------------|----------|
| `NEXT_PUBLIC_API_URL` | Backend API base URL | Yes |

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔧 Development Notes

### Database Management
- SQLite database is created in `backend/instance/crm.db`
- User passwords are hashed using werkzeug's `generate_password_hash`
- Migrations: Manually update models and recreate tables (or implement Alembic)

### Adding New Dependencies

**Backend** (using uv):
```bash
cd backend
.\.venv\Scripts\Activate.ps1
uv pip install package-name
uv pip freeze > requirements.txt
```

**Frontend**:
```bash
cd frontend
npm install package-name
```

### AI Agent Configuration
- OpenAI API key required in backend `.env`
- LangChain agents located in `backend/agents/`
- Custom prompts can be added to prompt routes

## 🐛 Troubleshooting

### Backend Issues

**"No module named pip"**
- Solution: Use `uv pip install` instead of `pip install`
- The virtual environment is managed by uv, not standard pip

**Database not found**
- Solution: Run database initialization (see Installation step 5)

**OPENAI_API_KEY not set**
- Solution: Add your OpenAI API key to backend `.env` file

### Frontend Issues

**API connection failed**
- Check backend is running on port 5000
- Verify `NEXT_PUBLIC_API_URL` in `.env.local`

**CORS errors**
- Backend has CORS enabled for `http://localhost:3000`
- Check `config.py` for CORS settings

## 📄 License

This project integrates three separate components:
- Base CRM system
- Authentication system
- AI Agent system

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📧 Support

For issues or questions:
- Check the troubleshooting section
- Review backend logs in console
- Check browser console for frontend errors

## 🎉 Acknowledgments

This integrated project combines:
- **Project_Showcase_base**: Core CRM functionality
- **Project_Showcase_Auth**: JWT authentication system
- **Project_Showcase_AI**: LangChain/LangGraph AI agents

---

**Built with ❤️ using Flask, Next.js, and OpenAI**
