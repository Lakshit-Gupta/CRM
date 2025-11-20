# Quick Setup Script for Project Showcase Final

Write-Host "🚀 Project Showcase - Quick Setup" -ForegroundColor Cyan
Write-Host "=================================" -ForegroundColor Cyan
Write-Host ""

# Backend Setup
Write-Host "📦 Setting up Backend..." -ForegroundColor Yellow

cd backend

# Check if .env exists
if (-Not (Test-Path ".env")) {
    Write-Host "Creating .env file..." -ForegroundColor Green
    
    @"
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=$(New-Guid)
JWT_SECRET_KEY=$(New-Guid)
OPENAI_API_KEY=your-openai-api-key-here
DATABASE_URL=sqlite:///instance/crm.db
"@ | Out-File -FilePath ".env" -Encoding UTF8
    
    Write-Host "✅ .env file created! Please update OPENAI_API_KEY" -ForegroundColor Green
} else {
    Write-Host "⚠️  .env file already exists, skipping..." -ForegroundColor Yellow
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Green
& .\.venv\Scripts\Activate.ps1

# Initialize database
Write-Host "Initializing database..." -ForegroundColor Green
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('✅ Database initialized!')"

cd ..

# Frontend Setup
Write-Host ""
Write-Host "📦 Setting up Frontend..." -ForegroundColor Yellow

cd frontend

# Check if .env.local exists
if (-Not (Test-Path ".env.local")) {
    Write-Host "Creating .env.local file..." -ForegroundColor Green
    
    @"
NEXT_PUBLIC_API_URL=http://localhost:5000/api
"@ | Out-File -FilePath ".env.local" -Encoding UTF8
    
    Write-Host "✅ .env.local file created!" -ForegroundColor Green
} else {
    Write-Host "⚠️  .env.local file already exists, skipping..." -ForegroundColor Yellow
}

# Check if node_modules exists
if (-Not (Test-Path "node_modules")) {
    Write-Host "Installing npm dependencies..." -ForegroundColor Green
    npm install
    Write-Host "✅ npm dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "⚠️  node_modules already exists, skipping npm install..." -ForegroundColor Yellow
}

cd ..

Write-Host ""
Write-Host "🎉 Setup Complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Update backend/.env with your OPENAI_API_KEY" -ForegroundColor White
Write-Host "2. Start backend: cd backend && python app.py" -ForegroundColor White
Write-Host "3. Start frontend (new terminal): cd frontend && npm run dev" -ForegroundColor White
Write-Host "4. Visit http://localhost:3000" -ForegroundColor White
Write-Host ""
