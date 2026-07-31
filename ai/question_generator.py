# ==========================================
# AI Interview Question Generator
# Using Groq API
# ==========================================

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from database import get_previous_questions


# ==========================================
# Groq Client
# ==========================================

client = Groq(
    api_key=GROQ_API_KEY
)


# ==========================================
# Generate AI Interview Question
# ==========================================

def generate_ai_question(subject, level="Medium"):

    try:

        # Check API Key
        if not GROQ_API_KEY:
            return "Error: GROQ_API_KEY is missing. Please add it in Render Environment Variables."


        # Get previous questions
        previous_questions = get_previous_questions(subject)


        previous_text = "\n".join(
            previous_questions[-15:]
        )


        prompt = f"""
You are a professional technical interviewer.

Generate ONE unique interview question.

Subject:
{subject}

Difficulty Level:
{level}

Previous Questions:
{previous_text}

Rules:
- Do not repeat previous questions.
- Generate a completely new question.
- Question should be practical.
- Suitable for real technical interviews.
- Focus on industry-level concepts.
- Return ONLY the question.
"""


        print("Connecting to Groq API...")
        print("Model:", GROQ_MODEL)


        response = client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=1.0
        )


        print("Response received")


        question = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )


        return question


    except Exception as e:

        print("GROQ ERROR:", e)

        return f"Connection Error: {str(e)}"