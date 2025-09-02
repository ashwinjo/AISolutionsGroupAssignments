#!/bin/bash

# Docker Compose run script for LLM Response Evaluator
if [ -z "$1" ]; then
    echo "❌ Usage: $0 <OPENAI_API_KEY>"
    echo ""
    echo "Example:"
    echo "  $0 sk-your-openai-api-key-here"
    echo ""
    echo "Or use environment variable:"
    echo "  OPENAI_API_KEY=your_key $0"
    exit 1
fi

OPENAI_API_KEY=${1:-$OPENAI_API_KEY}

if [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ OpenAI API key is required"
    exit 1
fi

echo "🐳 Starting LLM Response Evaluator with Docker Compose..."
echo "🔑 Using OpenAI API key: ${OPENAI_API_KEY:0:7}..."

# Export the API key for docker-compose
export OPENAI_API_KEY="$OPENAI_API_KEY"

# Create logs directory if it doesn't exist
mkdir -p logs

# Start with docker-compose
docker-compose up -d

if [ $? -eq 0 ]; then
    echo "✅ Services started successfully!"
    echo ""
    echo "🎉 LLM Response Evaluator is starting up..."
    echo "=============================================="
    echo "🔧 Backend API:      http://localhost:8000"
    echo "📖 API Docs:        http://localhost:8000/docs"
    echo "🎨 Frontend App:    http://localhost:8501"
    echo "=============================================="
    echo ""
    echo "📝 To view logs:"
    echo "  docker-compose logs -f"
    echo ""
    echo "🛑 To stop the services:"
    echo "  docker-compose down"
    echo ""
    echo "💰 Note: This uses OpenAI GPT-4 API (costs ~$0.01-0.03 per evaluation)"
else
    echo "❌ Failed to start services!"
    exit 1
fi
