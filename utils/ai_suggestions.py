import os
from dotenv import load_dotenv
from google import genai

print("===== ai_suggestions.py loaded =====")

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("API Key starts with:", api_key[:8] if api_key else "None")

client = genai.Client(api_key=api_key)

def get_ai_suggestions(resume_text, job_description):
    print("===== get_ai_suggestions() called =====")

    prompt = f"""
You are an ATS Resume Reviewer.

Resume:
{resume_text}

Job Description:
{job_description}

Provide:
1. Resume Strengths
2. Weaknesses
3. Missing Skills
4. Improvement Suggestions
5. Overall ATS Feedback
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    print("Gemini call successful")

    return response.text