#!/usr/bin/env python3
"""
Setup script for Agentic AI Integration
This script helps you set up the environment and verify everything is working.
"""

import os
import sys
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def check_python_version():
    """Check if Python version is 3.8+"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        return False
    
    print("✅ Python version is compatible")
    return True

def check_env_file():
    """Check if .env file exists and has OpenAI API key"""
    print_header("Checking Environment Configuration")
    
    env_path = Path(__file__).parent / '.env'
    
    if not env_path.exists():
        print("❌ .env file not found!")
        print("\nCreating .env file from template...")
        
        env_content = """# IMPORTANT: Add your OpenAI API key here
# Get it from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your-openai-api-key-here

# Database
DATABASE_URL=sqlite:///project_management.db

# Secret key
SECRET_KEY=dev-secret-key-change-in-production

# Flask settings
FLASK_ENV=development
FLASK_DEBUG=True
"""
        with open(env_path, 'w') as f:
            f.write(env_content)
        
        print("✅ Created .env file")
        print("\n⚠️  IMPORTANT: Edit .env and add your OpenAI API key!")
        print("   Get your key from: https://platform.openai.com/api-keys")
        return False
    
    # Check if API key is set
    with open(env_path, 'r') as f:
        content = f.read()
    
    if 'your-openai-api-key-here' in content:
        print("⚠️  .env file exists but OpenAI API key is not set")
        print("   Please edit .env and add your actual API key")
        return False
    
    if 'OPENAI_API_KEY=' not in content:
        print("⚠️  OPENAI_API_KEY not found in .env file")
        return False
    
    print("✅ .env file configured")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    print_header("Checking Dependencies")
    
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_cors',
        'langchain',
        'langchain_openai',
        'langgraph',
        'openai',
        'pydantic'
    ]
    
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nTo install, run:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies installed")
    return True

def check_database():
    """Check if database can be initialized"""
    print_header("Checking Database")
    
    instance_path = Path(__file__).parent / 'instance'
    db_path = instance_path / 'project_management.db'
    
    if db_path.exists():
        print(f"✅ Database exists at: {db_path}")
        print("   To reset database, delete the 'instance/' folder")
    else:
        print("ℹ️  Database will be created on first run")
    
    return True

def test_import():
    """Test if the main modules can be imported"""
    print_header("Testing Module Imports")
    
    try:
        from extensions import db
        print("✅ extensions.db")
    except Exception as e:
        print(f"❌ extensions.db - {e}")
        return False
    
    try:
        from models.team_member import TeamMember
        print("✅ models.team_member")
    except Exception as e:
        print(f"❌ models.team_member - {e}")
        return False
    
    try:
        from models.task import Task
        print("✅ models.task")
    except Exception as e:
        print(f"❌ models.task - {e}")
        return False
    
    try:
        from models.prompt import Prompt
        print("✅ models.prompt")
    except Exception as e:
        print(f"❌ models.prompt - {e}")
        return False
    
    # Only test agent imports if OpenAI key is set
    env_path = Path(__file__).parent / '.env'
    if env_path.exists():
        with open(env_path, 'r') as f:
            if 'your-openai-api-key-here' not in f.read():
                try:
                    from agents.task_agent import TaskDecompositionAgent
                    print("✅ agents.task_agent")
                except Exception as e:
                    print(f"⚠️  agents.task_agent - {e}")
                    print("   (This is OK if OpenAI key is not set yet)")
    
    print("\n✅ Core modules can be imported")
    return True

def main():
    """Run all checks"""
    print("\n" + "🚀 " * 20)
    print("  AGENTIC AI INTEGRATION - SETUP VERIFICATION")
    print("🚀 " * 20)
    
    checks = [
        ("Python Version", check_python_version),
        ("Environment File", check_env_file),
        ("Dependencies", check_dependencies),
        ("Database", check_database),
        ("Module Imports", test_import),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ Error during {name} check: {e}")
            results.append((name, False))
    
    # Summary
    print_header("Setup Summary")
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("\n" + "="*60)
    
    if all_passed:
        print("\n🎉 Setup is complete! You're ready to run the application.")
        print("\nNext steps:")
        print("  1. Start the backend: python app.py")
        print("  2. Start the frontend: cd ../frontend && npm run dev")
        print("  3. Open http://localhost:3000 in your browser")
    else:
        print("\n⚠️  Setup is incomplete. Please fix the issues above.")
        print("\nFor help, see:")
        print("  - QUICKSTART.md")
        print("  - AGENTIC_AI_INTEGRATION.md")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
