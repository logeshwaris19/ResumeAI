from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from werkzeug.utils import secure_filename

import os
import mysql.connector


# =========================================================
# OPTIONAL AI MODEL
# =========================================================

ENABLE_AI_MODEL = False

AI_MODEL_AVAILABLE = False
model_analyze_resume = None


if ENABLE_AI_MODEL:

    try:
        from model.resume_model import model_analyze_resume

        AI_MODEL_AVAILABLE = True

        print("AI Resume Model loaded successfully!")

    except Exception as error:

        AI_MODEL_AVAILABLE = False

        print(
            "AI Resume Model could not be loaded:",
            error
        )


# =========================================================
# FLASK CONFIGURATION
# =========================================================

app = Flask(__name__)

app.secret_key = "resume_ai_secret_key_2026"


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


# =========================================================
# UPLOAD DIRECTORY
# =========================================================

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "static",
    "uploads"
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Maximum file size = 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


# =========================================================
# ALLOWED FILE TYPES
# =========================================================

ALLOWED_EXTENSIONS = {
    "pdf",
    "docx"
}


# =========================================================
# CREATE UPLOAD FOLDER
# =========================================================

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# =========================================================
# DATABASE CONFIGURATION
# =========================================================

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "ai_resume_db",
    "port": 3307
}


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_db_connection():

    try:

        connection = mysql.connector.connect(
            **DB_CONFIG
        )

        if connection.is_connected():

            print("Database connected successfully!")

            return connection

        return None

    except mysql.connector.Error as error:

        print(
            "Database connection error:",
            error
        )

        return None


# =========================================================
# HELPER FUNCTION
# =========================================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(
            ".",
            1
        )[1].lower() in ALLOWED_EXTENSIONS
    )


# =========================================================
# CURRENT USER
# =========================================================

def get_current_user():

    return session.get(
        "user_id"
    )


# =========================================================
# RESUME ANALYZER
# =========================================================

