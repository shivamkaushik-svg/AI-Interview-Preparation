# ==========================================
# AI Interview Answer Evaluator
# Using Groq API
# ==========================================

import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


# ==========================================
# Groq Client
# ==========================================

client = Groq(
    api_key=GROQ_API_KEY
)


# ==========================================
# Evaluate Interview Answer using Groq
# ==========================================

def evaluate_ai_answer(
    question,
    answer,
    subject
):
    """
    Evaluate interview answer using Groq AI
    """


    prompt = f"""
You are an expert technical interviewer.

Evaluate the candidate answer.

Subject:
{subject}


Interview Question:
{question}


Candidate Answer:
{answer}


Analyze the answer and return ONLY valid JSON.

Give:

- score (0-100)
- performance level
- strengths
- weaknesses
- improvement suggestions
- detailed feedback


JSON Format:

{{
    "score": 85,

    "level": "Good",

    "strengths": [
        "..."
    ],

    "weaknesses": [
        "..."
    ],

    "improvements": [
        "..."
    ],

    "feedback": "..."
}}

Important:
Return only JSON.
Do not add markdown.
Do not add ```json.
"""


    try:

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

            temperature=0.3
        )


        result = (
            response
            .choices[0]
            .message
            .content
            .strip()
        )


        print("Groq Response:")
        print(result)


        # Convert AI response into JSON

        try:

            evaluation = json.loads(
                result
            )


        except Exception:

            evaluation = {

                "score": 0,

                "level": "Error",

                "strengths": [],

                "weaknesses": [],

                "improvements": [],

                "feedback": result

            }


        return evaluation


    except Exception as e:

        print("GROQ ERROR:", e)

        return {

            "score": 0,

            "level": "Error",

            "strengths": [],

            "weaknesses": [],

            "improvements": [],

            "feedback": str(e)

        }