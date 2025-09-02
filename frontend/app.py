import streamlit as st
import requests
import pandas as pd
import json
from typing import Dict, Any

# Configure page
st.set_page_config(
    page_title="Keysight AI Solutions Group - Homework 1",
    page_icon="https://www.logo.wine/a/logo/Keysight_Technologies/Keysight_Technologies-Icon.wine.svg",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 2rem;
        padding: 1rem;
        background: linear-gradient(90deg, #f0f2f6, #ffffff);
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .main-header img {
        height: 60px;
        margin-right: 15px;
        filter: drop-shadow(2px 2px 4px rgba(0,0,0,0.1));
    }
    
    @media (max-width: 768px) {
        .main-header {
            font-size: 1.8rem;
            flex-direction: column;
            gap: 10px;
        }
        .main-header img {
            margin-right: 0;
            height: 50px;
        }
    }
    
    .input-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        border-left: 5px solid #1f77b4;
    }
    
    .results-section {
        background: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .metric-card {
        background: #ffffff;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 6px solid #28a745;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        border: 1px solid #e0e0e0;
    }
    
    .metric-card h4 {
        color: #2c3e50 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        margin-bottom: 0.5rem !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .metric-card h2 {
        color: #1a1a1a !important;
        font-weight: 800 !important;
        font-size: 2.2rem !important;
        margin: 0.5rem 0 !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    
    .metric-card p {
        color: #333333 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        line-height: 1.4 !important;
        margin: 0.5rem 0 !important;
    }
    
    .metric-card strong {
        color: #2c3e50 !important;
        font-weight: 700 !important;
    }
    
    .score-excellent { 
        border-left-color: #28a745 !important;
        background: linear-gradient(135deg, #f8fff9, #ffffff) !important;
    }
    .score-good { 
        border-left-color: #17a2b8 !important;
        background: linear-gradient(135deg, #f0fdff, #ffffff) !important;
    }
    .score-average { 
        border-left-color: #ffc107 !important;
        background: linear-gradient(135deg, #fffdf0, #ffffff) !important;
    }
    .score-poor { 
        border-left-color: #dc3545 !important;
        background: linear-gradient(135deg, #fff5f5, #ffffff) !important;
    }
    
    .stTextArea > div > div > textarea {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .evaluation-button {
        background: linear-gradient(45deg, #1f77b4, #17a2b8);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        font-size: 1.1rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .evaluation-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    /* Global font improvements */
    .stApp {
        font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif !important;
    }
    
    /* Make all text more readable */
    .stMarkdown, .stText {
        color: #1a1a1a !important;
        font-weight: 500 !important;
    }
    
    /* Improve metric display */
    .stMetric {
        background: #ffffff;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .stMetric > div {
        color: #1a1a1a !important;
        font-weight: 600 !important;
    }
    
    /* Improve dataframe styling */
    .stDataFrame {
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Button styling improvements */
    .stButton > button {
        font-weight: 600 !important;
        border-radius: 8px !important;
        border: none !important;
        background: linear-gradient(135deg, #1f77b4, #17a2b8) !important;
        color: white !important;
        font-size: 1rem !important;
        padding: 0.5rem 1rem !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(31, 119, 180, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# Backend API configuration
BACKEND_URL = "http://localhost:8000"

def call_evaluation_api(user_question: str, llm_response: str) -> Dict[str, Any]:
    """Call the FastAPI backend to evaluate the response"""
    try:
        response = requests.post(
            f"{BACKEND_URL}/evaluate",
            json={
                "user_question": user_question,
                "llm_response": llm_response
            },
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        st.error("❌ **Connection Error**: Cannot connect to the backend API. Please ensure the FastAPI server is running on http://localhost:8000")
        st.info("💡 **Tip**: Run `cd backend && python main.py` to start the server")
        return None
    except requests.exceptions.Timeout:
        st.error("⏰ **Timeout Error**: The API request timed out. Please try again.")
        return None
    except Exception as e:
        st.error(f"🔥 **Unexpected Error**: {str(e)}")
        return None

def get_score_color_class(score: int) -> str:
    """Return CSS class based on score"""
    if score >= 5:
        return "score-excellent"
    elif score >= 4:
        return "score-good"
    elif score >= 3:
        return "score-average"
    else:
        return "score-poor"

def format_evaluation_results(evaluation_data: Dict[str, Any]) -> pd.DataFrame:
    """Format evaluation results into a pandas DataFrame for display"""
    results = []
    
    for category, details in evaluation_data.items():
        results.append({
            "Category": category,
            "Score": f"{details['score']}/5",
            "Reason": details['reason'],
            "Improvement": details['improvement']
        })
    
    return pd.DataFrame(results)

def display_score_metrics(evaluation_data: Dict[str, Any]):
    """Display score metrics in a visually appealing way"""
    st.markdown("### 📊 **Evaluation Scores**")
    
    # Calculate average score
    scores = [details['score'] for details in evaluation_data.values()]
    avg_score = sum(scores) / len(scores)
    
    # Display overall score
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.metric(
            label="🎯 Overall Score",
            value=f"{avg_score:.1f}/5.0",
            delta=f"{'Excellent' if avg_score >= 4.5 else 'Good' if avg_score >= 4 else 'Average' if avg_score >= 3 else 'Needs Improvement'}"
        )
    
    # Display individual scores
    cols = st.columns(3)
    for i, (category, details) in enumerate(evaluation_data.items()):
        with cols[i % 3]:
            score_class = get_score_color_class(details['score'])
            st.markdown(f"""
            <div class="metric-card {score_class}">
                <h4>{category}</h4>
                <h2>{details['score']}/5</h2>
                <p><strong>Reason:</strong> {details['reason']}</p>
                <p><strong>Improvement:</strong> {details['improvement']}</p>
            </div>
            """, unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        🤖 Keysight AI Solutions Group - Homework 1
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🎯 **Prompt Quality & Response Evaluator**")
    st.markdown("*Evaluate prompt quality and LLM responses to help you write better prompts using proven frameworks*")
    
    # Assignment Goals Section
    st.markdown("""
    <div style="background-color: #f0fff0; padding: 1.5rem; border-radius: 10px; border-left: 5px solid #28a745; margin: 2rem 0;">
        <h4 style="color: #2d5016; margin-top: 0; font-weight: 700;">📋 Assignment Goals</h4>
        <p style="color: #2d5016; margin-bottom: 0.5rem; font-weight: 500;">
            <strong>Primary Objective:</strong> Help users write better prompts by evaluating prompt quality and response effectiveness.
        </p>
        <p style="color: #2d5016; margin-bottom: 0.5rem; font-weight: 500;">
            <strong>Key Learning Outcomes:</strong>
        </p>
        <ul style="color: #2d5016; margin-left: 1rem; font-weight: 500;">
            <li>Understand proven prompting frameworks and best practices</li>
            <li>Learn to structure prompts with clear roles, instructions, and constraints</li>
            <li>Evaluate prompt-response alignment for optimal AI interactions</li>
            <li>Apply systematic evaluation criteria to improve prompt engineering skills</li>
        </ul>
        <p style="color: #2d5016; margin-bottom: 0; font-weight: 500;">
            <strong>Educational Focus:</strong> This tool teaches good prompting practices through real-time evaluation and specific improvement suggestions.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input Section
    st.markdown("""
    <div style="background-color: #f8f9fa; padding: 1.5rem; border-radius: 10px; border-left: 5px solid #1f77b4; margin: 1rem 0;">
        <h4 style="color: #1f77b4; margin-top: 0; font-weight: 700;">📝 Input Your Data</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**User Questions:**")
        user_question = st.text_area(
            label="User Questions",
            placeholder="Enter your prompt/question here (this will be evaluated for good prompting practices)...\n\nExample of a good prompt:\n'You are an expert data analyst. Please analyze the sales data below and provide:\n1. Key trends (3-5 bullet points)\n2. Recommendations (specific actions)\n3. Format as a business memo'",
            height=150,
            label_visibility="collapsed",
            help="Enter the question/prompt you want to evaluate for good prompting practices"
        )
    
    with col2:
        st.markdown("**User Answer:**")
        llm_response = st.text_area(
            label="User Answer",
            placeholder="Enter the LLM's response/answer that you want to evaluate...",
            height=150,
            label_visibility="collapsed",
            help="Enter the response/answer from the LLM that you want to evaluate"
        )
    
    # Evaluation Button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 **Evaluate Question & Answer**", use_container_width=True, type="primary"):
            # Validation
            if not user_question.strip():
                st.error("❌ Please enter your user question before evaluating.")
                return
            
            if not llm_response.strip():
                st.error("❌ Please enter the user answer before evaluating.")
                return
            
            # Show loading spinner
            with st.spinner("🔄 Evaluating question quality and answer... Please wait"):
                evaluation_result = call_evaluation_api(user_question, llm_response)
            
            if evaluation_result:
                # Store results in session state
                st.session_state['evaluation_result'] = evaluation_result
                st.session_state['user_question'] = user_question
                st.session_state['llm_response'] = llm_response
                st.success("✅ **Evaluation completed successfully!**")
    
    # Display Results
    if 'evaluation_result' in st.session_state:
        st.markdown("---")
        st.markdown('<div class="results-section">', unsafe_allow_html=True)
        
        # Display score metrics
        display_score_metrics(st.session_state['evaluation_result'])
        
        st.markdown("---")
        
        # Display detailed results table
        st.markdown("### 📋 **Detailed Evaluation Results**")
        
        # Create DataFrame
        df = format_evaluation_results(st.session_state['evaluation_result'])
        
        # Display as interactive table
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Category": st.column_config.TextColumn(
                    "Category",
                    width="medium",
                ),
                "Score": st.column_config.TextColumn(
                    "Score",
                    width="small",
                ),
                "Reason": st.column_config.TextColumn(
                    "Reason",
                    width="large",
                ),
                "Improvement": st.column_config.TextColumn(
                    "Improvement Suggestion",
                    width="large",
                )
            }
        )
        
        # Export options
        st.markdown("### 💾 **Export Results**")
        col1, col2 = st.columns(2)
        
        with col1:
            # JSON export
            json_data = json.dumps(st.session_state['evaluation_result'], indent=2)
            st.download_button(
                label="📄 Download as JSON",
                data=json_data,
                file_name="llm_evaluation_results.json",
                mime="application/json"
            )
        
        with col2:
            # CSV export
            csv_data = df.to_csv(index=False)
            st.download_button(
                label="📊 Download as CSV",
                data=csv_data,
                file_name="llm_evaluation_results.csv",
                mime="text/csv"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <img src="Keysight-Logo.wine.svg" 
             alt="Keysight Logo" 
             style="height: 30px; vertical-align: middle; margin-right: 10px; opacity: 0.7;">
        <p style="display: inline; vertical-align: middle;">🚀 <strong>Keysight AI Solutions Group</strong> | Prompt Quality & Response Evaluation System</p>
        <p>Built with FastAPI + Streamlit | Homework Assignment 1</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
