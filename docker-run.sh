#!/bin/bash

# Docker run script for LLM Response Evaluator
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

echo "🐳 Starting LLM Response Evaluator Docker container..."
echo "🔑 Using OpenAI API key: ${OPENAI_API_KEY:0:7}..."

# Stop any existing container
docker stop llm-response-evaluator 2>/dev/null || true
docker rm llm-response-evaluator 2>/dev/null || true

# Run the container
docker run -d \
    --name llm-response-evaluator \
    -p 8000:8000 \
    -p 8501:8501 \
    -e OPENAI_API_KEY="$OPENAI_API_KEY" \
    --restart unless-stopped \
    llm-response-evaluator:latest

if [ $? -eq 0 ]; then
    echo "✅ Container started successfully!"
    echo ""
    echo "🎉 LLM Response Evaluator is starting up..."
    echo "=============================================="
    echo "🔧 Backend API:      http://localhost:8000"
    echo "📖 API Docs:        http://localhost:8000/docs"
    echo "🎨 Frontend App:    http://localhost:8501"
    echo "=============================================="
    echo ""
    echo "📝 To view logs:"
    echo "  docker logs -f llm-response-evaluator"
    echo ""
    echo "🛑 To stop the container:"
    echo "  docker stop llm-response-evaluator"
    echo ""
    echo "💰 Note: This uses OpenAI GPT-4 API (costs ~$0.01-0.03 per evaluation)"
else
    echo "❌ Failed to start container!"
    exit 1
fi
