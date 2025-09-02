#!/bin/bash

# Docker build script for LLM Response Evaluator
echo "🐳 Building LLM Response Evaluator Docker image..."

# Build the Docker image
docker build -t llm-response-evaluator:latest .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    echo ""
    echo "To run the container:"
    echo "  ./docker-run.sh YOUR_OPENAI_API_KEY"
    echo ""
    echo "Or use docker-compose:"
    echo "  OPENAI_API_KEY=your_key docker-compose up"
else
    echo "❌ Docker build failed!"
    exit 1
fi
