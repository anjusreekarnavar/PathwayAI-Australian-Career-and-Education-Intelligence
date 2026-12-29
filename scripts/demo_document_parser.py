from pathlib import Path

from app.ingestion.document_parser import parse_document


sample_dir = Path("data/samples")

for extension in ["txt", "docx", "pdf"]:

    file_path = sample_dir / f"sample_cv.{extension}"

    document = parse_document(file_path)

    print("=" * 60)

    print(document.model_dump_json(indent=4))
