@echo off
REM LLM Response Evaluator System Startup Script for Windows
echo 🚀 Starting LLM Response Evaluator System...
echo ==============================================

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️ .env file not found
    if exist "env_template.txt" (
        echo Creating .env from template...
        copy env_template.txt .env
        echo Please edit .env file and add your OpenAI API key, then run this script again
        pause
        exit /b 1
    ) else (
        echo ❌ env_template.txt not found. Please create .env with OPENAI_API_KEY
        pause
        exit /b 1
    )
)

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Start backend in background
echo 🔧 Starting backend server...
start "Backend" cmd /c "cd backend && python main.py"

REM Wait for backend to start
timeout /t 5 /nobreak >nul

REM Start frontend
echo 🎨 Starting frontend application...
start "Frontend" cmd /c "cd frontend && streamlit run app.py"

echo.
echo 🎉 System starting up!
echo ==============================================
echo 🔧 Backend API:      http://localhost:8000
echo 📖 API Docs:        http://localhost:8000/docs  
echo 🎨 Frontend App:    http://localhost:8501
echo.
echo 💰 Note: This system uses OpenAI GPT-4 API (costs ~$0.01-0.03 per evaluation)
echo.
echo Two command windows have opened for backend and frontend
echo Close both windows to stop the system
echo ==============================================
pause
