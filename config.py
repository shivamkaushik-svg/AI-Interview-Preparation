import os

from dotenv import load_dotenv

load_dotenv()

# =============================
# Project Paths
# =============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(BASE_DIR, "ai_interview.db")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

REPORT_FOLDER = os.path.join(BASE_DIR, "reports")


# =============================
# Create folders automatically
# =============================

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


# =============================
# App Information
# =============================

APP_NAME = "AI Interview Preparation System"
APP_VERSION = "1.0"


# =============================
# Security
# =============================

SECRET_KEY = "AI_INTERVIEW_2026"


# =============================
# Resume Upload
# =============================

ALLOWED_EXTENSIONS = [
    "pdf",
    "docx"
]


# =============================
# Theme
# =============================

PRIMARY_COLOR = "#2563EB"
SUCCESS_COLOR = "#16A34A"
WARNING_COLOR = "#F59E0B"
DANGER_COLOR = "#DC2626"


# =============================
# Groq AI Configuration
# =============================

# Paste your Groq API Key here


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Recommended Models
# llama-3.3-70b-versatile   (Best)
# llama-3.1-8b-instant      (Fast)
# qwen/qwen3-32b            (Very Good)

GROQ_MODEL = "llama-3.3-70b-versatile"