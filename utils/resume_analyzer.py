# =========================================================
# AI RESUME ANALYZER
# =========================================================
# This module analyzes resume text and provides:
#
# 1. Resume Score
# 2. ATS Score
# 3. Skill Score
# 4. Section Score
# 5. Career Role Prediction
# 6. Career Role Match Percentage
# 7. Detected Skills
# 8. Missing Skills
# 9. Resume Feedback
#
# Main function:
#     analyze_resume(resume_text)
# =========================================================

import re


# =========================================================
# SKILL DATABASE
# =========================================================

SKILL_KEYWORDS = [

    # Programming Languages
    "python",
    "java",
    "javascript",
    "typescript",
    "c++",
    "c",
    "php",

    # Web Development
    "html",
    "css",
    "react",
    "reactjs",
    "node.js",
    "nodejs",

    # Databases
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "sqlite",
    "database",

    # Frameworks
    "flask",
    "django",
    "spring boot",

    # Version Control
    "git",
    "github",
    "gitlab",

    # Data Science
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",

    # AI / ML
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "ai",
    "tensorflow",
    "pytorch",
    "scikit-learn",
    "sklearn",

    # Data
    "data science",
    "data analysis",

    # Tools
    "excel",
    "power bi",
    "tableau",

    # Operating Systems
    "linux",
    "windows",

    # Mobile Development
    "flutter",
    "dart",
    "android",

    # APIs
    "rest api",
    "api",
    "json",

    # Cloud
    "cloud",
    "aws",
    "azure",
    "google cloud",

    # DevOps
    "docker",
    "kubernetes",

    # Design
    "figma",
    "canva",

    # Soft Skills
    "communication",
    "problem solving",
    "teamwork",
    "leadership"

]


# =========================================================
# CAREER ROLE DATABASE
# =========================================================

