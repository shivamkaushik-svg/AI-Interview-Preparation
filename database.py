import sqlite3

from config import DATABASE_PATH


# =============================
# Database Connection
# =============================

def get_connection():

    conn = sqlite3.connect(
        DATABASE_PATH
    )

    conn.row_factory = sqlite3.Row

    return conn



# =============================
# Create Tables
# =============================

def create_tables():

    conn = get_connection()

    cursor = conn.cursor()


    # -------------------------
    # Users Table
    # -------------------------

    cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        full_name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password BLOB NOT NULL,

        role TEXT DEFAULT 'user',

        created_at TIMESTAMP DEFAULT (datetime('now','localtime'))

    )
    """
    )


    # -------------------------
    # Resume Table
    # -------------------------

    cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS resumes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        file_name TEXT,

        resume_score INTEGER,

        ats_score INTEGER,

        skills TEXT,

        upload_date TIMESTAMP DEFAULT (datetime('now','localtime')),

        FOREIGN KEY(user_id)
        REFERENCES users(id)

    )
    """
    )


    # -------------------------
    # Interview Table
    # -------------------------

    cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS interviews(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        subject TEXT,

        job_role TEXT,

        question TEXT,

        answer TEXT,

        score INTEGER,

        feedback TEXT,

        strengths TEXT,

        weaknesses TEXT,

        improvements TEXT,

        interview_date TIMESTAMP DEFAULT (datetime('now','localtime')),

        FOREIGN KEY(user_id)
        REFERENCES users(id)

    )
    """
    )


    # -------------------------
    # Feedback Table
    # -------------------------

    cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS feedback(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        rating INTEGER,

        message TEXT,

        created_at TIMESTAMP DEFAULT (datetime('now','localtime')),

        FOREIGN KEY(user_id)
        REFERENCES users(id)

    )
    """
    )


    conn.commit()

    conn.close()



# =============================
# Save Interview Result
# =============================

def save_interview_result(
    user_id,
    subject,
    job_role,
    question,
    answer,
    score,
    feedback,
    strengths,
    weaknesses,
    improvements
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    INSERT INTO interviews

    (
        user_id,
        subject,
        job_role,
        question,
        answer,
        score,
        feedback,
        strengths,
        weaknesses,
        improvements
    )

    VALUES (?,?,?,?,?,?,?,?,?,?)

    """,

    (
        user_id,
        subject,
        job_role,
        question,
        answer,
        score,
        feedback,
        strengths,
        weaknesses,
        improvements
    )

    )


    conn.commit()

    conn.close()

    return True



# =============================
# Save Feedback
# =============================

def save_feedback(
    user_id,
    rating,
    message
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    INSERT INTO feedback

    (
        user_id,
        rating,
        message
    )

    VALUES(?,?,?)

    """,

    (
        user_id,
        rating,
        message
    )

    )


    conn.commit()

    conn.close()

    return True
# =============================
# Save Resume
# =============================

def save_resume(
    user_id,
    file_name,
    resume_score,
    ats_score,
    skills
):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    INSERT INTO resumes

    (
        user_id,
        file_name,
        resume_score,
        ats_score,
        skills
    )

    VALUES(?,?,?,?,?)

    """,

    (
        user_id,
        file_name,
        resume_score,
        ats_score,
        skills
    )

    )


    conn.commit()

    conn.close()

    return True



# =============================
# Get Previous Questions
# =============================

def get_previous_questions(subject):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT question
    FROM interviews
    WHERE subject=?

    """,
    (subject,)
    )


    rows = cursor.fetchall()


    conn.close()


    return [
        row["question"]
        for row in rows
    ]



# =============================
# Get User Feedback
# =============================

def get_user_feedback(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT *
    FROM feedback
    WHERE user_id=?
    ORDER BY id DESC

    """,
    (user_id,)
    )


    data = cursor.fetchall()


    conn.close()


    return data



# =============================
# Get User Resumes
# =============================

def get_user_resumes(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT *
    FROM resumes
    WHERE user_id=?
    ORDER BY id DESC

    """,
    (user_id,)
    )


    data = cursor.fetchall()


    conn.close()


    return data



# =============================
# Get All Users (Admin)
# =============================

def get_all_users():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT *
    FROM users
    ORDER BY id DESC

    """
    )


    data = cursor.fetchall()


    conn.close()


    return data



# =============================
# Get All Resumes (Admin)
# =============================

def get_all_resumes():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT *
    FROM resumes
    ORDER BY id DESC

    """
    )


    data = cursor.fetchall()


    conn.close()


    return data



# =============================
# Get All Interviews (Admin)
# =============================

def get_all_interviews():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    SELECT *
    FROM interviews
    ORDER BY id DESC

    """
    )


    data = cursor.fetchall()


    conn.close()


    return data



# =============================
# Delete User
# =============================

def delete_user(user_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        "DELETE FROM resumes WHERE user_id=?",
        (user_id,)
    )


    cursor.execute(
        "DELETE FROM interviews WHERE user_id=?",
        (user_id,)
    )


    cursor.execute(
        "DELETE FROM feedback WHERE user_id=?",
        (user_id,)
    )


    cursor.execute(
        "DELETE FROM users WHERE id=?",
        (user_id,)
    )


    conn.commit()

    conn.close()


    return True



# =============================
# Delete Resume
# =============================

def delete_resume(resume_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    DELETE FROM resumes
    WHERE id=?

    """,
    (resume_id,)
    )


    conn.commit()

    conn.close()


    return True



# =============================
# Delete Interview
# =============================

def delete_interview(interview_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    DELETE FROM interviews
    WHERE id=?

    """,
    (interview_id,)
    )


    conn.commit()

    conn.close()


    return True



# =============================
# Delete Feedback
# =============================

def delete_feedback(feedback_id):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
    """
    DELETE FROM feedback
    WHERE id=?

    """,
    (feedback_id,)
    )


    conn.commit()

    conn.close()


    return True



# =============================
# Create Database
# =============================

if __name__ == "__main__":

    create_tables()

    print(
        "✅ Database created successfully"
    )