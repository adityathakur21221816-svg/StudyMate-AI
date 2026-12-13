
from io import BytesIO
import re
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Pt, Inches

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    ListFlowable,
    ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import inch


class FileService:

    def __init__(self):
        pass

    # Convert basic Markdown text into safe ReportLab text

    def _format_pdf_text(self, text):

        text = escape(str(text))

        # Bold text: **text**
        text = re.sub(
            r"\*\*(.*?)\*\*",
            r"<b>\1</b>",
            text
        )

        # Italic text: *text*
        text = re.sub(
            r"(?<!\*)\*(?!\*)(.*?)(?<!\*)\*(?!\*)",
            r"<i>\1</i>",
            text
        )

        return text

    # TXT Download

    def download_txt(self, text):

        return str(text).encode("utf-8")

    # DOCX Download

    def download_docx(self, text):

        document = Document()

        # Page margins
        section = document.sections[0]
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

        # Default font
        styles = document.styles
        styles["Normal"].font.name = "Arial"
        styles["Normal"].font.size = Pt(10)

        document.add_heading("StudyMate AI", level=1)

        for line in str(text).splitlines():

            line = line.strip()

            if not line:
                continue

            # Main heading
            if line.startswith("# "):
                document.add_heading(line[2:].strip(), level=1)

            # Subheading
            elif line.startswith("## "):
                document.add_heading(line[3:].strip(), level=2)

            # Smaller heading
            elif line.startswith("### "):
                document.add_heading(line[4:].strip(), level=3)

            # Bullet points
            elif line.startswith(("- ", "* ", "• ")):
                paragraph = document.add_paragraph(
                    style="List Bullet"
                )
                paragraph.add_run(line[2:].strip())

            # Numbered points
            elif re.match(r"^\d+[\.)]\s+", line):
                content = re.sub(r"^\d+[\.)]\s+", "", line)
                paragraph = document.add_paragraph(
                    style="List Number"
                )
                paragraph.add_run(content)

            # Normal paragraph
            else:
                paragraph = document.add_paragraph()
                paragraph.add_run(line)

        file = BytesIO()
        document.save(file)
        file.seek(0)

        return file

    # PDF Download

    def download_pdf(self, text):

        file = BytesIO()

        document = SimpleDocTemplate(
            file,
            pagesize=(8.27 * inch, 11.69 * inch),
            rightMargin=0.65 * inch,
            leftMargin=0.65 * inch,
            topMargin=0.65 * inch,
            bottomMargin=0.65 * inch
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "StudyMateTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=19,
            leading=24,
            spaceAfter=16
        )

        heading_style = ParagraphStyle(
            "CustomHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            spaceBefore=12,
            spaceAfter=7
        )

        subheading_style = ParagraphStyle(
            "CustomSubheading",
            parent=styles["Heading3"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            spaceBefore=9,
            spaceAfter=5
        )

        body_style = ParagraphStyle(
            "CustomBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=14,
            alignment=TA_LEFT,
            spaceAfter=6
        )

        story = [
            Paragraph("StudyMate AI", title_style),
            Spacer(1, 5)
        ]

        for line in str(text).splitlines():

            line = line.strip()

            if not line:
                story.append(Spacer(1, 4))
                continue

            # Main heading
            if line.startswith("# "):

                content = self._format_pdf_text(line[2:].strip())

                story.append(
                    Paragraph(content, heading_style)
                )

            # Subheading
            elif line.startswith("## "):

                content = self._format_pdf_text(line[3:].strip())

                story.append(
                    Paragraph(content, heading_style)
                )

            # Smaller heading
            elif line.startswith("### "):

                content = self._format_pdf_text(line[4:].strip())

                story.append(
                    Paragraph(content, subheading_style)
                )

            # Bullet points
            elif line.startswith(("- ", "* ", "• ")):

                content = self._format_pdf_text(line[2:].strip())

                bullet = ListFlowable(
                    [
                        ListItem(
                            Paragraph(content, body_style),
                            leftIndent=12
                        )
                    ],
                    bulletType="bullet",
                    leftIndent=18
                )

                story.append(bullet)

            # Numbered points
            elif re.match(r"^\d+[\.)]\s+", line):

                content = re.sub(r"^\d+[\.)]\s+", "", line)
                content = self._format_pdf_text(content)

                paragraph = Paragraph(
                    content,
                    body_style
                )

                story.append(paragraph)

            # Normal paragraph
            else:

                content = self._format_pdf_text(line)

                story.append(
                    Paragraph(content, body_style)
                )

        document.build(story)

        file.seek(0)

        return file
