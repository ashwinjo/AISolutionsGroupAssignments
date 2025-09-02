# 🤖 Keysight AI Solutions Group - Homework 1

## Prompt Quality & Response Evaluator System

A comprehensive system for evaluating **prompt quality** and **LLM responses** to help users write better prompts using proven frameworks. Built with FastAPI backend and Streamlit frontend.

## 🎯 Features

- **Prompt Quality Assessment**: Evaluates prompts based on proven frameworks
- **Response Quality Analysis**: Analyzes how well responses fulfill prompt requirements  
- **Real-time Feedback**: Instant evaluation with specific improvement suggestions
- **Beautiful UI**: Modern Streamlit interface with responsive design
- **Export Options**: Download results as JSON or CSV
- **RESTful API**: FastAPI backend with automatic documentation
- **Educational**: Helps users learn and apply good prompting practices

## 📊 Evaluation Categories

The system evaluates both **prompt quality** and **response quality** to help users write better prompts:

### 🎯 **Prompt Quality Evaluation:**
1. **Prompt Clarity & Instructions** (1-5) - How clear and specific are the instructions?
2. **Role & Context Definition** (1-5) - Does the prompt establish clear role/context for the LLM?
3. **Task Specification** (1-5) - How well does the prompt define what needs to be accomplished?
4. **Output Format Guidance** (1-5) - Does the prompt specify desired output format/structure?
5. **Constraint & Boundary Setting** (1-5) - Are limitations and boundaries clearly defined?

### 🤖 **Response Quality Evaluation:**
6. **Response Quality** (1-5) - How well does the LLM response fulfill the prompt requirements?
7. **Response Completeness** (1-5) - Does the response address all aspects of the prompt?
8. **Response Accuracy** (1-5) - Is the information provided accurate and reliable?
9. **Overall Prompt-Response Alignment** (1-5) - How well do the prompt and response work together?

## 💡 Good vs Bad Prompt Examples

### ❌ **Bad Prompt Example:**
```
"Tell me about AI"
```
**Issues:** Vague, no role, no specific output format, no constraints

### ✅ **Good Prompt Example:**
```
"You are an AI expert writing for business executives. 

Please explain artificial intelligence in business contexts, focusing on:
1. 3 key applications currently being used
2. ROI potential for each application  
3. Implementation challenges

Format: Business memo style, 300-400 words, include specific examples.
Constraints: Avoid technical jargon, focus on practical business value."
```
**Strengths:** Clear role, specific instructions, defined output format, constraints, context

## 🏗️ Project Structure

```
AISolutionsGroupAssignments/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Backend dependencies
│   └── start_backend.sh     # Backend startup script
├── frontend/
│   ├── app.py              # Streamlit application
│   ├── requirements.txt    # Frontend dependencies
│   ├── start_frontend.sh   # Frontend startup script
│   └── Keysight-Logo.wine.svg # Local Keysight logo
├── Dockerfile              # Docker container definition
├── docker-compose.yml      # Docker Compose configuration
├── docker-start.sh         # Docker container startup script
├── docker-build.sh         # Docker image build script
├── docker-run.sh           # Docker container run script
├── docker-compose-run.sh   # Docker Compose run script
├── .dockerignore           # Docker build exclusions
├── start_system.sh         # Full system startup (macOS/Linux)
├── start_system.bat        # Full system startup (Windows)
├── test_system.py         # System test script
├── env_template.txt       # Environment variables template
├── requirements.txt       # All dependencies
├── CHANGELOG.md           # Version history
└── README.md             # This file
```

## 🚀 Quick Start

### ⚡ **Super Quick Start with Docker (2 steps)**

1. **Get OpenAI API Key**: Visit https://platform.openai.com/api-keys
2. **Run with Docker**: 
   ```bash
   ./docker-build.sh
   ./docker-run.sh sk-your-openai-api-key-here
   ```

That's it! Access the app at http://localhost:8501

### 🖥️ **Local Development Quick Start (3 steps)**

1. **Get OpenAI API Key**: Visit https://platform.openai.com/api-keys
2. **Set up environment**: `cp env_template.txt .env` and add your API key
3. **Run system**: `./start_system.sh` (macOS/Linux) or `start_system.bat` (Windows)

That's it! The system will handle everything else automatically.

### 🔒 **Security Note**
**⚠️ IMPORTANT**: Never commit your `.env` file or API keys to git! The `.env` file is already in `.gitignore` to prevent accidents. See [SECURITY.md](SECURITY.md) for detailed security guidelines.

