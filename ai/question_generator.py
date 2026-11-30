# ==========================================
# AI Interview Question Generator
# Using Groq API
# ==========================================

import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from database import get_previous_questions


# ==========================================
# Groq Client
# ==========================================

client = Groq(
    api_key=GROQ_API_KEY
) if GROQ_API_KEY else None


# ==========================================
# Generate AI Interview Question
# ==========================================

def generate_ai_question(subject, level="Medium", topic=None):

    try:

        # Check API Key
        if not GROQ_API_KEY or client is None:
            return "Error: GROQ_API_KEY is missing. Please add it in Render Environment Variables."

        # History key
        history_subject = (
            f"{subject} | {topic}"
            if topic
            else subject
        )

        # Get previous questions
        previous_questions = get_previous_questions(history_subject)

        previous_text = "\n".join(
            previous_questions[-15:]
        )

        # Topic instruction
        topic_text = (
            f"Specific Topic:\n{topic}"
            if topic
            else "Choose an important topic from the subject."
        )

        prompt = f"""
You are a professional technical interviewer.

Generate ONE unique interview question.

Subject:
{subject}

{topic_text}

Difficulty Level:
{level}

Previous Questions:
{previous_text}

Rules:
- Do not repeat previous questions.
- Generate a completely new question.
- Question must be related to the selected topic.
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

            temperature=0.7,

            max_completion_tokens=700,

            reasoning_effort="low"
        )

        print("Response received")

        question = (
            response
            .choices[0]
            .message
            .content
        )

        if not question or not question.strip():
            return "Error: AI returned an empty response. Please try again."

        return question.strip()

    except Exception as e:

        print("GROQ ERROR:", e)

        return f"Connection Error: {str(e)}"


# ==========================================
# Generate MCQ Interview Question
# ==========================================

def generate_ai_mcq(subject, level="Medium", topic=None):

    try:

        # Check API Key
        if not GROQ_API_KEY or client is None:
            return {
                "error": "GROQ_API_KEY is missing."
            }

        # History key
        history_subject = (
            f"{subject} | {topic}"
            if topic
            else subject
        )

        # Get previous questions
        previous_questions = get_previous_questions(history_subject)

        previous_text = "\n".join(
            previous_questions[-15:]
        )

        topic_text = (
            f"Specific Topic:\n{topic}"
            if topic
            else "Choose an important topic from the subject."
        )

        prompt = f"""
You are a professional technical interviewer.

Generate ONE unique multiple-choice question.

Subject:
{subject}

{topic_text}

Difficulty:
{level}

Previous Questions:
{previous_text}

Rules:
- Generate exactly one MCQ.
- Provide exactly four options A, B, C and D.
- Only one option must be correct.
- Questions must be technically accurate.
- Match the selected difficulty.
- Do not repeat previous questions.
- Return valid JSON only.
- Do not use Markdown.

Required JSON format:

{{
    "question": "Your question",
    "options": {{
        "A": "Option A",
        "B": "Option B",
        "C": "Option C",
        "D": "Option D"
    }},
    "correct_answer": "A",
    "explanation": "Explanation of the correct answer"
}}
"""

        print("Generating MCQ using Groq...")
        print("Model:", GROQ_MODEL)

        response = client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.5,

            max_completion_tokens=1200,

            reasoning_effort="low"
        )

        result = response.choices[0].message.content

        if not result or not result.strip():
            return {
                "error": "AI returned an empty response."
            }

        # Remove Markdown formatting if present
        result = result.strip()

        if result.startswith("```"):
            result = result.replace("```json", "", 1)
            result = result.replace("```", "").strip()

        mcq = json.loads(result)

        # Validate MCQ
        required_options = ["A", "B", "C", "D"]

        if not all(
            option in mcq.get("options", {})
            for option in required_options
        ):
            return {
                "error": "AI did not generate all four options."
            }

        correct_answer = str(
            mcq.get("correct_answer", "")
        ).strip().upper()

        if correct_answer not in required_options:
            return {
                "error": "Invalid correct answer returned by AI."
            }

        mcq["correct_answer"] = correct_answer

        return mcq

    except Exception as e:

        print("GROQ MCQ ERROR:", e)

        return {
            "error": str(e)
        }