def analyze_resume(resume_text):

    print("\n" + "=" * 60)
    print("RESUME ANALYSIS STARTED")
    print("=" * 60)

    if not resume_text:
        resume_text = ""

    text = resume_text.lower()

    print(
        "Resume text length:",
        len(resume_text)
    )


    # =====================================================
    # SKILLS
    # =====================================================

    skill_keywords = [

        "python",
        "java",
        "javascript",
        "html",
        "css",
        "react",
        "reactjs",
        "node.js",
        "nodejs",

        "sql",
        "mysql",
        "mongodb",
        "sqlite",
        "postgresql",

        "flask",
        "django",

        "git",
        "github",
        "gitlab",

        "pandas",
        "numpy",
        "matplotlib",

        "machine learning",
        "deep learning",
        "artificial intelligence",

        "tensorflow",
        "pytorch",
        "scikit-learn",

        "data science",
        "data analysis",

        "excel",
        "linux",

        "flutter",
        "dart",

        "c++",
        "c",
        "php",

        "power bi",
        "tableau",

        "figma",
        "canva"
    ]


    skills = []

    for skill in skill_keywords:

        if skill.lower() in text:
            skills.append(skill)


    print(
        "Skills found:",
        skills
    )


    # =====================================================
    # RESUME SECTIONS
    # =====================================================

    has_summary = any(
        word in text
        for word in [
            "summary",
            "profile",
            "objective"
        ]
    )


    has_education = any(
        word in text
        for word in [
            "education",
            "degree",
            "b.tech",
            "btech",
            "b.e",
            "be ",
            "b.sc",
            "bsc",
            "college",
            "university"
        ]
    )


    has_projects = any(
        word in text
        for word in [
            "projects",
            "project"
        ]
    )


    has_experience = any(
        word in text
        for word in [
            "experience",
            "internship",
            "intern",
            "work experience"
        ]
    )


    has_certifications = any(
        word in text
        for word in [
            "certification",
            "certifications",
            "certificate",
            "certificates"
        ]
    )


    has_contact = any(
        word in text
        for word in [
            "@",
            "phone",
            "mobile",
            "email",
            "linkedin",
            "github"
        ]
    )


    # =====================================================
    # JOB ROLES
    # =====================================================

    job_roles = {

        "Software Developer": [
            "python",
            "java",
            "javascript",
            "html",
            "css",
            "sql",
            "git",
            "github"
        ],

        "Data Scientist": [
            "python",
            "pandas",
            "numpy",
            "machine learning",
            "data science",
            "scikit-learn",
            "sql"
        ],

        "Web Developer": [
            "html",
            "css",
            "javascript",
            "react",
            "node.js",
            "sql",
            "git"
        ],

        "AI / ML Engineer": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "scikit-learn",
            "numpy",
            "pandas"
        ],

        "Database Developer": [
            "sql",
            "mysql",
            "mongodb",
            "sqlite",
            "database",
            "python"
        ]
    }


    # =====================================================
    # ROLE SCORES
    # =====================================================

    role_scores = {}

    for role, role_skills in job_roles.items():

        matched = 0

        for skill in role_skills:

            if skill.lower() in text:
                matched += 1

        role_scores[role] = matched


    print(
        "Role scores:",
        role_scores
    )


    # =====================================================
    # PREDICT ROLE
    # =====================================================

    predicted_role = max(
        role_scores,
        key=role_scores.get
    )


    role_match = role_scores[
        predicted_role
    ]


    total_role_skills = len(
        job_roles[
            predicted_role
        ]
    )


    if total_role_skills > 0:

        match_percentage = round(
            (
                role_match /
                total_role_skills
            ) * 100
        )

    else:

        match_percentage = 0


    # =====================================================
    # SKILL SCORE
    # =====================================================

    skill_score = min(
        len(skills) * 5,
        40
    )


    # =====================================================
    # SECTION SCORE
    # =====================================================

    section_count = sum([
        has_summary,
        has_education,
        has_projects,
        has_experience,
        has_certifications,
        has_contact
    ])


    section_score = round(
        (
            section_count / 6
        ) * 30
    )


    # =====================================================
    # ATS SCORE
    # =====================================================

    ats_score = 0

    if len(resume_text) >= 300:
        ats_score += 10

    if len(skills) >= 5:
        ats_score += 10

    if has_contact:
        ats_score += 5

    if has_projects:
        ats_score += 5


    # =====================================================
    # FINAL SCORE
    # =====================================================

    score = min(
        skill_score +
        section_score +
        ats_score,
        100
    )


    # =====================================================
    # MISSING SKILLS
    # =====================================================

    required_skills = job_roles[
        predicted_role
    ]


    missing_skills = []

    for skill in required_skills:

        if skill.lower() not in text:

            missing_skills.append(
                skill
            )


    # =====================================================
    # FEEDBACK
    # =====================================================

    feedback = []

    if not has_summary:
        feedback.append(
            "Add a professional summary or career objective."
        )

    if not has_education:
        feedback.append(
            "Add your education details clearly."
        )

    if not has_projects:
        feedback.append(
            "Add relevant academic or personal projects."
        )

    if not has_experience:
        feedback.append(
            "Add internship or work experience if available."
        )

    if not has_certifications:
        feedback.append(
            "Add relevant certifications to strengthen your resume."
        )

    if not has_contact:
        feedback.append(
            "Add complete contact information."
        )


    if missing_skills:

        feedback.append(
            "Consider adding missing skills: "
            +
            ", ".join(
                missing_skills[:5]
            )
        )

    else:

        feedback.append(
            "Your resume contains the major skills for the predicted role."
        )


    if score >= 80:

        feedback.append(
            "Excellent resume. Only minor improvements are required."
        )

    elif score >= 60:

        feedback.append(
            "Good resume. Improve skills, projects and sections for a stronger profile."
        )

    else:

        feedback.append(
            "Your resume needs improvement in skills, sections and ATS optimization."
        )


    # =====================================================
    # AI MODEL
    # =====================================================

    ai_role = predicted_role
    ai_match = match_percentage
    ai_role_scores = role_scores.copy()


    if ENABLE_AI_MODEL and AI_MODEL_AVAILABLE:

        try:

            print(
                "Running AI model..."
            )

            ai_result = model_analyze_resume(
                resume_text
            )


            if ai_result:

                ai_role = ai_result.get(
                    "career_role",
                    predicted_role
                )

                ai_match = ai_result.get(
                    "match_percentage",
                    match_percentage
                )

                ai_role_scores = ai_result.get(
                    "role_scores",
                    role_scores
                )

        except Exception as error:

            print(
                "AI model error:",
                error
            )

            print(
                "Using basic analyzer result."
            )


    # =====================================================
    # FINAL RESULT
    # =====================================================

    result = {

        "score": score,

        "skill_score": skill_score,

        "section_score": section_score,

        "ats_score": ats_score,

        "career_role": ai_role,

        "match_percentage": ai_match,

        "role_scores": ai_role_scores,

        "skills": skills,

        "missing_skills": missing_skills,

        "feedback": feedback,

        "has_summary": has_summary,

        "has_education": has_education,

        "has_projects": has_projects,

        "has_experience": has_experience,

        "has_certifications": has_certifications,

        "has_contact": has_contact
    }


    print(
        "Final score:",
        score
    )

    print(
        "Career role:",
        ai_role
    )

    print(
        "Match:",
        ai_match
    )

    print("=" * 60)
    print("RESUME ANALYSIS COMPLETED")
    print("=" * 60 + "\n")

    return result


# =========================================================
# HOME
# =========================================================

@app.route("/")
def index():

    return render_template(
        "index.html"
    )


