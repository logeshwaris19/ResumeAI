# =========================================================
# RESUME AI MODEL
# =========================================================
# This module provides a lightweight Machine Learning model
# for predicting a suitable career role from resume text.
#
# Used by:
#     utils/resume_analyzer.py
#
# Supported roles:
#     1. Software Developer
#     2. Web Developer
#     3. Data Scientist
#     4. AI / ML Engineer
#     5. Database Developer
#     6. Frontend Developer
#     7. Backend Developer
#     8. Data Analyst
#     9. Flutter Developer
#
# Model:
#     TF-IDF Vectorizer + Logistic Regression
#
# Required packages:
#     scikit-learn
#     joblib
#
# The model automatically creates its training dataset
# from the sample resume data below.
# =========================================================


import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# =========================================================
# MODEL DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_FILE = os.path.join(
    BASE_DIR,
    "resume_role_model.pkl"
)


# =========================================================
# TRAINING DATA
# =========================================================
# Small built-in dataset.
#
# This makes the project easy to run without needing an
# external CSV file.
#
# For a college project/demo this is sufficient.
# =========================================================

TRAINING_DATA = [

    # -----------------------------------------------------
    # SOFTWARE DEVELOPER
    # -----------------------------------------------------

    (
        "software developer python java javascript sql "
        "git github programming coding application development",
        "Software Developer"
    ),

    (
        "java developer python programming sql git github "
        "software engineering application development",
        "Software Developer"
    ),

    (
        "software engineer java python javascript mysql "
        "github git coding algorithms",
        "Software Developer"
    ),

    (
        "application developer python java sql database "
        "git software development",
        "Software Developer"
    ),


    # -----------------------------------------------------
    # WEB DEVELOPER
    # -----------------------------------------------------

    (
        "web developer html css javascript react node.js "
        "sql responsive website frontend backend",
        "Web Developer"
    ),

    (
        "website developer html css javascript react "
        "nodejs mysql github web application",
        "Web Developer"
    ),

    (
        "web development html css javascript bootstrap "
        "react node.js api",
        "Web Developer"
    ),

    (
        "full stack web developer html css javascript "
        "react node.js sql git github",
        "Web Developer"
    ),


    # -----------------------------------------------------
    # DATA SCIENTIST
    # -----------------------------------------------------

    (
        "data scientist python pandas numpy machine learning "
        "scikit-learn data science statistics sql",
        "Data Scientist"
    ),

    (
        "data science python pandas numpy machine learning "
        "data analysis statistics visualization sql",
        "Data Scientist"
    ),

    (
        "data scientist artificial intelligence python "
        "pandas numpy sklearn machine learning",
        "Data Scientist"
    ),

    (
        "machine learning data science python pandas numpy "
        "scikit-learn tensorflow statistics",
        "Data Scientist"
    ),


    # -----------------------------------------------------
    # AI / ML ENGINEER
    # -----------------------------------------------------

    (
        "ai engineer artificial intelligence machine learning "
        "deep learning python tensorflow pytorch numpy pandas",
        "AI / ML Engineer"
    ),

    (
        "machine learning engineer python tensorflow "
        "pytorch deep learning neural networks artificial intelligence",
        "AI / ML Engineer"
    ),

    (
        "deep learning engineer python tensorflow pytorch "
        "machine learning neural networks computer vision",
        "AI / ML Engineer"
    ),

    (
        "artificial intelligence python deep learning "
        "tensorflow scikit-learn machine learning",
        "AI / ML Engineer"
    ),


    # -----------------------------------------------------
    # DATABASE DEVELOPER
    # -----------------------------------------------------

    (
        "database developer sql mysql mongodb sqlite "
        "database python queries database management",
        "Database Developer"
    ),

    (
        "database engineer mysql sql postgresql mongodb "
        "database administration queries",
        "Database Developer"
    ),

    (
        "sql developer mysql database sql queries "
        "stored procedures database management",
        "Database Developer"
    ),

    (
        "database developer sql mysql python mongodb "
        "database design",
        "Database Developer"
    ),


    # -----------------------------------------------------
    # FRONTEND DEVELOPER
    # -----------------------------------------------------

    (
        "frontend developer html css javascript react "
        "typescript figma user interface ui ux",
        "Frontend Developer"
    ),

    (
        "front end developer html css javascript reactjs "
        "typescript responsive design figma",
        "Frontend Developer"
    ),

    (
        "frontend web development javascript react css "
        "html typescript ui design",
        "Frontend Developer"
    ),

    (
        "ui developer html css javascript react figma "
        "user interface responsive website",
        "Frontend Developer"
    ),


    # -----------------------------------------------------
    # BACKEND DEVELOPER
    # -----------------------------------------------------

    (
        "backend developer python flask django sql api "
        "rest api mysql git server development",
        "Backend Developer"
    ),

    (
        "backend engineer python flask django node.js "
        "sql rest api github",
        "Backend Developer"
    ),

    (
        "server side developer python flask mysql "
        "database api rest api git",
        "Backend Developer"
    ),

    (
        "backend development java python django flask "
        "sql api database",
        "Backend Developer"
    ),


    # -----------------------------------------------------
    # DATA ANALYST
    # -----------------------------------------------------

    (
        "data analyst python sql excel pandas data analysis "
        "power bi tableau visualization",
        "Data Analyst"
    ),

    (
        "data analyst excel sql power bi tableau python "
        "pandas reporting dashboard",
        "Data Analyst"
    ),

    (
        "business data analyst excel sql data visualization "
        "power bi tableau analytics",
        "Data Analyst"
    ),

    (
        "data analysis python excel sql pandas tableau "
        "power bi reporting",
        "Data Analyst"
    ),


    # -----------------------------------------------------
    # FLUTTER DEVELOPER
    # -----------------------------------------------------

    (
        "flutter developer dart flutter firebase android "
        "mobile application development git",
        "Flutter Developer"
    ),

    (
        "mobile app developer flutter dart firebase "
        "android ios github",
        "Flutter Developer"
    ),

    (
        "flutter application development dart firebase "
        "android mobile app git",
        "Flutter Developer"
    ),

    (
        "dart flutter developer mobile application firebase "
        "android studio git",
        "Flutter Developer"
    )

]


# =========================================================
# PREPARE DATA
# =========================================================

def prepare_training_data():

    texts = []
    labels = []

    for text, label in TRAINING_DATA:

        texts.append(
            text.lower()
        )

        labels.append(
            label
        )

    return texts, labels


# =========================================================
# CREATE MODEL
# =========================================================

def create_model():

    # -----------------------------------------------------
    # TF-IDF
    # -----------------------------------------------------

    vectorizer = TfidfVectorizer(

        lowercase=True,

        stop_words="english",

        ngram_range=(1, 2),

        max_features=5000

    )

    # -----------------------------------------------------
    # LOGISTIC REGRESSION
    # -----------------------------------------------------

    classifier = LogisticRegression(

        max_iter=2000,

        random_state=42

    )

    # -----------------------------------------------------
    # PIPELINE
    # -----------------------------------------------------

    model = Pipeline(

        [
            (
                "tfidf",
                vectorizer
            ),

            (
                "classifier",
                classifier
            )
        ]

    )

    return model


# =========================================================
# TRAIN MODEL
# =========================================================

def train_model():

    texts, labels = prepare_training_data()

    model = create_model()

    model.fit(
        texts,
        labels
    )

    return model


# =========================================================
# SAVE MODEL
# =========================================================

def save_model(model):

    try:

        joblib.dump(
            model,
            MODEL_FILE
        )

        print(
            "Resume role model saved successfully:"
        )

        print(
            MODEL_FILE
        )

        return True

    except Exception as error:

        print(
            "Model save error:",
            error
        )

        return False


# =========================================================
# LOAD MODEL
# =========================================================

def load_model():

    # -----------------------------------------------------
    # If model exists, load it
    # -----------------------------------------------------

    if os.path.exists(
        MODEL_FILE
    ):

        try:

            model = joblib.load(
                MODEL_FILE
            )

            return model

        except Exception as error:

            print(
                "Model loading error:",
                error
            )

            print(
                "Creating a new model..."
            )

    # -----------------------------------------------------
    # Train new model
    # -----------------------------------------------------

    model = train_model()

    # -----------------------------------------------------
    # Save model
    # -----------------------------------------------------

    save_model(
        model
    )

    return model


# =========================================================
# PREDICT CAREER ROLE
# =========================================================

def predict_role(resume_text):

    """
    Predict the most suitable career role.

    Parameters
    ----------
    resume_text : str
        Extracted resume text.

    Returns
    -------
    str
        Predicted career role.
    """

    if not resume_text:

        return "Software Developer"

    text = str(
        resume_text
    ).strip()

    if not text:

        return "Software Developer"

    try:

        model = load_model()

        prediction = model.predict(
            [text]
        )

        if prediction is not None and len(prediction) > 0:

            return str(
                prediction[0]
            )

    except Exception as error:

        print(
            "Role prediction error:",
            error
        )

    # -----------------------------------------------------
    # Safe fallback
    # -----------------------------------------------------

    return "Software Developer"


# =========================================================
# PREDICT ROLE WITH CONFIDENCE
# =========================================================

def predict_role_with_confidence(
    resume_text
):

    """
    Predict career role and return confidence.

    Returns
    -------
    dict

    Example:

    {
        "role": "Software Developer",
        "confidence": 78
    }
    """

    if not resume_text:

        return {

            "role": "Software Developer",

            "confidence": 0

        }

    text = str(
        resume_text
    ).strip()

    if not text:

        return {

            "role": "Software Developer",

            "confidence": 0

        }

    try:

        model = load_model()

        prediction = model.predict(
            [text]
        )

        predicted_role = str(
            prediction[0]
        )

        confidence = 0

        # -------------------------------------------------
        # Logistic Regression probability
        # -------------------------------------------------

        if hasattr(
            model,
            "predict_proba"
        ):

            probabilities = model.predict_proba(
                [text]
            )

            if probabilities is not None:

                confidence = float(
                    max(
                        probabilities[0]
                    ) * 100
                )

        confidence = round(
            confidence
        )

        return {

            "role": predicted_role,

            "confidence": confidence

        }

    except Exception as error:

        print(
            "Prediction confidence error:",
            error
        )

        return {

            "role": "Software Developer",

            "confidence": 0

        }


# =========================================================
# GET ROLE PROBABILITIES
# =========================================================

def get_role_probabilities(
    resume_text
):

    """
    Return probability score for every supported role.

    Example:

    {
        "Software Developer": 32.5,
        "Web Developer": 18.4,
        ...
    }
    """

    if not resume_text:

        return {}

    text = str(
        resume_text
    ).strip()

    if not text:

        return {}

    try:

        model = load_model()

        probabilities = model.predict_proba(
            [text]
        )[0]

        classes = model.classes_

        results = {}

        for role, probability in zip(
            classes,
            probabilities
        ):

            results[str(role)] = round(
                float(probability) * 100,
                2
            )

        # -------------------------------------------------
        # Sort highest probability first
        # -------------------------------------------------

        results = dict(

            sorted(

                results.items(),

                key=lambda item: item[1],

                reverse=True

            )

        )

        return results

    except Exception as error:

        print(
            "Role probability error:",
            error
        )

        return {}


# =========================================================
# TRAIN AND SAVE MODEL
# =========================================================

def train_and_save():

    """
    Train the model manually and save it.

    Useful when running:

        python model/resume_model.py
    """

    print(
        "\n"
        + "=" * 60
    )

    print(
        "TRAINING RESUME AI MODEL"
    )

    print(
        "=" * 60
    )

    print(
        "Training samples:",
        len(TRAINING_DATA)
    )

    model = train_model()

    if save_model(
        model
    ):

        print(
            "Model training completed successfully."
        )

    else:

        print(
            "Model training completed, but saving failed."
        )

    print(
        "=" * 60
    )


# =========================================================
# TEST MODEL
# =========================================================

def test_model():

    """
    Test the model using sample resumes.
    """

    print(
        "\n"
        + "=" * 60
    )

    print(
        "TESTING RESUME AI MODEL"
    )

    print(
        "=" * 60
    )

    sample_resumes = [

        (
            "Python Java SQL MySQL Git GitHub "
            "software development application programming"
        ),

        (
            "HTML CSS JavaScript React TypeScript "
            "frontend web development Figma"
        ),

        (
            "Python Pandas NumPy Machine Learning "
            "Scikit-learn Data Science SQL"
        ),

        (
            "Python TensorFlow PyTorch Deep Learning "
            "Artificial Intelligence Machine Learning"
        ),

        (
            "SQL MySQL MongoDB SQLite Database "
            "database management queries"
        ),

        (
            "Python Flask Django REST API SQL "
            "backend development Git"
        ),

        (
            "Python SQL Excel Pandas Power BI "
            "Tableau Data Analysis"
        ),

        (
            "Flutter Dart Firebase Android "
            "mobile application development Git"
        )

    ]

    for index, resume in enumerate(
        sample_resumes,
        start=1
    ):

        result = predict_role_with_confidence(
            resume
        )

        print()

        print(
            "Sample Resume:",
            index
        )

        print(
            "Predicted Role:",
            result["role"]
        )

        print(
            "Confidence:",
            str(
                result["confidence"]
            )
            + "%"
        )

    print()

    print(
        "=" * 60
    )


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    # -----------------------------------------------------
    # Train model
    # -----------------------------------------------------

    train_and_save()

    # -----------------------------------------------------
    # Test model
    # -----------------------------------------------------

    test_model()