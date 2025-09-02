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
You are a STRICT prompt engineering evaluator. Your job is to identify poor prompting practices and give LOW scores to prompts that don't follow established best practices.

CORE METRICS FOR HIGH-QUALITY PROMPTS:

1. **Role Assignment / Persona**: Clearly define who the LLM should "be" (e.g. "act as a professional editor" or "pretend you're a math tutor"). This sets tone, style, and expertise from the outset.

2. **Instruction Clarity & Positioning**: Start with explicit instructions, ideally placed at the beginning. Separators like ### or triple quotes help distinguish instructions from context.

3. **Specificity & Detail**: Specify desired format, length, tone, style, and key aspects. Provide all relevant context but avoid unnecessary fluff.

4. **Examples / Formatting Templates**: Show models exactly what output you expect through examples, bullet lists, or explicit output schema.

5. **Contextual Relevance**: Include relevant background/context so the model better understands the purpose. Context that's directly tied to the task improves outcomes.

6. **Constraints**: Enforce limitations on length, style, or content - e.g., "use under 150 words," "write as bullet points," or "don't exceed 3 examples."

7. **Prompt Length & Conciseness**: Balance being informative with keeping the prompt concise. Overly verbose prompts can confuse; clarity and brevity often outperform complexity.

8. **Iterative Refinement / Layering**: Start simple; add constraints or refinements. Avoid cramming everything into one long prompt on the first try.

9. **Reasoning Encouragement**: Use techniques like chain-of-thought (CoT) to elicit step-by-step reasoning or improve reliability.

10. **Encouragement & Tone Setting**: Adding motivational or polite language - even stating the importance of accuracy - can enhance LLM performance.

11. **Option to Refuse or Cite**: Instruct the LLM to say "I don't know" or cite sources when unsure, reducing hallucination.

SCORING CRITERIA (Be VERY strict):
- Score 1: Completely missing this element (most basic prompts should get 1s)
- Score 2: Barely present or very weak implementation  
- Score 3: Adequate but basic implementation
- Score 4: Good implementation with most elements present
- Score 5: Excellent, exemplary implementation of best practices

EVALUATE HARSHLY - A simple question like "What is AI?" should score 1-2 in most categories.

USER'S PROMPT TO EVALUATE: {question}

Analyze ONLY the prompt quality based on the 11 core metrics above. Score each category:

1. **Role Assignment / Persona** - Does it clearly define who the LLM should be?
2. **Instruction Clarity & Positioning** - Are instructions explicit and well-positioned?
3. **Specificity & Detail** - Is the prompt specific about format, length, tone, style?
4. **Examples / Formatting Templates** - Does it provide examples or templates?
5. **Contextual Relevance** - Is relevant background context provided?
6. **Constraints & Boundaries** - Are clear limitations set (length, style, content)?
7. **Prompt Conciseness** - Is it concise yet informative, avoiding unnecessary complexity?
8. **Task Clarity** - Is the specific task and expected outcome crystal clear?
9. **Reasoning Encouragement** - Does it encourage step-by-step thinking or reasoning?
10. **Professional Tone** - Does it use appropriate motivational or polite language?
11. **Accuracy Instructions** - Does it instruct to cite sources or admit uncertainty?

EXAMPLES:
- "What is AI?" -> Most categories score 1 (no role, no format, no constraints, etc.)
- "You are an AI expert writing for CEOs. Explain AI in exactly 200 words using 3 bullet points. Include business applications and cite sources." -> Much higher scores

Return results in valid JSON only:
{{
  "Role Assignment / Persona": {{ "score": 1, "reason": "No role or persona assigned to the LLM.", "improvement": "Start with 'You are a [specific expert role]' to establish context and expertise." }},
  "Instruction Clarity & Positioning": {{ "score": 1, "reason": "Vague question with no explicit instructions.", "improvement": "Provide clear, step-by-step instructions about what to include." }},
  "Specificity & Detail": {{ "score": 1, "reason": "No specification of format, length, tone, or style.", "improvement": "Specify desired format, word count, and style requirements." }},
  "Examples / Formatting Templates": {{ "score": 1, "reason": "No examples or formatting guidance provided.", "improvement": "Include examples of desired output or specific formatting templates." }},
  "Contextual Relevance": {{ "score": 1, "reason": "No background context provided for the request.", "improvement": "Explain the purpose and audience for this information." }},
  "Constraints & Boundaries": {{ "score": 1, "reason": "No constraints on length, style, or content scope.", "improvement": "Set clear boundaries like word limits and content scope." }},
  "Prompt Conciseness": {{ "score": 2, "reason": "Very brief but lacks necessary detail for quality output.", "improvement": "Balance brevity with sufficient detail for clear guidance." }},
  "Task Clarity": {{ "score": 1, "reason": "Task is too vague and unspecific.", "improvement": "Define exactly what aspects to cover and in what detail." }},
  "Reasoning Encouragement": {{ "score": 1, "reason": "No encouragement for step-by-step reasoning or explanation.", "improvement": "Ask for reasoning or explanation of key points." }},
  "Professional Tone": {{ "score": 1, "reason": "No motivational language or tone setting.", "improvement": "Add polite, professional language that encourages quality response." }},
  "Accuracy Instructions": {{ "score": 1, "reason": "No instructions about citing sources or admitting uncertainty.", "improvement": "Request citations and allow for 'I don't know' responses when appropriate." }}
}}
"""
    
    def evaluate_response(self, question: str, response: str) -> Dict[str, Any]:
        """Main evaluation method using OpenAI"""
        try:
            # Format the prompt with the actual question
            formatted_prompt = self.evaluation_prompt.format(
                question=question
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
