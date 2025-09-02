#!/usr/bin/env python3
"""
Test script for the Prompt Quality Evaluation System
"""

import requests
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_prompt_evaluation():
    """Test the evaluation with good vs bad prompts"""
    
    # Test data - Bad prompt example
    bad_prompt_data = {
        "user_question": "Tell me about AI",
        "llm_response": "AI is artificial intelligence. It's a technology that makes computers smart. AI can do many things like recognize images, understand speech, and make decisions. It's used in many industries today."
    }
    
    # Test data - Good prompt example  
    good_prompt_data = {
        "user_question": """You are an AI expert writing for business executives. 

Please explain artificial intelligence in business contexts, focusing on:
1. 3 key applications currently being used
2. ROI potential for each application  
3. Implementation challenges

Format: Business memo style, 300-400 words, include specific examples.
Constraints: Avoid technical jargon, focus on practical business value.""",
        "llm_response": """MEMORANDUM

TO: Executive Leadership Team
FROM: AI Strategy Consultant
RE: Artificial Intelligence Business Applications

EXECUTIVE SUMMARY
This memo outlines three key AI applications currently delivering measurable business value, their ROI potential, and implementation considerations.

KEY APPLICATIONS

1. Customer Service Automation
AI chatbots and virtual assistants handle 70-80% of routine customer inquiries, reducing response times from hours to seconds. Companies like Bank of America report 90% customer satisfaction with their AI assistant "Erica."

2. Predictive Analytics for Supply Chain
Machine learning algorithms forecast demand patterns and optimize inventory levels. Walmart's AI-driven supply chain management has reduced inventory costs by 15% while improving product availability.

3. Fraud Detection and Risk Management
AI systems analyze transaction patterns in real-time to identify fraudulent activities. JPMorgan Chase's AI fraud detection system has reduced false positives by 50% while catching 30% more actual fraud cases.

ROI POTENTIAL
- Customer Service: 40-60% cost reduction in support operations
- Supply Chain: 10-20% inventory cost savings, 15% improvement in delivery times
- Fraud Detection: 25-40% reduction in fraud losses, 50% decrease in investigation time

IMPLEMENTATION CHALLENGES
Primary obstacles include data quality requirements (clean, structured data is essential), employee training and change management, and initial technology investment costs ranging from $100K to $2M depending on scope.

RECOMMENDATION
Begin with customer service automation as it offers the fastest ROI and lowest implementation risk, then expand to supply chain optimization based on initial success metrics."""
    }
    
    try:
        print("🧪 Testing Prompt Quality Evaluation System")
        print("=" * 60)
        
        # Test bad prompt
        print("\n1. Testing BAD prompt example...")
        response = requests.post(
            "http://localhost:8000/evaluate",
            json=bad_prompt_data,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Bad prompt evaluation successful")
            
            # Show some key scores
            prompt_clarity = result.get("Prompt Clarity & Instructions", {}).get("score", "N/A")
            role_context = result.get("Role & Context Definition", {}).get("score", "N/A")
            output_format = result.get("Output Format Guidance", {}).get("score", "N/A")
            
            print(f"   📊 Prompt Clarity & Instructions: {prompt_clarity}/5")
            print(f"   📊 Role & Context Definition: {role_context}/5") 
            print(f"   📊 Output Format Guidance: {output_format}/5")
            
        else:
            print(f"❌ Bad prompt test failed: {response.status_code} - {response.text}")
            return False
        
        # Test good prompt
        print("\n2. Testing GOOD prompt example...")
        response = requests.post(
            "http://localhost:8000/evaluate",
            json=good_prompt_data,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Good prompt evaluation successful")
            
            # Show some key scores
            prompt_clarity = result.get("Prompt Clarity & Instructions", {}).get("score", "N/A")
            role_context = result.get("Role & Context Definition", {}).get("score", "N/A")
            output_format = result.get("Output Format Guidance", {}).get("score", "N/A")
            
            print(f"   📊 Prompt Clarity & Instructions: {prompt_clarity}/5")
            print(f"   📊 Role & Context Definition: {role_context}/5")
            print(f"   📊 Output Format Guidance: {output_format}/5")
            
        else:
            print(f"❌ Good prompt test failed: {response.status_code} - {response.text}")
            return False
        
        print("\n" + "=" * 60)
        print("🎉 Prompt evaluation system is working correctly!")
        print("\n💡 Notice how the good prompt should score higher on:")
        print("   - Prompt Clarity & Instructions")
        print("   - Role & Context Definition") 
        print("   - Output Format Guidance")
        print("   - Constraint & Boundary Setting")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend API. Make sure it's running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Error testing evaluation: {str(e)}")
        return False

if __name__ == "__main__":
    test_prompt_evaluation()