JOB_ROLES = {

    "Software Developer": [

        "python",
        "java",
        "javascript",
        "sql",
        "git",
        "github",
        "html",
        "css"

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

    "Data Scientist": [

        "python",
        "pandas",
        "numpy",
        "machine learning",
        "data science",
        "scikit-learn",
        "sql"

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

    ],

    "Frontend Developer": [

        "html",
        "css",
        "javascript",
        "react",
        "typescript",
        "figma"

    ],

    "Backend Developer": [

        "python",
        "java",
        "flask",
        "django",
        "node.js",
        "sql",
        "api",
        "git"

    ],

    "Data Analyst": [

        "python",
        "sql",
        "excel",
        "pandas",
        "data analysis",
        "power bi",
        "tableau"

    ],

    "Flutter Developer": [

        "flutter",
        "dart",
        "firebase",
        "android",
        "git"

    ]

}


# =========================================================
# TEXT NORMALIZATION
# =========================================================

def normalize_text(text):

    if not text:
        return ""

    text = str(text).lower()

    # Replace different dash types
    text = text.replace("–", "-")
    text = text.replace("—", "-")

    # Replace multiple spaces/newlines
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# =========================================================
# CHECK KEYWORD
# =========================================================

def contains_keyword(text, keyword):

    if not text or not keyword:
        return False

    text = text.lower()
    keyword = keyword.lower()

    # -----------------------------------------------------
    # Special case: C++
    # -----------------------------------------------------

    if keyword == "c++":

        pattern = (
            r"(?<![a-zA-Z])"
            + re.escape(keyword)
            + r"(?![a-zA-Z])"
        )

        return re.search(
            pattern,
            text
        ) is not None

    # -----------------------------------------------------
    # Special case: C
    # -----------------------------------------------------

    if keyword == "c":

        pattern = (
            r"(?<![a-zA-Z])"
            + re.escape(keyword)
            + r"(?![a-zA-Z])"
        )

        return re.search(
            pattern,
            text
        ) is not None

    # -----------------------------------------------------
    # Multi-word / special keywords
    # -----------------------------------------------------

    if (
        " " in keyword
        or "." in keyword
        or "-" in keyword
        or "+" in keyword
    ):

        return keyword in text

    # -----------------------------------------------------
    # Normal keywords
    # -----------------------------------------------------

    pattern = (
        r"\b"
        + re.escape(keyword)
        + r"\b"
    )

    return re.search(
        pattern,
        text
    ) is not None


# =========================================================
# DETECT SKILLS
# =========================================================

def detect_skills(text):

    detected_skills = []

    for skill in SKILL_KEYWORDS:

        if contains_keyword(
            text,
            skill
        ):

            # Avoid duplicate React
            if skill == "reactjs":

                if "react" in detected_skills:
                    continue

            # Avoid duplicate Node.js
            if skill == "nodejs":

                if "node.js" in detected_skills:
                    continue

            # Avoid duplicate Scikit Learn
            if skill == "sklearn":

                if "scikit-learn" in detected_skills:
                    continue

            detected_skills.append(
                skill
            )

    return detected_skills


# =========================================================
# DETECT RESUME SECTIONS
# =========================================================

def detect_sections(text):

    sections = {

        "summary": False,
        "education": False,
        "projects": False,
        "experience": False,
        "certifications": False,
        "contact": False,
        "skills": False,
        "achievements": False

    }

    # =====================================================
    # SUMMARY
    # =====================================================

    summary_keywords = [

        "summary",
        "professional summary",
        "profile",
        "career objective",
        "objective",
        "about me"

    ]

    for keyword in summary_keywords:

        if keyword in text:

            sections["summary"] = True
            break

    # =====================================================
    # EDUCATION
    # =====================================================

    education_keywords = [

        "education",
        "academic qualification",
        "qualification",
        "b.tech",
        "btech",
        "b.e",
        "b.e.",
        "be ",
        "b.sc",
        "bsc",
        "m.tech",
        "mtech",
        "m.e",
        "m.e.",
        "me ",
        "m.sc",
        "msc",
        "college",
        "university",
        "school"

    ]

    for keyword in education_keywords:

        if keyword in text:

            sections["education"] = True
            break

    # =====================================================
    # PROJECTS
    # =====================================================

    project_keywords = [

        "projects",
        "project",
        "academic project",
        "personal project",
        "mini project",
        "major project"

    ]

    for keyword in project_keywords:

        if keyword in text:

            sections["projects"] = True
            break

    # =====================================================
    # EXPERIENCE
    # =====================================================

    experience_keywords = [

        "experience",
        "work experience",
        "professional experience",
        "internship",
        "intern",
        "employment",
        "worked at"

    ]

    for keyword in experience_keywords:

        if keyword in text:

            sections["experience"] = True
            break

    # =====================================================
    # CERTIFICATIONS
    # =====================================================

    certification_keywords = [

        "certification",
        "certifications",
        "certificate",
        "certificates",
        "course completion"

    ]

    for keyword in certification_keywords:

        if keyword in text:

            sections["certifications"] = True
            break

    # =====================================================
    # CONTACT
    # =====================================================

    email_found = re.search(

        r"[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+"
        r"\.[A-Za-z]{2,}",

        text

    )

    phone_found = re.search(

        r"(?:\+91[\s-]?)?"
        r"[6-9]\d{9}",

        text

    )

    contact_keywords = [

        "linkedin",
        "github",
        "phone",
        "mobile",
        "email",
        "contact"

    ]

    contact_keyword_found = any(

        keyword in text

        for keyword in contact_keywords

    )

    if (
        email_found
        or phone_found
        or contact_keyword_found
    ):

        sections["contact"] = True

    # =====================================================
    # SKILLS SECTION
    # =====================================================

    skill_section_keywords = [

        "skills",
        "technical skills",
        "technical skill",
        "core skills",
        "programming skills"

    ]

    for keyword in skill_section_keywords:

        if keyword in text:

            sections["skills"] = True
            break

    # =====================================================
    # ACHIEVEMENTS
    # =====================================================

    achievement_keywords = [

        "achievement",
        "achievements",
        "award",
        "awards",
        "honors",
        "honour",
        "hackathon"

    ]

    for keyword in achievement_keywords:

        if keyword in text:

            sections["achievements"] = True
            break

    return sections


# =========================================================
# CAREER ROLE PREDICTION
# =========================================================

def predict_career_role(text):

    role_scores = {}

    for role, required_skills in JOB_ROLES.items():

        matched_skills = 0

        for skill in required_skills:

            if contains_keyword(
                text,
                skill
            ):

                matched_skills += 1

        role_scores[role] = matched_skills

    # -----------------------------------------------------
    # Find highest role score
    # -----------------------------------------------------

    predicted_role = max(
        role_scores,
        key=role_scores.get
    )

    highest_score = role_scores[
        predicted_role
    ]

    # -----------------------------------------------------
    # If no skill is found
    # -----------------------------------------------------

    if highest_score == 0:

        predicted_role = "Software Developer"

    return (
        predicted_role,
        role_scores
    )


# =========================================================
# ROLE MATCH PERCENTAGE
# =========================================================

def calculate_role_match(
    text,
    predicted_role
):

    required_skills = JOB_ROLES.get(
        predicted_role,
        []
    )

    if not required_skills:
        return 0

    matched = 0

    for skill in required_skills:

        if contains_keyword(
            text,
            skill
        ):

            matched += 1

    percentage = (

        matched /
        len(required_skills)

    ) * 100

    return round(
        percentage
    )


# =========================================================
# MISSING SKILLS
# =========================================================

def find_missing_skills(
    text,
    predicted_role
):

    required_skills = JOB_ROLES.get(
        predicted_role,
        []
    )

    missing_skills = []

    for skill in required_skills:

        if not contains_keyword(
            text,
            skill
        ):

            missing_skills.append(
                skill
            )

    return missing_skills


# =========================================================
# SKILL SCORE
# =========================================================

def calculate_skill_score(
    skills
):

    skill_count = len(
        skills
    )

    # Maximum = 40 points

    score = min(
        skill_count * 5,
        40
    )

    return score


# =========================================================
# SECTION SCORE
# =========================================================

def calculate_section_score(
    sections
):

    important_sections = [

        "summary",
        "education",
        "projects",
        "experience",
        "certifications",
        "contact"

    ]

    completed = 0

    for section in important_sections:

        if sections.get(
            section,
            False
        ):

            completed += 1

    score = round(

        (
            completed /
            len(important_sections)
        ) * 30

    )

    return score


# =========================================================
# ATS SCORE
# =========================================================

def calculate_ats_score(
    resume_text,
    skills,
    sections
):

    score = 0

    # -----------------------------------------------------
    # Resume length
    # -----------------------------------------------------

    if len(resume_text) >= 1000:

        score += 10

    elif len(resume_text) >= 500:

        score += 8

    elif len(resume_text) >= 300:

        score += 6

    elif len(resume_text) >= 150:

        score += 3

    # -----------------------------------------------------
    # Skills
    # -----------------------------------------------------

    if len(skills) >= 8:

        score += 10

    elif len(skills) >= 5:

        score += 8

    elif len(skills) >= 3:

        score += 5

    elif len(skills) >= 1:

        score += 2

    # -----------------------------------------------------
    # Contact
    # -----------------------------------------------------

    if sections.get(
        "contact",
        False
    ):

        score += 5

    # -----------------------------------------------------
    # Projects
    # -----------------------------------------------------

    if sections.get(
        "projects",
        False
    ):

        score += 5

    # Maximum ATS score = 30

    return min(
        score,
        30
    )


# =========================================================
# RESUME QUALITY SCORE
# =========================================================

def calculate_quality_score(
    resume_text
):

    score = 0

    # -----------------------------------------------------
    # Resume length
    # -----------------------------------------------------

    if len(resume_text) >= 1000:

        score += 20

    elif len(resume_text) >= 500:

        score += 15

    elif len(resume_text) >= 300:

        score += 10

    elif len(resume_text) >= 150:

        score += 5

    # -----------------------------------------------------
    # Email
    # -----------------------------------------------------

    if re.search(

        r"[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+"
        r"\.[A-Za-z]{2,}",

        resume_text

    ):

        score += 5

    # -----------------------------------------------------
    # Phone
    # -----------------------------------------------------

    if re.search(

        r"(?:\+91[\s-]?)?"
        r"[6-9]\d{9}",

        resume_text

    ):

        score += 5

    return min(
        score,
        30
    )


# =========================================================
# GENERATE FEEDBACK
# =========================================================

def generate_feedback(
    resume_text,
    skills,
    sections,
    missing_skills,
    score
):

    feedback = []

    # =====================================================
    # SUMMARY
    # =====================================================

    if not sections.get(
        "summary",
        False
    ):

        feedback.append(

            "Add a professional summary "
            "or career objective at the beginning "
            "of your resume."

        )

    # =====================================================
    # EDUCATION
    # =====================================================

    if not sections.get(
        "education",
        False
    ):

        feedback.append(

            "Add your education details clearly, "
            "including degree, college and graduation year."

        )

    # =====================================================
    # SKILLS
    # =====================================================

    if len(skills) < 5:

        feedback.append(

            "Add more relevant technical skills "
            "that match your target job role."

        )

    elif len(skills) >= 10:

        feedback.append(

            "Your resume contains a strong range "
            "of technical skills."

        )

    else:

        feedback.append(

            "Your technical skills section is good. "
            "Consider adding more role-specific skills."

        )

    # =====================================================
    # PROJECTS
    # =====================================================

    if not sections.get(
        "projects",
        False
    ):

        feedback.append(

            "Add academic or personal projects "
            "with technologies and your contribution."

        )

    # =====================================================
    # EXPERIENCE
    # =====================================================

    if not sections.get(
        "experience",
        False
    ):

        feedback.append(

            "Add internship or work experience if available. "
            "Freshers can highlight internships and academic projects."

        )

    # =====================================================
    # CERTIFICATIONS
    # =====================================================

    if not sections.get(
        "certifications",
        False
    ):

        feedback.append(

            "Add relevant certifications and online courses "
            "to strengthen your profile."

        )

    # =====================================================
    # CONTACT
    # =====================================================

    if not sections.get(
        "contact",
        False
    ):

        feedback.append(

            "Add complete contact information including "
            "email, phone number and professional profile links."

        )

    # =====================================================
    # SKILLS SECTION
    # =====================================================

    if not sections.get(
        "skills",
        False
    ):

        feedback.append(

            "Create a clearly labelled Technical Skills "
            "section for better ATS readability."

        )

    # =====================================================
    # ACHIEVEMENTS
    # =====================================================

    if not sections.get(
        "achievements",
        False
    ):

        feedback.append(

            "Consider adding achievements, awards, "
            "hackathons or other accomplishments."

        )

    # =====================================================
    # ATS
    # =====================================================

    if len(resume_text) < 300:

        feedback.append(

            "Your resume appears short. Add meaningful "
            "project, skill, education and achievement details."

        )

    # =====================================================
    # MISSING SKILLS
    # =====================================================

    if missing_skills:

        missing_display = ", ".join(
            missing_skills[:5]
        )

        feedback.append(

            "Consider learning or adding these "
            "role-related skills: "
            + missing_display
            + "."

        )

    else:

        feedback.append(

            "Your resume contains the major skills "
            "required for the predicted career role."

        )

    # =====================================================
    # SCORE FEEDBACK
    # =====================================================

    if score >= 85:

        feedback.append(

            "Excellent resume. Your profile is well "
            "structured and contains strong relevant information."

        )

    elif score >= 70:

        feedback.append(

            "Good resume. A few improvements in skills, "
            "projects and ATS optimization can make it stronger."

        )

    elif score >= 50:

        feedback.append(

            "Average resume. Improve the structure, "
            "technical skills, projects and relevant sections."

        )

    else:

        feedback.append(

            "Your resume needs significant improvement. "
            "Focus on skills, projects, education, contact "
            "details and ATS-friendly formatting."

        )

    return feedback


# =========================================================
# MAIN RESUME ANALYZER
# =========================================================

def analyze_resume(
    resume_text
):
    """
    Main resume analysis function.

    Parameters
    ----------
    resume_text : str
        Text extracted from PDF or DOCX.

    Returns
    -------
    dict
        Complete resume analysis result.
    """

    # =====================================================
    # VALIDATION
    # =====================================================

    if not resume_text:

        return {

            "score": 0,

            "skill_score": 0,

            "section_score": 0,

            "ats_score": 0,

            "career_role": "Software Developer",

            "match_percentage": 0,

            "skills": [],

            "missing_skills": [],

            "feedback": [

                "No resume text was found."

            ],

            "has_summary": False,

            "has_education": False,

            "has_projects": False,

            "has_experience": False,

            "has_certifications": False,

            "has_contact": False

        }

    # =====================================================
    # NORMALIZE TEXT
    # =====================================================

    text = normalize_text(
        resume_text
    )

    # =====================================================
    # DETECT SKILLS
    # =====================================================

    skills = detect_skills(
        text
    )

    # =====================================================
    # DETECT SECTIONS
    # =====================================================

    sections = detect_sections(
        text
    )

    # =====================================================
    # CAREER ROLE
    # =====================================================

    predicted_role, role_scores = predict_career_role(
        text
    )

    # =====================================================
    # ROLE MATCH
    # =====================================================

    match_percentage = calculate_role_match(

        text,

        predicted_role

    )

    # =====================================================
    # MISSING SKILLS
    # =====================================================

    missing_skills = find_missing_skills(

        text,

        predicted_role

    )

    # =====================================================
    # SKILL SCORE
    # =====================================================

    skill_score = calculate_skill_score(
        skills
    )

    # =====================================================
    # SECTION SCORE
    # =====================================================

    section_score = calculate_section_score(
        sections
    )

    # =====================================================
    # ATS SCORE
    # =====================================================

    ats_score = calculate_ats_score(

        resume_text,

        skills,

        sections

    )

    # =====================================================
    # QUALITY SCORE
    # =====================================================

    quality_score = calculate_quality_score(
        resume_text
    )

    # =====================================================
    # FINAL SCORE
    # =====================================================
    #
    # Skill Score   = 40
    # Section Score = 30
    # ATS Score     = 30
    #
    # Total = 100
    #
    # Quality score is an additional indicator.
    # Small adjustment is applied.
    # =====================================================

    score = (

        skill_score
        +
        section_score
        +
        ats_score

    )

    # -----------------------------------------------------
    # Quality adjustment
    # -----------------------------------------------------

    if quality_score >= 25:

        score += 2

    elif quality_score >= 15:

        score += 1

    score = min(
        score,
        100
    )

    # =====================================================
    # FEEDBACK
    # =====================================================

    feedback = generate_feedback(

        resume_text,

        skills,

        sections,

        missing_skills,

        score

    )

    # =====================================================
    # RETURN FINAL RESULT
    # =====================================================

    return {

        "score": score,

        "skill_score": skill_score,

        "section_score": section_score,

        "ats_score": ats_score,

        "career_role": predicted_role,

        "match_percentage": match_percentage,

        "skills": skills,

        "missing_skills": missing_skills,

        "feedback": feedback,

        "has_summary": sections.get(
            "summary",
            False
        ),

        "has_education": sections.get(
            "education",
            False
        ),

        "has_projects": sections.get(
            "projects",
            False
        ),

        "has_experience": sections.get(
            "experience",
            False
        ),

        "has_certifications": sections.get(
            "certifications",
            False
        ),

        "has_contact": sections.get(
            "contact",
            False
        )

    }


# =========================================================
# TEST FUNCTION
# =========================================================

if __name__ == "__main__":

    sample_resume = """

    John Doe

    john@example.com
    +91 9876543210
    linkedin.com/in/johndoe
    github.com/johndoe

    Professional Summary

    Computer Science student interested in software
    development and artificial intelligence.

    Education

    B.Tech Computer Science Engineering
    KSR College of Engineering

    Skills

    Python, Java, SQL, HTML, CSS, JavaScript,
    React, Flask, MySQL, Git, GitHub,
    Pandas, NumPy, Machine Learning

    Projects

    AI Resume Analyzer using Python and Flask.

    Experience

    Software Development Intern.

    Certifications

    Python Certification.
    Machine Learning Certification.

    Achievements

    Participated in hackathon.

    """

    result = analyze_resume(
        sample_resume
    )

    print(
        "\n"
        + "=" * 60
    )

    print(
        "AI RESUME ANALYSIS"
    )

    print(
        "=" * 60
    )

    print(
        "Resume Score:",
        result["score"]
    )

    print(
        "Skill Score:",
        result["skill_score"]
    )

    print(
        "Section Score:",
        result["section_score"]
    )

    print(
        "ATS Score:",
        result["ats_score"]
    )

    print(
        "Career Role:",
        result["career_role"]
    )

    print(
        "Role Match:",
        str(
            result["match_percentage"]
        )
        + "%"
    )

    print(
        "Skills:",
        ", ".join(
            result["skills"]
        )
    )

    print(
        "Missing Skills:",
        ", ".join(
            result["missing_skills"]
        )
    )

    print(
        "\nFeedback:"
    )

    for item in result["feedback"]:

        print(
            "-",
            item
        )

    print(
        "=" * 60
    )