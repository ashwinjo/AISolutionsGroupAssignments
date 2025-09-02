#!/usr/bin/env python3
"""
Test script for the LLM Response Evaluator System
"""

import requests
import json
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def test_api_connection():
    """Test if the API is running and accessible"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend API is running and accessible")
            return True
        else:
            print(f"❌ Backend API returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend API. Make sure it's running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error testing API: {str(e)}")
        return False

def test_evaluation():
    """Test the evaluation endpoint with sample data"""
    sample_data = {
        "user_question": "What is machine learning?",
        "llm_response": "Machine learning is a subset of artificial intelligence that enables computers to learn and improve from experience without being explicitly programmed. It involves algorithms that can identify patterns in data and make predictions or decisions based on those patterns."
    }
    
    try:
        response = requests.post(
            "http://localhost:8000/evaluate",
            json=sample_data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Evaluation endpoint working correctly")
            print("\n📊 Sample evaluation results:")
            
            for category, details in result.items():
                print(f"  {category}: {details['score']}/5")
            
            return True
        else:
            print(f"❌ Evaluation failed with status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing evaluation: {str(e)}")
        return False

def main():
    """Main test function"""
    print("🧪 Testing LLM Response Evaluator System (OpenAI-powered)")
    print("=" * 60)
    
    # Test API connection
    print("\n1. Testing API Connection...")
    if not test_api_connection():
        print("\n💡 To start the backend:")
        print("   1. Set your OpenAI API key: export OPENAI_API_KEY='your_key'")
        print("   2. cd backend && python main.py")
        return
    
    # Test evaluation
    print("\n2. Testing Evaluation Endpoint...")
    if not test_evaluation():
        print("\n💡 Common issues:")
        print("   - Check if OPENAI_API_KEY is set correctly")
        print("   - Verify your OpenAI API key has sufficient credits")
        print("   - Ensure your key has access to GPT-4")
        return
    
    print("\n" + "=" * 60)
    print("🎉 All tests passed! OpenAI-powered system is working correctly.")
    print("\n🚀 To use the system:")
    print("   1. Keep the backend running")
    print("   2. Start the frontend: cd frontend && streamlit run app.py")
    print("   3. Open http://localhost:8501 in your browser")
    print("\n💰 Note: This system uses OpenAI's GPT-4 API, which incurs costs per evaluation.")

if __name__ == "__main__":
    main()
