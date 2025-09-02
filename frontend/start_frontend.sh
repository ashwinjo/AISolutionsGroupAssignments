#!/bin/bash

# Start Frontend Script for LLM Response Evaluator
echo "🎨 Starting LLM Response Evaluator Frontend..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Start the Streamlit app
echo "🌐 Starting Streamlit app..."
echo "🎯 Application will open in your default browser"
echo "📱 Usually available at http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the application"
echo "----------------------------------------"

streamlit run app.py --server.address 0.0.0.0 --server.port 8501
