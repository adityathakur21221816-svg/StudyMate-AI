from io import BytesIO

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

from docx import Document

class FileService:

    def __init__(self):
        pass

    # txt file

    def download_txt(self, text):

        return text.encode("utf-8")
    
    # doc file
    
    def download_docx(self, text):

        document = Document()

        document.add_heading("StudyMate AI", level=1)

        document.add_paragraph(text)

        file = BytesIO()

        document.save(file)

        file.seek(0)

        return file
    
    # pdf file 

    def download_pdf(self, text):

        file = BytesIO()

        document = SimpleDocTemplate(file)

        styles = getSampleStyleSheet()

        story = []

        story.append(
            Paragraph("<b>StudyMate AI</b>", styles["Heading1"])
        )

        for line in text.split("\n"):

            if line.strip():

                story.append(
                    Paragraph(line, styles["BodyText"])
                )

        document.build(story)

        file.seek(0)

        return file