# =========================================================
# REGISTER
# =========================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )


        if not name or not email or not password:

            flash(
                "Please fill all fields.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        if len(password) < 6:

            flash(
                "Password must contain at least 6 characters.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        connection = get_db_connection()


        if connection is None:

            flash(
                "Database connection failed. Check MySQL port and database.",
                "error"
            )

            return redirect(
                url_for("register")
            )


        cursor = connection.cursor(
            dictionary=True
        )


        try:

            cursor.execute(
                """
                SELECT id
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            existing_user = cursor.fetchone()


            if existing_user:

                flash(
                    "Email already registered. Please login.",
                    "error"
                )

                return redirect(
                    url_for("login")
                )


            hashed_password = generate_password_hash(
                password
            )


            cursor.execute(
                """
                INSERT INTO users
                (
                    name,
                    email,
                    password
                )
                VALUES
                (
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    name,
                    email,
                    hashed_password
                )
            )


            connection.commit()


            flash(
                "Account created successfully! Please login.",
                "success"
            )


            return redirect(
                url_for("login")
            )


        except mysql.connector.Error as error:

            connection.rollback()

            print(
                "Registration error:",
                error
            )

            flash(
                "Registration failed: " + str(error),
                "error"
            )

            return redirect(
                url_for("register")
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "register.html"
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )


        if not email or not password:

            flash(
                "Please enter email and password.",
                "error"
            )

            return redirect(
                url_for("login")
            )


        connection = get_db_connection()


        if connection is None:

            flash(
                "Database connection failed.",
                "error"
            )

            return redirect(
                url_for("login")
            )


        cursor = connection.cursor(
            dictionary=True
        )


        try:

            cursor.execute(
                """
                SELECT *
                FROM users
                WHERE email = %s
                """,
                (email,)
            )


            user = cursor.fetchone()


            if user and check_password_hash(
                user["password"],
                password
            ):

                session["user_id"] = user["id"]

                session["user_name"] = user["name"]

                session["user_email"] = user["email"]


                flash(
                    "Login successful!",
                    "success"
                )


                return redirect(
                    url_for("dashboard")
                )


            flash(
                "Invalid email or password.",
                "error"
            )


            return redirect(
                url_for("login")
            )


        except Exception as error:

            print(
                "Login error:",
                error
            )

            flash(
                "Login failed. Please try again.",
                "error"
            )

            return redirect(
                url_for("login")
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "login.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(
        url_for("index")
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )


    user_id = session["user_id"]

    connection = get_db_connection()

    total_analyses = 0
    average_score = 0
    best_score = 0
    recent_history = []


    statistics = {
        "total_resumes": 0,
        "total_analyses": 0,
        "average_score": 0,
        "best_score": 0
    }


    if connection:

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT COUNT(*) AS total
                FROM resume_analysis
                WHERE user_id = %s
                """,
                (user_id,)
            )

            total_result = cursor.fetchone()


            if total_result:

                total_analyses = (
                    total_result["total"] or 0
                )


            cursor.execute(
                """
                SELECT
                    AVG(score) AS average_score,
                    MAX(score) AS best_score
                FROM resume_analysis
                WHERE user_id = %s
                """,
                (user_id,)
            )

            score_result = cursor.fetchone()


            if score_result:

                average_score = round(
                    float(
                        score_result["average_score"] or 0
                    )
                )

                best_score = round(
                    float(
                        score_result["best_score"] or 0
                    )
                )


            cursor.execute(
                """
                SELECT
                    id,
                    filename,
                    score,
                    career_role,
                    created_at
                FROM resume_analysis
                WHERE user_id = %s
                ORDER BY created_at DESC
                LIMIT 5
                """,
                (user_id,)
            )

            recent_history = cursor.fetchall()


            statistics = {
                "total_resumes": total_analyses,
                "total_analyses": total_analyses,
                "average_score": average_score,
                "best_score": best_score
            }


        except Exception as error:

            print(
                "Dashboard error:",
                error
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "dashboard.html",
        total_analyses=total_analyses,
        average_score=average_score,
        best_score=best_score,
        recent_history=recent_history,
        statistics=statistics
    )


# =========================================================
# UPLOAD + ANALYZE RESUME
# =========================================================

@app.route(
    "/upload",
    methods=["GET", "POST"]
)
def upload():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )


    if request.method == "POST":

        if "resume" not in request.files:

            flash(
                "Please select a resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        file = request.files["resume"]


        if file.filename == "":

            flash(
                "No file selected.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        if not allowed_file(file.filename):

            flash(
                "Only PDF and DOCX files are allowed.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        filename = secure_filename(
            file.filename
        )


        if not filename:

            flash(
                "Invalid file name.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        base, extension = os.path.splitext(
            filename
        )


        counter = 1

        final_filename = filename


        while os.path.exists(
            os.path.join(
                UPLOAD_FOLDER,
                final_filename
            )
        ):

            final_filename = (
                f"{base}_{counter}{extension}"
            )

            counter += 1


        filepath = os.path.join(
            UPLOAD_FOLDER,
            final_filename
        )


        try:

            file.save(filepath)

            print(
                "File saved successfully."
            )


        except Exception as error:

            print(
                "File save error:",
                error
            )

            flash(
                "Unable to save uploaded file.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        try:

            extension = extension.lower()


            if extension == ".pdf":

                from utils.pdf_reader import (
                    extract_pdf_text
                )

                resume_text = extract_pdf_text(
                    filepath
                )

            else:

                from utils.docx_reader import (
                    extract_docx_text
                )

                resume_text = extract_docx_text(
                    filepath
                )


        except Exception as error:

            print(
                "Text extraction error:",
                error
            )

            if os.path.exists(filepath):

                try:
                    os.remove(filepath)

                except Exception:
                    pass


            flash(
                "Unable to read the uploaded resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        if not resume_text or not resume_text.strip():

            if os.path.exists(filepath):

                try:
                    os.remove(filepath)

                except Exception:
                    pass


            flash(
                "No readable text found in the resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        try:

            result_data = analyze_resume(
                resume_text
            )

        except Exception as error:

            print(
                "Resume analysis error:",
                error
            )

            flash(
                "Resume analysis failed: " + str(error),
                "error"
            )

            return redirect(
                url_for("upload")
            )


        connection = get_db_connection()


        if connection is None:

            flash(
                "Database connection failed.",
                "error"
            )

            return redirect(
                url_for("upload")
            )


        cursor = connection.cursor()


        try:

            skills_text = ", ".join(
                result_data.get(
                    "skills",
                    []
                )
            )


            missing_skills_text = ", ".join(
                result_data.get(
                    "missing_skills",
                    []
                )
            )


            feedback_text = " || ".join(
                result_data.get(
                    "feedback",
                    []
                )
            )


            cursor.execute(
                """
                INSERT INTO resume_analysis
                (
                    user_id,
                    filename,
                    score,
                    skill_score,
                    section_score,
                    ats_score,
                    career_role,
                    match_percentage,
                    skills,
                    missing_skills,
                    feedback,
                    has_summary,
                    has_education,
                    has_projects,
                    has_experience,
                    has_certifications,
                    has_contact
                )
                VALUES
                (
                    %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s
                )
                """,
                (
                    session["user_id"],
                    final_filename,
                    result_data.get("score", 0),
                    result_data.get("skill_score", 0),
                    result_data.get("section_score", 0),
                    result_data.get("ats_score", 0),
                    result_data.get(
                        "career_role",
                        "Software Developer"
                    ),
                    result_data.get(
                        "match_percentage",
                        0
                    ),
                    skills_text,
                    missing_skills_text,
                    feedback_text,
                    result_data.get(
                        "has_summary",
                        False
                    ),
                    result_data.get(
                        "has_education",
                        False
                    ),
                    result_data.get(
                        "has_projects",
                        False
                    ),
                    result_data.get(
                        "has_experience",
                        False
                    ),
                    result_data.get(
                        "has_certifications",
                        False
                    ),
                    result_data.get(
                        "has_contact",
                        False
                    )
                )
            )


            analysis_id = cursor.lastrowid

            connection.commit()


            return redirect(
                url_for(
                    "result",
                    analysis_id=analysis_id
                )
            )


        except Exception as error:

            connection.rollback()

            print(
                "Database save error:",
                error
            )

            flash(
                "Unable to save analysis result: " + str(error),
                "error"
            )

            return redirect(
                url_for("upload")
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "upload.html"
    )


# =========================================================
# RESULT
# =========================================================

@app.route("/result/<int:analysis_id>")
def result(analysis_id):

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )


    connection = get_db_connection()


    if connection is None:

        flash(
            "Database connection failed.",
            "error"
        )

        return redirect(
            url_for("dashboard")
        )


    cursor = connection.cursor(
        dictionary=True
    )


    analysis = None


    try:

        cursor.execute(
            """
            SELECT *
            FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )

        analysis = cursor.fetchone()


    except Exception as error:

        print(
            "Result error:",
            error
        )


    finally:

        cursor.close()
        connection.close()


    if not analysis:

        flash(
            "Analysis not found.",
            "error"
        )

        return redirect(
            url_for("history")
        )


    analysis["skills"] = [
        skill.strip()
        for skill in (
            analysis.get("skills") or ""
        ).split(",")
        if skill.strip()
    ]


    analysis["missing_skills"] = [
        skill.strip()
        for skill in (
            analysis.get("missing_skills") or ""
        ).split(",")
        if skill.strip()
    ]


    analysis["feedback"] = [
        item.strip()
        for item in (
            analysis.get("feedback") or ""
        ).split("||")
        if item.strip()
    ]


    return render_template(
        "result.html",
        result=analysis
    )


# =========================================================
# HISTORY
# =========================================================

@app.route("/history")
def history():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )


    connection = get_db_connection()

    histories = []


    if connection:

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT
                    id,
                    filename,
                    score,
                    career_role,
                    created_at
                FROM resume_analysis
                WHERE user_id = %s
                ORDER BY created_at DESC
                """,
                (
                    session["user_id"],
                )
            )

            histories = cursor.fetchall()


        except Exception as error:

            print(
                "History error:",
                error
            )


        finally:

            cursor.close()
            connection.close()


    return render_template(
        "history.html",
        histories=histories
    )


# =========================================================
# DELETE ANALYSIS
# =========================================================

@app.route(
    "/delete-analysis/<int:analysis_id>",
    methods=["POST"]
)
def delete_analysis(analysis_id):

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )


    connection = get_db_connection()


    if connection is None:

        flash(
            "Database connection failed.",
            "error"
        )

        return redirect(
            url_for("history")
        )


    cursor = connection.cursor(
        dictionary=True
    )


    try:

        cursor.execute(
            """
            SELECT filename
            FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )


        analysis = cursor.fetchone()


        if not analysis:

            flash(
                "Analysis not found.",
                "error"
            )

            return redirect(
                url_for("history")
            )


        filename = analysis.get(
            "filename"
        )


        cursor.execute(
            """
            DELETE FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )


        connection.commit()


        if filename:

            filepath = os.path.join(
                UPLOAD_FOLDER,
                filename
            )


            if os.path.exists(filepath):

                try:

                    os.remove(filepath)

                except Exception as error:

                    print(
                        "File delete error:",
                        error
                    )


        flash(
            "Resume analysis deleted successfully.",
            "success"
        )


    except Exception as error:

        connection.rollback()

        print(
            "Delete analysis error:",
            error
        )

        flash(
            "Unable to delete analysis.",
            "error"
        )


    finally:

        cursor.close()
        connection.close()


    return redirect(
        url_for("history")
    )


# =========================================================
# FILE TOO LARGE
# =========================================================

@app.errorhandler(413)
def file_too_large(error):

    flash(
        "File size must be less than 5 MB.",
        "error"
    )

    return redirect(
        url_for("upload")
    )


# =========================================================
# 404
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "index.html"
    ), 404


# =========================================================
# 500
# =========================================================

@app.errorhandler(500)
def internal_server_error(error):

    print(
        "Internal server error:",
        error
    )

    flash(
        "Something went wrong. Please try again.",
        "error"
    )

    return redirect(
        url_for("index")
    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    print("=" * 60)

    print(
        "ResumeAI Server Starting..."
    )

    print(
        "Database: ai_resume_db"
    )

    print(
        "MySQL Port: 3307"
    )

    print(
        "AI Model:",
        "Enabled" if AI_MODEL_AVAILABLE else "Disabled"
    )

    print(
        "Upload Folder:",
        UPLOAD_FOLDER
    )

    print(
        "URL: http://127.0.0.1:5000"
    )

    print("=" * 60)


    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
    from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from werkzeug.utils import secure_filename

import os
import mysql.connector


# =========================================================
# OPTIONAL AI MODEL
# =========================================================

ENABLE_AI_MODEL = False

AI_MODEL_AVAILABLE = False
model_analyze_resume = None


if ENABLE_AI_MODEL:
    try:
        from model.resume_model import model_analyze_resume

        AI_MODEL_AVAILABLE = True

        print("AI Resume Model loaded successfully!")

    except Exception as error:
        AI_MODEL_AVAILABLE = False

        print(
            "AI Resume Model could not be loaded:",
            error
        )


# =========================================================
# FLASK CONFIGURATION
# =========================================================

app = Flask(__name__)

app.secret_key = "resume_ai_secret_key_2026"


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


# =========================================================
# UPLOAD DIRECTORY
# =========================================================

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "static",
    "uploads"
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


# =========================================================
# ALLOWED FILE TYPES
# =========================================================

ALLOWED_EXTENSIONS = {
    "pdf",
    "docx"
}


# =========================================================
# CREATE UPLOAD FOLDER
# =========================================================

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# =========================================================
# DATABASE CONFIGURATION
# =========================================================

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "ai_resume_db",
    "port": 3307
}


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_db_connection():

    try:

        connection = mysql.connector.connect(
            **DB_CONFIG
        )

        if connection.is_connected():

            print(
                "Database connected successfully!"
            )

            return connection

        return None

    except mysql.connector.Error as error:

        print(
            "Database connection error:",
            error
        )

        return None


# =========================================================
# HELPER FUNCTION
# =========================================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(
            ".",
            1
        )[1].lower() in ALLOWED_EXTENSIONS
    )


# =========================================================
# CURRENT USER
# =========================================================

def get_current_user():

    return session.get(
        "user_id"
    )


# =========================================================
# RESUME ANALYZER
# =========================================================

def analyze_resume(resume_text):

    print("\n" + "=" * 60)
    print("RESUME ANALYSIS STARTED")
    print("=" * 60)

    if not resume_text:
        resume_text = ""

    text = resume_text.lower()

    print(
        "Resume text length:",
        len(resume_text)
    )

    # =====================================================
    # SKILLS
    # =====================================================

    skill_keywords = [

        "python",
        "java",
        "javascript",
        "html",
        "css",
        "react",
        "reactjs",
        "node.js",
        "nodejs",

        "sql",
        "mysql",
        "mongodb",
        "sqlite",
        "postgresql",

        "flask",
        "django",

        "git",
        "github",
        "gitlab",

        "pandas",
        "numpy",
        "matplotlib",

        "machine learning",
        "deep learning",
        "artificial intelligence",

        "tensorflow",
        "pytorch",
        "scikit-learn",

        "data science",
        "data analysis",

        "excel",
        "linux",

        "flutter",
        "dart",

        "c++",
        "c",
        "php",

        "power bi",
        "tableau",

        "figma",
        "canva"

    ]

    skills = []

    for skill in skill_keywords:

        if skill.lower() in text:
            skills.append(skill)

    print(
        "Skills found:",
        skills
    )

    # =====================================================
    # RESUME SECTIONS
    # =====================================================

    has_summary = any(
        word in text
        for word in [
            "summary",
            "profile",
            "objective"
        ]
    )

    has_education = any(
        word in text
        for word in [
            "education",
            "degree",
            "b.tech",
            "btech",
            "b.e",
            "b.sc",
            "bsc",
            "college",
            "university"
        ]
    )

    has_projects = any(
        word in text
        for word in [
            "projects",
            "project"
        ]
    )

    has_experience = any(
        word in text
        for word in [
            "experience",
            "internship",
            "intern",
            "work experience"
        ]
    )

    has_certifications = any(
        word in text
        for word in [
            "certification",
            "certifications",
            "certificate",
            "certificates"
        ]
    )

    has_contact = any(
        word in text
        for word in [
            "@",
            "phone",
            "mobile",
            "email",
            "linkedin",
            "github"
        ]
    )

    # =====================================================
    # JOB ROLES
    # =====================================================

    job_roles = {

        "Software Developer": [
            "python",
            "java",
            "javascript",
            "html",
            "css",
            "sql",
            "git",
            "github"
        ],

        "Data Scientist": [
            "python",
            "pandas",
            "numpy",
            "machine learning",
            "data science",
            "scikit-learn",
            "sql"
        ],

        "Web Developer": [
            "html",
            "css",
            "javascript",
            "react",
            "node.js",
            "sql",
            "git"
        ],

        "AI / ML Engineer": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "scikit-learn",
            "numpy",
            "pandas"
        ],

        "Database Developer": [
            "sql",
            "mysql",
            "mongodb",
            "sqlite",
            "database",
            "python"
        ]

    }

    # =====================================================
    # ROLE SCORES
    # =====================================================

    role_scores = {}

    for role, role_skills in job_roles.items():

        matched = 0

        for skill in role_skills:

            if skill.lower() in text:
                matched += 1

        role_scores[role] = matched

    print(
        "Role scores:",
        role_scores
    )

    # =====================================================
    # PREDICT ROLE
    # =====================================================

    predicted_role = max(
        role_scores,
        key=role_scores.get
    )

    role_match = role_scores[
        predicted_role
    ]

    total_role_skills = len(
        job_roles[
            predicted_role
        ]
    )

    if total_role_skills > 0:

        match_percentage = round(
            (role_match / total_role_skills) * 100
        )

    else:

        match_percentage = 0

    # =====================================================
    # SKILL SCORE
    # =====================================================

    skill_score = min(
        len(skills) * 5,
        40
    )

    # =====================================================
    # SECTION SCORE
    # =====================================================

    section_count = sum([
        has_summary,
        has_education,
        has_projects,
        has_experience,
        has_certifications,
        has_contact
    ])

    section_score = round(
        (section_count / 6) * 30
    )

    # =====================================================
    # ATS SCORE
    # =====================================================

    ats_score = 0

    if len(resume_text) >= 300:
        ats_score += 10

    if len(skills) >= 5:
        ats_score += 10

    if has_contact:
        ats_score += 5

    if has_projects:
        ats_score += 5

    # =====================================================
    # FINAL SCORE
    # =====================================================

    score = min(
        skill_score +
        section_score +
        ats_score,
        100
    )

    # =====================================================
    # MISSING SKILLS
    # =====================================================

    required_skills = job_roles[
        predicted_role
    ]

    missing_skills = []

    for skill in required_skills:

        if skill.lower() not in text:
            missing_skills.append(
                skill
            )

    # =====================================================
    # FEEDBACK
    # =====================================================

    feedback = []

    if not has_summary:
        feedback.append(
            "Add a professional summary or career objective."
        )

    if not has_education:
        feedback.append(
            "Add your education details clearly."
        )

    if not has_projects:
        feedback.append(
            "Add relevant academic or personal projects."
        )

    if not has_experience:
        feedback.append(
            "Add internship or work experience if available."
        )

    if not has_certifications:
        feedback.append(
            "Add relevant certifications to strengthen your resume."
        )

    if not has_contact:
        feedback.append(
            "Add complete contact information."
        )

    if missing_skills:

        feedback.append(
            "Consider adding missing skills: " +
            ", ".join(
                missing_skills[:5]
            )
        )

    else:

        feedback.append(
            "Your resume contains the major skills for the predicted role."
        )

    if score >= 80:

        feedback.append(
            "Excellent resume. Only minor improvements are required."
        )

    elif score >= 60:

        feedback.append(
            "Good resume. Improve skills, projects and sections for a stronger profile."
        )

    else:

        feedback.append(
            "Your resume needs improvement in skills, sections and ATS optimization."
        )

    # =====================================================
    # AI MODEL
    # =====================================================

    ai_role = predicted_role
    ai_match = match_percentage
    ai_role_scores = role_scores.copy()

    if ENABLE_AI_MODEL and AI_MODEL_AVAILABLE:

        try:

            ai_result = model_analyze_resume(
                resume_text
            )

            if ai_result:

                ai_role = ai_result.get(
                    "career_role",
                    predicted_role
                )

                ai_match = ai_result.get(
                    "match_percentage",
                    match_percentage
                )

                ai_role_scores = ai_result.get(
                    "role_scores",
                    role_scores
                )

        except Exception as error:

            print(
                "AI model error:",
                error
            )

    # =====================================================
    # FINAL RESULT
    # =====================================================

    result = {

        "score": score,

        "skill_score": skill_score,

        "section_score": section_score,

        "ats_score": ats_score,

        "career_role": ai_role,

        "match_percentage": ai_match,

        "role_scores": ai_role_scores,

        "skills": skills,

        "missing_skills": missing_skills,

        "feedback": feedback,

        "has_summary": has_summary,

        "has_education": has_education,

        "has_projects": has_projects,

        "has_experience": has_experience,

        "has_certifications": has_certifications,

        "has_contact": has_contact

    }

    print(
        "Final score:",
        score
    )

    print(
        "Career role:",
        ai_role
    )

    print(
        "Match:",
        ai_match
    )

    print("=" * 60)
    print("RESUME ANALYSIS COMPLETED")
    print("=" * 60 + "\n")

    return result


# =========================================================
# HOME
# =========================================================

@app.route("/")
def index():

    return render_template(
        "index.html"
    )


# =========================================================
# REGISTER
# =========================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not name or not email or not password:

            flash(
                "Please fill all fields.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        if password != confirm_password:

            flash(
                "Passwords do not match.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        if len(password) < 6:

            flash(
                "Password must contain at least 6 characters.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        connection = get_db_connection()

        if connection is None:

            flash(
                "Database connection failed. Check MySQL port and database.",
                "error"
            )

            return redirect(
                url_for("register")
            )

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT id
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            existing_user = cursor.fetchone()

            if existing_user:

                flash(
                    "Email already registered. Please login.",
                    "error"
                )

                return redirect(
                    url_for("login")
                )

            hashed_password = generate_password_hash(
                password
            )

            cursor.execute(
                """
                INSERT INTO users
                (
                    name,
                    email,
                    password
                )
                VALUES
                (
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    name,
                    email,
                    hashed_password
                )
            )

            connection.commit()

            flash(
                "Account created successfully! Please login.",
                "success"
            )

            return redirect(
                url_for("login")
            )

        except mysql.connector.Error as error:

            connection.rollback()

            print(
                "Registration error:",
                error
            )

            flash(
                "Registration failed: " + str(error),
                "error"
            )

            return redirect(
                url_for("register")
            )

        finally:

            cursor.close()
            connection.close()

    return render_template(
        "register.html"
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        if not email or not password:

            flash(
                "Please enter email and password.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        connection = get_db_connection()

        if connection is None:

            flash(
                "Database connection failed.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT *
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            user = cursor.fetchone()

            if user and check_password_hash(
                user["password"],
                password
            ):

                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                session["user_email"] = user["email"]

                flash(
                    "Login successful!",
                    "success"
                )

                return redirect(
                    url_for("dashboard")
                )

            flash(
                "Invalid email or password.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        except Exception as error:

            print(
                "Login error:",
                error
            )

            flash(
                "Login failed. Please try again.",
                "error"
            )

            return redirect(
                url_for("login")
            )

        finally:

            cursor.close()
            connection.close()

    return render_template(
        "login.html"
    )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(
        url_for("index")
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(
            url_for("login")
        )

    user_id = session["user_id"]

    connection = get_db_connection()

    total_analyses = 0
    average_score = 0
    best_score = 0
    recent_history = []

    statistics = {
        "total_resumes": 0,
        "total_analyses": 0,
        "average_score": 0,
        "best_score": 0
    }

    if connection:

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT COUNT(*) AS total
                FROM resume_analysis
                WHERE user_id = %s
                """,
                (user_id,)
            )

            total_result = cursor.fetchone()

            if total_result:
                total_analyses = (
                    total_result["total"] or 0
                )

            cursor.execute(
                """
                SELECT
                    AVG(score) AS average_score,
                    MAX(score) AS best_score
                FROM resume_analysis
                WHERE user_id = %s
                """,
                (user_id,)
            )

            score_result = cursor.fetchone()

            if score_result:

                average_score = round(
                    float(
                        score_result["average_score"] or 0
                    )
                )

                best_score = round(
                    float(
                        score_result["best_score"] or 0
                    )
                )

            cursor.execute(
                """
                SELECT
                    id,
                    filename,
                    score,
                    career_role,
                    created_at
                FROM resume_analysis
                WHERE user_id = %s
                ORDER BY created_at DESC
                LIMIT 5
                """,
                (user_id,)
            )

            recent_history = cursor.fetchall()

            statistics = {
                "total_resumes": total_analyses,
                "total_analyses": total_analyses,
                "average_score": average_score,
                "best_score": best_score
            }

        except Exception as error:

            print(
                "Dashboard error:",
                error
            )

        finally:

            cursor.close()
            connection.close()

    return render_template(
        "dashboard.html",
        total_analyses=total_analyses,
        average_score=average_score,
        best_score=best_score,
        recent_history=recent_history,
        statistics=statistics
    )


# =========================================================
# UPLOAD + ANALYZE RESUME
# =========================================================

@app.route(
    "/upload",
    methods=["GET", "POST"]
)
def upload():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    if request.method == "POST":

        if "resume" not in request.files:

            flash(
                "Please select a resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        file = request.files["resume"]

        if file.filename == "":

            flash(
                "No file selected.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        if not allowed_file(
            file.filename
        ):

            flash(
                "Only PDF and DOCX files are allowed.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        filename = secure_filename(
            file.filename
        )

        if not filename:

            flash(
                "Invalid file name.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        base, extension = os.path.splitext(
            filename
        )

        counter = 1

        final_filename = filename

        while os.path.exists(
            os.path.join(
                UPLOAD_FOLDER,
                final_filename
            )
        ):

            final_filename = (
                f"{base}_{counter}{extension}"
            )

            counter += 1

        filepath = os.path.join(
            UPLOAD_FOLDER,
            final_filename
        )

        try:

            file.save(filepath)

        except Exception as error:

            print(
                "File save error:",
                error
            )

            flash(
                "Unable to save uploaded file.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        try:

            extension = extension.lower()

            if extension == ".pdf":

                from utils.pdf_reader import (
                    extract_pdf_text
                )

                resume_text = extract_pdf_text(
                    filepath
                )

            else:

                from utils.docx_reader import (
                    extract_docx_text
                )

                resume_text = extract_docx_text(
                    filepath
                )

        except Exception as error:

            print(
                "Text extraction error:",
                error
            )

            flash(
                "Unable to read the uploaded resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        if not resume_text or not resume_text.strip():

            flash(
                "No readable text found in the resume.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        try:

            result_data = analyze_resume(
                resume_text
            )

        except Exception as error:

            print(
                "Resume analysis error:",
                error
            )

            flash(
                "Resume analysis failed: " + str(error),
                "error"
            )

            return redirect(
                url_for("upload")
            )

        connection = get_db_connection()

        if connection is None:

            flash(
                "Database connection failed. Check MySQL port 3307.",
                "error"
            )

            return redirect(
                url_for("upload")
            )

        cursor = connection.cursor()

        try:

            skills_text = ", ".join(
                result_data.get(
                    "skills",
                    []
                )
            )

            missing_skills_text = ", ".join(
                result_data.get(
                    "missing_skills",
                    []
                )
            )

            feedback_text = " || ".join(
                result_data.get(
                    "feedback",
                    []
                )
            )

            cursor.execute(
                """
                INSERT INTO resume_analysis
                (
                    user_id,
                    filename,
                    score,
                    skill_score,
                    section_score,
                    ats_score,
                    career_role,
                    match_percentage,
                    skills,
                    missing_skills,
                    feedback,
                    has_summary,
                    has_education,
                    has_projects,
                    has_experience,
                    has_certifications,
                    has_contact
                )
                VALUES
                (
                    %s,%s,%s,%s,%s,%s,%s,%s,%s,
                    %s,%s,%s,%s,%s,%s,%s,%s
                )
                """,
                (
                    session["user_id"],
                    final_filename,
                    result_data.get("score", 0),
                    result_data.get("skill_score", 0),
                    result_data.get("section_score", 0),
                    result_data.get("ats_score", 0),
                    result_data.get(
                        "career_role",
                        "Software Developer"
                    ),
                    result_data.get(
                        "match_percentage",
                        0
                    ),
                    skills_text,
                    missing_skills_text,
                    feedback_text,
                    result_data.get(
                        "has_summary",
                        False
                    ),
                    result_data.get(
                        "has_education",
                        False
                    ),
                    result_data.get(
                        "has_projects",
                        False
                    ),
                    result_data.get(
                        "has_experience",
                        False
                    ),
                    result_data.get(
                        "has_certifications",
                        False
                    ),
                    result_data.get(
                        "has_contact",
                        False
                    )
                )
            )

            analysis_id = cursor.lastrowid

            connection.commit()

            return redirect(
                url_for(
                    "result",
                    analysis_id=analysis_id
                )
            )

        except Exception as error:

            connection.rollback()

            print(
                "Database save error:",
                error
            )

            flash(
                "Unable to save analysis result: " + str(error),
                "error"
            )

            return redirect(
                url_for("upload")
            )

        finally:

            cursor.close()
            connection.close()

    return render_template(
        "upload.html"
    )


# =========================================================
# RESULT
# =========================================================

@app.route("/result/<int:analysis_id>")
def result(analysis_id):

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    if connection is None:

        flash(
            "Database connection failed.",
            "error"
        )

        return redirect(
            url_for("dashboard")
        )

    cursor = connection.cursor(
        dictionary=True
    )

    analysis = None

    try:

        cursor.execute(
            """
            SELECT *
            FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )

        analysis = cursor.fetchone()

    except Exception as error:

        print(
            "Result error:",
            error
        )

    finally:

        cursor.close()
        connection.close()

    if not analysis:

        flash(
            "Analysis not found.",
            "error"
        )

        return redirect(
            url_for("history")
        )

    analysis["skills"] = [
        skill.strip()
        for skill in (
            analysis.get("skills") or ""
        ).split(",")
        if skill.strip()
    ]

    analysis["missing_skills"] = [
        skill.strip()
        for skill in (
            analysis.get("missing_skills") or ""
        ).split(",")
        if skill.strip()
    ]

    analysis["feedback"] = [
        item.strip()
        for item in (
            analysis.get("feedback") or ""
        ).split("||")
        if item.strip()
    ]

    return render_template(
        "result.html",
        result=analysis
    )


# =========================================================
# HISTORY
# =========================================================

@app.route("/history")
def history():

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    histories = []

    if connection:

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT
                    id,
                    filename,
                    score,
                    career_role,
                    created_at
                FROM resume_analysis
                WHERE user_id = %s
                ORDER BY created_at DESC
                """,
                (
                    session["user_id"],
                )
            )

            histories = cursor.fetchall()

        except Exception as error:

            print(
                "History error:",
                error
            )

        finally:

            cursor.close()
            connection.close()

    return render_template(
        "history.html",
        histories=histories
    )


# =========================================================
# DELETE ANALYSIS
# =========================================================

@app.route(
    "/delete-analysis/<int:analysis_id>",
    methods=["POST"]
)
def delete_analysis(analysis_id):

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    connection = get_db_connection()

    if connection is None:

        flash(
            "Database connection failed.",
            "error"
        )

        return redirect(
            url_for("history")
        )

    cursor = connection.cursor(
        dictionary=True
    )

    try:

        cursor.execute(
            """
            SELECT filename
            FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )

        analysis = cursor.fetchone()

        if not analysis:

            flash(
                "Analysis not found.",
                "error"
            )

            return redirect(
                url_for("history")
            )

        filename = analysis.get(
            "filename"
        )

        cursor.execute(
            """
            DELETE FROM resume_analysis
            WHERE id = %s
            AND user_id = %s
            """,
            (
                analysis_id,
                session["user_id"]
            )
        )

        connection.commit()

        if filename:

            filepath = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

            if os.path.exists(filepath):

                try:
                    os.remove(filepath)

                except Exception as error:
                    print(
                        "File delete error:",
                        error
                    )

        flash(
            "Resume analysis deleted successfully.",
            "success"
        )

    except Exception as error:

        connection.rollback()

        print(
            "Delete analysis error:",
            error
        )

        flash(
            "Unable to delete analysis.",
            "error"
        )

    finally:

        cursor.close()
        connection.close()

    return redirect(
        url_for("history")
    )


# =========================================================
# FILE TOO LARGE
# =========================================================

@app.errorhandler(413)
def file_too_large(error):

    flash(
        "File size must be less than 5 MB.",
        "error"
    )

    return redirect(
        url_for("upload")
    )


# =========================================================
# 404
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "index.html"
    ), 404


# =========================================================
# 500
# =========================================================

@app.errorhandler(500)
def internal_server_error(error):

    print(
        "Internal server error:",
        error
    )

    flash(
        "Something went wrong. Please try again.",
        "error"
    )

    return redirect(
        url_for("index")
    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    print("=" * 60)

    print(
        "ResumeAI Server Starting..."
    )

    print(
        "Database: ai_resume_db"
    )

    print(
        "MySQL Port: 3307"
    )

    print(
        "AI Model:",
        "Enabled" if AI_MODEL_AVAILABLE else "Disabled"
    )

    print(
        "Upload Folder:",
        UPLOAD_FOLDER
    )

    print(
        "URL: http://127.0.0.1:5000"
    )

    print("=" * 60)

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )