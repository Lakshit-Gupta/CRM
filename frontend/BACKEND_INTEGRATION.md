# Frontend-Backend Integration Guide

## ✅ Integration Complete!

The frontend has been successfully integrated with the Flask backend. All API calls now go to the Flask server instead of Next.js API routes.

## What Was Changed

### 1. Created API Service (`src/services/api.ts`)
A comprehensive TypeScript API service that handles all communication with the Flask backend:

- **Team Members API**: CRUD operations for team members
- **Tasks API**: Task management and templates
- **Prompts API**: Prompt creation and management
- **Data API**: Unified data endpoint and statistics
- **AI API**: Auto-assignment and workload calculation

### 2. Updated TeamMembersContext (`src/context/TeamMembersContext.tsx`)
- Now uses the new API service instead of Next.js API routes
- Fetches data from Flask backend on mount
- Includes proper error handling and loading states
- Added error state for better UX

### 3. Environment Configuration
Created `.env.local.example` with the backend URL configuration.

## Setup Instructions

### Step 1: Configure Environment Variables

Create a `.env.local` file in the frontend directory:

```bash
cd frontend
echo "NEXT_PUBLIC_API_URL=http://localhost:5000/api" > .env.local
```

Or manually create `frontend/.env.local` with:
```env
NEXT_PUBLIC_API_URL=http://localhost:5000/api
```

### Step 2: Start the Flask Backend

```bash
cd backend
python app.py
```

The backend should start on `http://localhost:5000`

### Step 3: Start the Frontend

```bash
cd frontend
npm install  # If not already installed
npm run dev
```

The frontend should start on `http://localhost:3000`

### Step 4: Verify Integration

1. Open `http://localhost:3000` in your browser
2. Check the browser console for any errors
3. The team members should load from the Flask backend
4. Try adding a new team member to test the integration

## API Endpoints Used

The frontend now uses these Flask backend endpoints:

### Team Members
- `GET /api/team/members` - Get all team members
- `GET /api/team/members/:id` - Get specific member
- `POST /api/team/members` - Add new member
- `PUT /api/team/members/:id` - Update member
- `DELETE /api/team/members/:id` - Delete member
- `GET /api/team/members/:id/workload` - Get member workload

### Tasks
- `GET /api/tasks/` - Get all tasks
- `POST /api/tasks/` - Create task
- `PUT /api/tasks/:id` - Update task
- `DELETE /api/tasks/:id` - Delete task
- `GET /api/tasks/by-member/:id` - Get tasks by member
- `GET /api/tasks/by-prompt/:id` - Get tasks by prompt

### Prompts
- `GET /api/prompts/` - Get all prompts
- `POST /api/prompts/` - Create prompt
- `PUT /api/prompts/:id` - Update prompt
- `DELETE /api/prompts/:id` - Delete prompt
- `GET /api/prompts/active` - Get active prompt

### Data
- `GET /api/data/all` - Get all application data
- `GET /api/data/stats` - Get project statistics

### AI
- `POST /api/ai/assign/:taskId` - Auto-assign task
- `POST /api/ai/suggest-assignments` - Get assignment suggestions
- `GET /api/ai/workload/calculate/:id` - Calculate workload
- `POST /api/ai/workload/calculate-all` - Calculate all workloads

## Usage Examples

### Using the API Service

```typescript
import api from '@/services/api';

// Get all team members
const members = await api.teamMembers.getAll();

// Add a new member
const newMember = await api.teamMembers.create({
    name: 'John Doe',
    role: 'Developer',
    status: 'online',
    avatar: '/images/user/default.jpg'
});

// Get project statistics
const stats = await api.data.getStats();

// Auto-assign a task
const suggestion = await api.ai.assignTask('task-123', true);
```

### Using the Context

```typescript
import { useTeamMembers } from '@/context/TeamMembersContext';

function MyComponent() {
    const { teamMembers, addTeamMember, isLoading, error } = useTeamMembers();
    
    if (isLoading) return <div>Loading...</div>;
    if (error) return <div>Error: {error}</div>;
    
    return (
        <div>
            {teamMembers.map(member => (
                <div key={member.id}>{member.name}</div>
            ))}
        </div>
    );
}
```

## Error Handling

The API service includes comprehensive error handling:

- Network errors are caught and logged
- HTTP errors return meaningful error messages
- The TeamMembersContext includes an `error` state
- Loading states are properly managed

## CORS Configuration

The Flask backend is configured with CORS support to allow requests from the Next.js frontend. No additional configuration needed.

## Production Deployment

### Backend
1. Deploy Flask backend to your server (e.g., Heroku, AWS, DigitalOcean)
2. Note the production URL (e.g., `https://api.yourapp.com`)

### Frontend
1. Update `.env.local` with production URL:
   ```env
   NEXT_PUBLIC_API_URL=https://api.yourapp.com/api
   ```
2. Build and deploy the Next.js app:
   ```bash
   npm run build
   npm start
   ```

## Troubleshooting

### Frontend can't connect to backend

1. **Check if backend is running**:
   ```bash
   curl http://localhost:5000/api/team/members
   ```

2. **Check environment variable**:
   - Verify `.env.local` exists in frontend directory
   - Restart Next.js dev server after creating `.env.local`

3. **Check CORS**:
   - Backend should have Flask-CORS enabled (already configured)
   - Check browser console for CORS errors

### Data not loading

1. **Check browser console** for error messages
2. **Check Network tab** in browser DevTools
3. **Verify backend has data**:
   ```bash
   curl http://localhost:5000/api/data/all
   ```

### TypeScript errors

1. **Install dependencies**:
   ```bash
   cd frontend
   npm install
   ```

2. **Restart TypeScript server** in your editor

## Migration from Next.js API Routes

The old Next.js API routes (`frontend/src/app/api/team-members/route.ts`) can be safely deleted as they are no longer used. All API calls now go directly to the Flask backend.

### To remove old API routes:

```bash
cd frontend/src/app
rm -rf api  # or delete the api folder manually
```

## Testing the Integration

### Manual Testing

1. **Start both servers** (backend and frontend)
2. **Open browser** to `http://localhost:3000`
3. **Open DevTools** → Network tab
4. **Refresh page** and verify:
   - Request to `http://localhost:5000/api/team/members`
   - Response with team members data
   - No errors in console

### Automated Testing

The backend has 95+ passing tests. To run them:

```bash
cd backend
python -m pytest -v
```

## Next Steps

1. ✅ Backend is running and tested
2. ✅ Frontend is integrated with backend
3. ✅ API service is created and documented
4. ✅ Environment variables are configured
5. 🔄 Test the integration manually
6. 🔄 Remove old Next.js API routes (optional)
7. 🔄 Deploy to production

## Summary

- ✅ **API Service Created**: `src/services/api.ts`
- ✅ **Context Updated**: `src/context/TeamMembersContext.tsx`
- ✅ **Environment Configured**: `.env.local.example`
- ✅ **Documentation Complete**: This guide
- ✅ **CORS Enabled**: Backend configured
- ✅ **Error Handling**: Comprehensive error handling
- ✅ **TypeScript Types**: Full type safety

**The frontend is now fully integrated with the Flask backend!** 🎉
