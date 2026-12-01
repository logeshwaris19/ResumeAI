# =========================================================
# DOCX READER
# =========================================================
# This file extracts text from DOCX resumes.
#
# Required package:
#     pip install python-docx
#
# Function used by app.py:
#     extract_docx_text(filepath)
# =========================================================


import os

from docx import Document


# =========================================================
# EXTRACT TEXT FROM DOCX
# =========================================================

def extract_docx_text(filepath):
    """
    Extract text from a DOCX file.

    Parameters:
        filepath (str):
            Full path of the uploaded DOCX file.

    Returns:
        str:
            Extracted text from paragraphs and tables.
    """

    # =====================================================
    # CHECK FILE PATH
    # =====================================================

    if not filepath:

        print(
            "DOCX extraction error: File path is empty."
        )

        return ""

    # =====================================================
    # CHECK FILE EXISTS
    # =====================================================

    if not os.path.exists(filepath):

        print(
            "DOCX extraction error: File not found:",
            filepath
        )

        return ""

    # =====================================================
    # CHECK EXTENSION
    # =====================================================

    extension = os.path.splitext(
        filepath
    )[1].lower()

    if extension != ".docx":

        print(
            "DOCX extraction error: "
            "File is not a DOCX document."
        )

        return ""

    text_parts = []

    # =====================================================
    # OPEN DOCX
    # =====================================================

    try:

        document = Document(
            filepath
        )

        # =================================================
        # EXTRACT PARAGRAPHS
        # =================================================

        for paragraph in document.paragraphs:

            paragraph_text = paragraph.text.strip()

            if paragraph_text:

                text_parts.append(
                    paragraph_text
                )

        # =================================================
        # EXTRACT TABLE TEXT
        # =================================================

        for table in document.tables:

            for row in table.rows:

                row_text = []

                for cell in row.cells:

                    cell_text = cell.text.strip()

                    if cell_text:

                        row_text.append(
                            cell_text
                        )

                if row_text:

                    text_parts.append(
                        " | ".join(row_text)
                    )

    except Exception as error:

        print(
            "DOCX extraction error:",
            error
        )

        return ""

    # =====================================================
    # COMBINE TEXT
    # =====================================================

    final_text = "\n".join(
        text_parts
    )

    # =====================================================
    # CLEAN TEXT
    # =====================================================

    final_text = clean_docx_text(
        final_text
    )

    return final_text


# =========================================================
# CLEAN DOCX TEXT
# =========================================================

def clean_docx_text(text):
    """
    Clean extracted DOCX text.
    """

    if not text:

        return ""

    lines = []

    for line in text.splitlines():

        line = line.strip()

        if line:

            lines.append(line)

    return "\n".join(
        lines
    )


# =========================================================
# CHECK DOCX FILE
# =========================================================

def is_valid_docx(filepath):
    """
    Check whether a DOCX file can be opened successfully.
    """

    if not filepath:

        return False

    if not os.path.exists(filepath):

        return False

    extension = os.path.splitext(
        filepath
    )[1].lower()

    if extension != ".docx":

        return False

    try:

        Document(filepath)

        return True

    except Exception as error:

        print(
            "Invalid DOCX file:",
            error
        )

        return False