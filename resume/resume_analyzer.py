import re


# -----------------------------
# Skills Database
# -----------------------------

SKILLS = [

    "Python",
    "Java",
    "C++",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Django",
    "Flask",
    "Streamlit",
    "Git",
    "GitHub",
    "Docker",
    "AWS"

]



# -----------------------------
# Extract Skills
# -----------------------------

def extract_skills(text):

    found = []


    for skill in SKILLS:

        if skill.lower() in text.lower():

            found.append(skill)


    return found




# -----------------------------
# Calculate Score
# -----------------------------

def calculate_score(skills):

    total = len(SKILLS)

    found = len(skills)


    if total == 0:

        return 0


    score = int(
        (found / total) * 100
    )


    return score




# -----------------------------
# Resume Analysis
# -----------------------------

def analyze_resume(text):


    skills = extract_skills(text)


    score = calculate_score(skills)



    return {

        "score": score,

        "skills": skills,

        "text": text

    }