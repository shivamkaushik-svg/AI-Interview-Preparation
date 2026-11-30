# ==================================
# AI Interview Engine
# ==================================

from ai.question_generator import (
    generate_ai_question,
    generate_ai_mcq
)

from ai.answer_evaluator import evaluate_ai_answer


# ==================================
# Start Interview
# ==================================

def start_interview(subject, level="Medium", topic=None):
    """
    Generate descriptive interview question using Groq AI
    """

    question = generate_ai_question(
        subject,
        level,
        topic
    )

    return question


# ==================================
# Start MCQ Interview
# ==================================

def start_mcq_interview(subject, level="Medium", topic=None):
    """
    Generate MCQ interview question using Groq AI
    """

    mcq = generate_ai_mcq(
        subject,
        level,
        topic
    )

    return mcq


# ==================================
# Evaluate Candidate Answer
# ==================================

def check_answer(question, answer, subject):
    """
    Evaluate candidate answer using Groq AI
    """

    result = evaluate_ai_answer(
        question,
        answer,
        subject
    )

    return result


# ==================================
# Feedback Helper
# ==================================

def get_feedback(score):

    if score >= 80:
        return {
            "level": "Excellent",
            "message": "Excellent answer! Your concepts are clear, technically accurate, and well explained."
        }

    elif score >= 60:
        return {
            "level": "Good",
            "message": "Good answer. Try adding more real-world examples and explaining your approach in greater detail."
        }

    elif score >= 40:
        return {
            "level": "Average",
            "message": "Your answer covers some important points, but it needs better technical depth and clarity."
        }

    else:
        return {
            "level": "Needs Improvement",
            "message": "Revise the fundamentals, practice more interview questions, and answer with examples."
        }