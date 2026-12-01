# =========================================================
# PDF READER
# =========================================================
# This file extracts readable text from PDF resumes.
#
# Required package:
#     pip install PyPDF2
#
# Function used by app.py:
#     extract_pdf_text(filepath)
# =========================================================


import os

from PyPDF2 import PdfReader


# =========================================================
# EXTRACT TEXT FROM PDF
# =========================================================

def extract_pdf_text(filepath):
    """
    Extract text from a PDF file.

    Parameters:
        filepath (str):
            Full path of the uploaded PDF file.

    Returns:
        str:
            Extracted text from all readable PDF pages.
    """

    # =====================================================
    # CHECK FILE EXISTS
    # =====================================================

    if not filepath:

        raise ValueError(
            "PDF file path is empty."
        )

    if not os.path.exists(filepath):

        raise FileNotFoundError(
            f"PDF file not found: {filepath}"
        )

    # =====================================================
    # CHECK FILE EXTENSION
    # =====================================================

    extension = os.path.splitext(
        filepath
    )[1].lower()

    if extension != ".pdf":

        raise ValueError(
            "The selected file is not a PDF file."
        )

    # =====================================================
    # READ PDF
    # =====================================================

    try:

        reader = PdfReader(filepath)

    except Exception as error:

        raise Exception(
            f"Unable to open PDF file: {error}"
        )

    # =====================================================
    # EXTRACT PAGE TEXT
    # =====================================================

    extracted_text = []

    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):

        try:

            page_text = page.extract_text()

            if page_text:

                page_text = page_text.strip()

                if page_text:

                    extracted_text.append(
                        page_text
                    )

        except Exception as error:

            print(
                f"Warning: Unable to read page "
                f"{page_number}: {error}"
            )

            continue

    # =====================================================
    # COMBINE ALL PAGES
    # =====================================================

    final_text = "\n\n".join(
        extracted_text
    )

    # =====================================================
    # CLEAN TEXT
    # =====================================================

    final_text = clean_pdf_text(
        final_text
    )

    return final_text


# =========================================================
# CLEAN PDF TEXT
# =========================================================

def clean_pdf_text(text):
    """
    Clean extracted PDF text.

    Removes unnecessary spaces and blank lines
    while keeping the actual resume content.
    """

    if not text:

        return ""

    # Normalize line endings

    text = text.replace(
        "\r\n",
        "\n"
    )

    text = text.replace(
        "\r",
        "\n"
    )

    # Remove excessive spaces

    lines = []

    for line in text.split("\n"):

        line = line.strip()

        if line:

            lines.append(line)

    # Combine cleaned lines

    cleaned_text = "\n".join(
        lines
    )

    return cleaned_text


# =========================================================
# GET PDF PAGE COUNT
# =========================================================

def get_pdf_page_count(filepath):
    """
    Return the number of pages in a PDF.
    """

    if not filepath:

        return 0

    if not os.path.exists(filepath):

        return 0

    try:

        reader = PdfReader(filepath)

        return len(
            reader.pages
        )

    except Exception as error:

        print(
            "PDF page count error:",
            error
        )

        return 0


# =========================================================
# CHECK PDF FILE
# =========================================================

def is_valid_pdf(filepath):
    """
    Check whether the given file is a readable PDF.
    """

    if not filepath:

        return False

    if not os.path.exists(filepath):

        return False

    extension = os.path.splitext(
        filepath
    )[1].lower()

    if extension != ".pdf":

        return False

    try:

        reader = PdfReader(filepath)

        # Try accessing pages

        len(reader.pages)

        return True

    except Exception as error:

        print(
            "Invalid PDF:",
            error
        )

        return False