### Prerequisites

- Python 3.8 or higher
- pip package manager
- OpenAI API key (get one at https://platform.openai.com/api-keys)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /Users/ashwjosh/AISolutionsGroupAssignments
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up OpenAI API key:**
   
   **Option A: Using environment file (recommended)**
   ```bash
   # Copy the template and edit it
   cp env_template.txt .env
   # Edit .env file and add your OpenAI API key:
   # OPENAI_API_KEY=your_actual_api_key_here
   ```
   
   **Option B: Using environment variable**
   ```bash
   export OPENAI_API_KEY="your_actual_api_key_here"
   ```

### Running the Application

#### Method 1: Docker (Recommended for Production)

**Prerequisites:**
- Docker and Docker Compose installed
- OpenAI API key

**Quick Start with Docker:**
```bash
# Build the Docker image
./docker-build.sh

# Run with your OpenAI API key
./docker-run.sh sk-your-openai-api-key-here
```

**Or use Docker Compose:**
```bash
# Run with docker-compose
./docker-compose-run.sh sk-your-openai-api-key-here

# Or set environment variable and run
export OPENAI_API_KEY="sk-your-openai-api-key-here"
docker-compose up -d
```

**Docker Benefits:**
- ✅ No local Python setup required
- ✅ Consistent environment across systems
- ✅ Easy deployment and scaling
- ✅ Automatic health checks and restarts

**Detailed Docker Instructions:**

**Step 1: Build the Docker Image**
```bash
# Using the build script (recommended)
./docker-build.sh

# Or manually
docker build -t llm-response-evaluator:latest .
```

**Step 2: Run the Container**
```bash
# Using the run script (recommended)
./docker-run.sh sk-your-openai-api-key-here

# Or manually with docker run
docker run -d \
  --name llm-response-evaluator \
  -p 8000:8000 \
  -p 8501:8501 \
  -e OPENAI_API_KEY="sk-your-openai-api-key-here" \
  --restart unless-stopped \
  llm-response-evaluator:latest

# Or using docker-compose (recommended for production)
./docker-compose-run.sh sk-your-openai-api-key-here

# Or manually with docker-compose
export OPENAI_API_KEY="sk-your-openai-api-key-here"
docker-compose up -d
```

**Step 3: Access the Application**
Once the container is running, access:
- **Frontend Application**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

**Docker Management Commands:**
```bash
# View container logs
docker logs -f llm-response-evaluator

# Stop the container
docker stop llm-response-evaluator

# Start the container
docker start llm-response-evaluator

# Restart the container
docker restart llm-response-evaluator

# Remove the container
docker rm llm-response-evaluator

# View running containers
docker ps

# For docker-compose
docker-compose logs -f    # View logs
docker-compose down       # Stop and remove
docker-compose restart    # Restart services
```

#### Method 2: Local Development (One-Click Startup)

**For macOS/Linux:**
```bash
./start_system.sh
```

**For Windows:**
```batch
start_system.bat
```

This will automatically:
- Check prerequisites and dependencies
- Validate OpenAI API key configuration
- Start both backend and frontend
- Open the application in your browser
- Monitor both processes and provide clean shutdown

#### Method 3: Manual startup (separate terminals)

1. **Start the Backend API:**
   ```bash
   cd backend
   python main.py
   ```
   
   The API will be available at: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

2. **Start the Frontend (in a new terminal):**
   ```bash
   cd frontend
   streamlit run app.py
   ```
   
   The web application will open automatically at: http://localhost:8501

#### Method 4: Using individual startup scripts

**Backend only:**
```bash
cd backend
./start_backend.sh
```

**Frontend only:**
```bash
cd frontend
./start_frontend.sh
```

## 🎮 Usage

1. **Open the Streamlit application** in your browser (usually http://localhost:8501)

2. **Enter your data:**
   - **User Question**: Enter the original question or prompt
   - **LLM Response**: Enter the response you want to evaluate

3. **Click "Evaluate Response"** to get comprehensive scoring

4. **Review Results:**
   - Overall score and individual category scores
   - Detailed reasons for each score
   - Specific improvement suggestions
   - Interactive results table

5. **Export Results:**
   - Download as JSON for programmatic use
   - Download as CSV for spreadsheet analysis

## 🔧 API Usage

The backend provides a RESTful API for programmatic access:

### Evaluate Response

**POST** `/evaluate`

```json
{
  "user_question": "What is machine learning?",
  "llm_response": "Machine learning is a subset of artificial intelligence..."
}
```

**Response:**
```json
{
  "Clarity of Response": {
    "score": 4,
    "reason": "Response is generally clear but could benefit from better structure.",
    "improvement": "Add more structural elements like bullet points or numbered lists."
  },
  "Relevance": {
    "score": 5,
    "reason": "Response directly addresses the question with high relevance.",
    "improvement": "Continue maintaining direct relevance to questions."
  },
  // ... other categories
}
```

### Other Endpoints

- **GET** `/` - API information
- **GET** `/health` - Health check
- **GET** `/docs` - Interactive API documentation (Swagger UI)

## 🧠 Evaluation Logic

The system now uses **OpenAI GPT-4** for intelligent evaluation:

- **AI-Powered Analysis**: Leverages GPT-4's understanding for nuanced evaluation
- **Consistent Scoring**: Uses structured prompts for reliable scoring across categories
- **Human-like Assessment**: Provides reasoning similar to human evaluators
- **Contextual Understanding**: Better comprehension of tone, relevance, and quality
- **Detailed Feedback**: Generates specific, actionable improvement suggestions

## 🎨 UI Features

- **Modern Design**: Clean, professional interface with custom CSS
- **Responsive Layout**: Works well on different screen sizes
- **Interactive Elements**: Hover effects and smooth transitions
- **Visual Feedback**: Color-coded scores and progress indicators
- **Export Options**: Multiple download formats

## 🛠️ Development

### Backend Development

The FastAPI backend is located in `backend/main.py` and includes:
- Comprehensive evaluation logic
- Input validation
- Error handling
- CORS support for frontend integration
- Automatic API documentation

### Frontend Development

The Streamlit frontend is in `frontend/app.py` and features:
- Custom CSS styling
- Interactive forms and tables
- Real-time API communication
- Export functionality
- Error handling and user feedback

### Adding New Evaluation Criteria

To add new evaluation dimensions:

1. Add a new evaluation method in the `LLMResponseEvaluator` class
2. Update the `evaluate_response` method to include the new criteria
3. Update the frontend to display the new results

## 🐛 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**:
   - Ensure `OPENAI_API_KEY` is set in your environment or `.env` file
   - Verify your API key is valid and has sufficient credits
   - Check if your API key has access to GPT-4 model

2. **Connection Error**: 
   - Ensure the backend is running on port 8000
   - Check firewall settings

3. **Module Not Found**:
   - Install dependencies: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Port Already in Use**:
   - Kill existing processes or use different ports
   - Update the `BACKEND_URL` in frontend if needed

5. **OpenAI Rate Limits**:
   - Wait a moment and try again if you hit rate limits
   - Consider upgrading your OpenAI plan for higher limits

6. **Docker Issues**:
   - **Docker not running**: `docker --version` to check installation
   - **Container won't start**: Check logs with `docker logs llm-response-evaluator`
   - **Port conflicts**: Use different ports: `docker run -p 8001:8000 -p 8502:8501 ...`
   - **API key not working**: Verify with `docker exec llm-response-evaluator env | grep OPENAI`
   - **Image build fails**: Clean Docker cache: `docker system prune -a`
   - **Container stops unexpectedly**: Check health: `docker inspect llm-response-evaluator`

### Docker-Specific Troubleshooting

**Problem: Container exits immediately**
```bash
# Check what happened
docker logs llm-response-evaluator

# Common cause: Missing API key
docker run -e OPENAI_API_KEY="your-key" llm-response-evaluator:latest
```

**Problem: Cannot connect to application**
```bash
# Check if container is running
docker ps

# Check port mapping
docker port llm-response-evaluator

# Test backend directly
curl http://localhost:8000/health
```

**Problem: Build fails with "no space left on device"**
```bash
# Clean up Docker resources
docker system prune -a
docker volume prune
```

**Problem: Permission denied errors**
```bash
# On Linux, you might need to add user to docker group
sudo usermod -aG docker $USER
# Then logout and login again
```

### Debug Mode

Run the backend in debug mode:
```bash
cd backend
uvicorn main:app --reload --log-level debug
```

## 📝 License

This project is part of Keysight AI Solutions Group Homework Assignment 1.

## 🤝 Contributing

This is an educational project. For improvements or suggestions, please follow standard development practices.

## 📞 Support

For technical issues or questions about this homework assignment, please refer to the course materials or contact the instructor.

---

**Built with ❤️ for Keysight AI Solutions Group**
