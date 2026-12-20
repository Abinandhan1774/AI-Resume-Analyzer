
from pypdf import PdfReader


def extract_resume_text(pdf_file):

    try:

        reader = PdfReader(pdf_file)

        resume_text = ""

        for page in reader.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        if not resume_text.strip():
            return "No readable text found in this PDF."

        return resume_text

    except Exception as error:

        return f"Error reading resume: {error}"
