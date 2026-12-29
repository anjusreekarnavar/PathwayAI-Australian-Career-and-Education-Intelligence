import pytest
import pymupdf

from docx import Document
from pydantic import ValidationError

from app.ingestion.document_parser import (
    parse_document
)
def test_parse_txt(tmp_path):

    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Alex Taylor knows Python.",
        encoding="utf-8"
    )

    result = parse_document(file_path)

    assert result.filename == "sample.txt"
    assert result.file_type == "txt"
    assert result.text == "Alex Taylor knows Python."
    assert result.page_count is None
def test_parse_pdf(tmp_path):

    file_path = tmp_path / "sample.pdf"

    with pymupdf.open() as document:

        page = document.new_page()

        page.insert_text(
            (50, 50),
            "Alex Taylor knows Python."
        )

        document.save(file_path)

    result = parse_document(file_path)

    assert result.filename == "sample.pdf"
    assert result.file_type == "pdf"
    assert "Alex Taylor knows Python." in result.text
    assert result.page_count == 1
def test_parse_docx(tmp_path):

    file_path = tmp_path / "sample.docx"

    document = Document()

    document.add_paragraph("Alex Taylor")
    document.add_paragraph("Skills: Python, SQL")

    document.save(file_path)

    result = parse_document(file_path)

    assert result.filename == "sample.docx"
    assert result.file_type == "docx"
    assert "Alex Taylor" in result.text
    assert "Python, SQL" in result.text
    assert result.page_count is None

def test_parse_docx_table(tmp_path):

    file_path = tmp_path / "table.docx"

    document = Document()

    table = document.add_table(rows=2, cols=2)

    table.cell(0, 0).text = "Skill"
    table.cell(0, 1).text = "Category"

    table.cell(1, 0).text = "Python"
    table.cell(1, 1).text = "Programming"

    document.save(file_path)

    result = parse_document(file_path)

    assert "Skill" in result.text
    assert "Category" in result.text
    assert "Python" in result.text
    assert "Programming" in result.text
def test_missing_file(tmp_path):

    file_path = tmp_path / "missing.pdf"

    with pytest.raises(FileNotFoundError):

        parse_document(file_path)

def test_unsupported_format(tmp_path):

    file_path = tmp_path / "sample.csv"

    file_path.write_text("name,skill")

    with pytest.raises(
        ValueError,
        match="Unsupported file format"
    ):

        parse_document(file_path)

def test_empty_document(tmp_path):

    file_path = tmp_path / "empty.txt"

    file_path.write_text("")

    with pytest.raises(ValidationError):

        parse_document(file_path)
@pytest.mark.parametrize(
    "extension",
    [".txt", ".TXT", ".Txt"]
)
def test_file_extension(tmp_path, extension):

    file_path = tmp_path / f"sample{extension}"

    file_path.write_text(
        "Python and SQL",
        encoding="utf-8"
    )

    result = parse_document(file_path)

    assert result.file_type == "txt"
    assert result.text == "Python and SQL"