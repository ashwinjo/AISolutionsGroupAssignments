from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="LLM Response Evaluator", description="API for evaluating LLM responses")

# Add CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EvaluationRequest(BaseModel):
    user_question: str
    llm_response: str

class ScoreDetail(BaseModel):
    score: int
    reason: str
    improvement: str

class EvaluationResponse(BaseModel):
    clarity_of_response: ScoreDetail
    relevance: ScoreDetail
    depth_and_detail: ScoreDetail
    tone_fit: ScoreDetail
    accuracy: ScoreDetail
    creativity_variety: ScoreDetail
    conciseness: ScoreDetail
    formatting_structure: ScoreDetail
    consistency_across_runs: ScoreDetail

class LLMResponseEvaluator:
    def __init__(self):
        # Check if OpenAI API key is available
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        # Initialize OpenAI client
        self.client = OpenAI(api_key=api_key)
        
        # Define the evaluation prompt template
        self.evaluation_prompt = """
You are an expert prompt engineering evaluator who helps users write better prompts and evaluates both prompt quality and response quality.

Analyze the USER'S PROMPT and the LLM'S RESPONSE based on good prompting frameworks and response quality.

Good Prompting Framework Elements:
* Role Assignment to LLM
* Explicit Instructions  
* Contextual Information
* Examples
* Expected Output Format
* Clear Constraints
* Specific Instructions

Each category gets:
- A score (1–5)
- A short reason (1–2 sentences)
- What can be improved (1 sentence)

Categories:
1. **Prompt Clarity & Instructions** - How clear and specific are the instructions in the user's prompt?
2. **Role & Context Definition** - Does the prompt establish clear role/context for the LLM?
3. **Task Specification** - How well does the prompt define what needs to be accomplished?
4. **Output Format Guidance** - Does the prompt specify desired output format/structure?
5. **Constraint & Boundary Setting** - Are limitations and boundaries clearly defined?
6. **Response Quality** - How well does the LLM response fulfill the prompt requirements?
7. **Response Completeness** - Does the response address all aspects of the prompt?
8. **Response Accuracy** - Is the information provided accurate and reliable?
9. **Overall Prompt-Response Alignment** - How well do the prompt and response work together?

USER'S PROMPT: {question}

LLM'S RESPONSE: {response}

Return results in valid JSON only, no extra commentary. Use this exact format:
{{
  "Prompt Clarity & Instructions": {{ "score": 4, "reason": "Instructions are mostly clear but could be more specific.", "improvement": "Add more explicit step-by-step instructions." }},
  "Role & Context Definition": {{ "score": 3, "reason": "No specific role assigned to the LLM.", "improvement": "Start with 'You are a [specific role]' to set context." }},
  "Task Specification": {{ "score": 4, "reason": "Task is generally clear but lacks specificity.", "improvement": "Define exactly what type of output is expected." }},
  "Output Format Guidance": {{ "score": 2, "reason": "No specific output format requested.", "improvement": "Specify desired format (list, paragraph, JSON, etc.)." }},
  "Constraint & Boundary Setting": {{ "score": 3, "reason": "Some constraints implied but not explicit.", "improvement": "Add explicit constraints like length, style, or scope limits." }},
  "Response Quality": {{ "score": 4, "reason": "Response addresses the prompt adequately.", "improvement": "Provide more specific examples or details." }},
  "Response Completeness": {{ "score": 4, "reason": "Most aspects of the prompt are addressed.", "improvement": "Ensure all parts of multi-part questions are answered." }},
  "Response Accuracy": {{ "score": 4, "reason": "Information appears accurate and consistent.", "improvement": "Include sources or verification when making factual claims." }},
  "Overall Prompt-Response Alignment": {{ "score": 4, "reason": "Good alignment between prompt intent and response.", "improvement": "Improve prompt specificity for even better response targeting." }}
}}
"""
    
    def evaluate_response(self, question: str, response: str) -> Dict[str, Any]:
        """Main evaluation method using OpenAI"""
        try:
            # Format the prompt with the actual question and response
            formatted_prompt = self.evaluation_prompt.format(
                question=question,
                response=response
            )
            
            # Call OpenAI API
            completion = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert LLM response evaluator. Always return valid JSON in the exact format requested."},
                    {"role": "user", "content": formatted_prompt}
                ],
                temperature=0.3,
                max_tokens=2000
            )
            
            # Parse the JSON response
            evaluation_text = completion.choices[0].message.content
            evaluation = json.loads(evaluation_text)
            
            return evaluation
            
        except json.JSONDecodeError as e:
            raise HTTPException(status_code=500, detail=f"Failed to parse OpenAI response as JSON: {str(e)}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"OpenAI evaluation error: {str(e)}")

# Initialize evaluator
evaluator = LLMResponseEvaluator()

@app.post("/evaluate", response_model=Dict[str, Any])
async def evaluate_response(request: EvaluationRequest):
    """
    Evaluate an LLM response based on the provided question and answer.
    Returns scores and feedback for multiple evaluation criteria.
    """
    try:
        if not request.user_question.strip():
            raise HTTPException(status_code=400, detail="User question cannot be empty")
        
        if not request.llm_response.strip():
            raise HTTPException(status_code=400, detail="LLM response cannot be empty")
        
        evaluation = evaluator.evaluate_response(request.user_question, request.llm_response)
        return evaluation
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/")
async def root():
    return {"message": "LLM Response Evaluator API", "docs": "/docs"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
