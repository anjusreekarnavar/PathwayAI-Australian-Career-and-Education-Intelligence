from pathlib import Path

import pymupdf
from docx import Document


output_dir = Path("data/samples")
output_dir.mkdir(parents=True, exist_ok=True)


cv_text = """Alex Taylor

EDUCATION
Bachelor of Computer Science
Example University, Australia
2018 - 2021

WORK EXPERIENCE
Software Developer
Example Technologies
2022 - 2024

Developed Python applications.
Managed SQL databases.
Deployed applications using Docker.

TECHNICAL SKILLS
Python, SQL, Docker, Git, Linux

CERTIFICATIONS
AWS Certified Cloud Practitioner
2024
"""


# Generate TXT

txt_path = output_dir / "sample_cv.txt"

txt_path.write_text(
    cv_text,
    encoding="utf-8"
)


# Generate DOCX

docx_path = output_dir / "sample_cv.docx"

document = Document()

for line in cv_text.splitlines():
    document.add_paragraph(line)

document.save(docx_path)


# Generate PDF

pdf_path = output_dir / "sample_cv.pdf"

with pymupdf.open() as document:

    page = document.new_page()

    page.insert_text(
        (50, 50),
        cv_text,
        fontsize=11
    )

    document.save(pdf_path)


print("Sample CVs generated successfully.")
