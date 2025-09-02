#!/bin/bash

# Docker startup script for LLM Response Evaluator
set -e

echo "🚀 Starting LLM Response Evaluator in Docker..."

# Check if OpenAI API key is provided
if [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ ERROR: OPENAI_API_KEY environment variable is required"
    echo "   Please set it when running the container:"
    echo "   docker run -e OPENAI_API_KEY='your_api_key' ..."
    exit 1
fi

echo "✅ OpenAI API key is set"

# Function to start backend
start_backend() {
    echo "🔧 Starting FastAPI backend..."
    cd /app/backend
    python main.py &
    BACKEND_PID=$!
    echo "   Backend started with PID: $BACKEND_PID"
    cd /app
}

# Function to start frontend
start_frontend() {
    echo "🎨 Starting Streamlit frontend..."
    cd /app/frontend
    streamlit run app.py --server.headless true --server.port 8501 --server.address 0.0.0.0 &
    FRONTEND_PID=$!
    echo "   Frontend started with PID: $FRONTEND_PID"
    cd /app
}

# Function to handle shutdown
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    if [ ! -z "$BACKEND_PID" ]; then
        echo "   Stopping backend (PID: $BACKEND_PID)"
        kill $BACKEND_PID 2>/dev/null || true
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        echo "   Stopping frontend (PID: $FRONTEND_PID)"
        kill $FRONTEND_PID 2>/dev/null || true
    fi
    echo "✅ Services stopped"
    exit 0
}

# Set up signal handlers
trap cleanup SIGTERM SIGINT

# Start services
start_backend
sleep 5  # Give backend time to start

# Wait for backend to be ready
echo "🧪 Waiting for backend to be ready..."
for i in {1..30}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ Backend is ready"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "❌ Backend failed to start within 30 seconds"
        exit 1
    fi
    sleep 1
done

start_frontend

echo ""
echo "🎉 LLM Response Evaluator is ready!"
echo "=============================================="
echo "🔧 Backend API:      http://localhost:8000"
echo "📖 API Docs:        http://localhost:8000/docs"
echo "🎨 Frontend App:    http://localhost:8501"
echo "=============================================="
echo "💰 Using OpenAI GPT-4 API (costs ~$0.01-0.03 per evaluation)"
echo ""
echo "Press Ctrl+C to stop the services"

# Keep the script running and monitor processes
while true; do
    # Check if backend is still running
    if ! kill -0 $BACKEND_PID 2>/dev/null; then
        echo "❌ Backend process died unexpectedly"
        cleanup
        exit 1
    fi
    
    # Check if frontend is still running
    if ! kill -0 $FRONTEND_PID 2>/dev/null; then
        echo "❌ Frontend process died unexpectedly"
        cleanup
        exit 1
    fi
    
    sleep 5
done
