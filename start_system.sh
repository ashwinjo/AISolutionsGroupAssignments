#!/bin/bash

# LLM Response Evaluator System Startup Script
echo "🚀 Starting LLM Response Evaluator System..."
echo "=============================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to check if port is available
is_port_available() {
    ! lsof -i:$1 >/dev/null 2>&1
}

# Function to cleanup background processes
cleanup() {
    echo -e "\n${YELLOW}🛑 Shutting down system...${NC}"
    if [ ! -z "$BACKEND_PID" ]; then
        echo "   Stopping backend (PID: $BACKEND_PID)"
        kill $BACKEND_PID 2>/dev/null
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        echo "   Stopping frontend (PID: $FRONTEND_PID)"
        kill $FRONTEND_PID 2>/dev/null
    fi
    echo -e "${GREEN}✅ System stopped cleanly${NC}"
    exit 0
}

# Set up signal handlers for clean shutdown
trap cleanup SIGINT SIGTERM

# Check prerequisites
echo -e "${BLUE}📋 Checking prerequisites...${NC}"

if ! command_exists python3; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi

if ! command_exists pip; then
    echo -e "${RED}❌ pip is not installed${NC}"
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env file not found${NC}"
    echo "   Creating .env from template..."
    if [ -f "env_template.txt" ]; then
        cp env_template.txt .env
        echo -e "${YELLOW}   Please edit .env file and add your OpenAI API key before continuing${NC}"
        echo -e "${YELLOW}   Press Enter when ready...${NC}"
        read -r
    else
        echo -e "${RED}❌ env_template.txt not found. Please create .env with OPENAI_API_KEY${NC}"
        exit 1
    fi
fi

# Check if OpenAI API key is set
source .env
if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "your_openai_api_key_here" ]; then
    echo -e "${RED}❌ OPENAI_API_KEY is not set in .env file${NC}"
    echo -e "${YELLOW}   Please edit .env and add your actual OpenAI API key${NC}"
    exit 1
fi

# Check if ports are available
echo -e "${BLUE}🔍 Checking port availability...${NC}"
if ! is_port_available 8000; then
    echo -e "${RED}❌ Port 8000 is already in use (backend)${NC}"
    echo "   Please stop the process using port 8000 or change the backend port"
    exit 1
fi

if ! is_port_available 8501; then
    echo -e "${RED}❌ Port 8501 is already in use (frontend)${NC}"
    echo "   Please stop the process using port 8501 or change the frontend port"
    exit 1
fi

# Install dependencies
echo -e "${BLUE}📦 Installing dependencies...${NC}"
pip install -r requirements.txt > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to install dependencies${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Prerequisites check passed${NC}"
echo ""

# Start backend
echo -e "${BLUE}🔧 Starting backend server...${NC}"
cd backend
python main.py > ../backend.log 2>&1 &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 3

# Check if backend started successfully
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Backend failed to start${NC}"
    echo "   Check backend.log for details"
    exit 1
fi

# Test backend connection
echo -e "${BLUE}🧪 Testing backend connection...${NC}"
for i in {1..10}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend is running on http://localhost:8000${NC}"
        break
    fi
    if [ $i -eq 10 ]; then
        echo -e "${RED}❌ Backend failed to respond after 10 attempts${NC}"
        cleanup
        exit 1
    fi
    sleep 1
done

# Start frontend
echo -e "${BLUE}🎨 Starting frontend application...${NC}"
cd frontend
    streamlit run app.py --server.headless true --server.port 8501 --server.address 0.0.0.0 > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..

# Wait for frontend to start
sleep 5

# Check if frontend started successfully
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo -e "${RED}❌ Frontend failed to start${NC}"
    echo "   Check frontend.log for details"
    cleanup
    exit 1
fi

# Final status
echo ""
echo -e "${GREEN}🎉 System started successfully!${NC}"
echo "=============================================="
echo -e "${GREEN}🔧 Backend API:${NC}      http://localhost:8000"
echo -e "${GREEN}📖 API Docs:${NC}        http://localhost:8000/docs"
echo -e "${GREEN}🎨 Frontend App:${NC}    http://localhost:8501"
echo ""
echo -e "${YELLOW}📝 Logs:${NC}"
echo "   Backend: backend.log"
echo "   Frontend: frontend.log"
echo ""
echo -e "${YELLOW}💰 Note:${NC} This system uses OpenAI GPT-4 API (costs ~$0.01-0.03 per evaluation)"
echo ""
echo -e "${BLUE}Press Ctrl+C to stop the system${NC}"
echo "=============================================="

# Keep the script running and monitor processes
while true; do
    # Check if backend is still running
    if ! kill -0 $BACKEND_PID 2>/dev/null; then
        echo -e "${RED}❌ Backend process died unexpectedly${NC}"
        cleanup
        exit 1
    fi
    
    # Check if frontend is still running
    if ! kill -0 $FRONTEND_PID 2>/dev/null; then
        echo -e "${RED}❌ Frontend process died unexpectedly${NC}"
        cleanup
        exit 1
    fi
    
    sleep 5
done
