from pathlib import Path

import pymupdf
from docx import Document

from app.schemas.document import ParsedDocument

# pdf doccumnet parsing
def parse_pdf(file_path: Path) -> ParsedDocument:

    with pymupdf.open(file_path) as document:

        pages = [
            page.get_text(sort=True)
            for page in document
        ]

        page_count = len(document)

    text = "\n\n".join(pages).strip()

    return ParsedDocument(
        filename=file_path.name,
        file_type="pdf",
        text=text,
        page_count=page_count
    )
# parse doc file
def parse_docx(file_path: Path) -> ParsedDocument:

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    for table in document.tables:

        for row in table.rows:

            cells = [
                cell.text.strip()
                for cell in row.cells
            ]

            paragraphs.append(" | ".join(cells))

    text = "\n\n".join(paragraphs).strip()

    return ParsedDocument(
        filename=file_path.name,
        file_type="docx",
        text=text
    )

# txt parsing
def parse_txt(file_path: Path) -> ParsedDocument:

    text = file_path.read_text(
        encoding="utf-8"
    ).strip()

    return ParsedDocument(
        filename=file_path.name,
        file_type="txt",
        text=text
    )

def parse_document(
    file_path: str | Path
) -> ParsedDocument:

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return parse_pdf(file_path)

    elif extension == ".docx":
        return parse_docx(file_path)

    elif extension == ".txt":
        return parse_txt(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )
