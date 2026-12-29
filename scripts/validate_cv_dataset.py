from pathlib import Path

from app.schemas.student import StudentProfile

from app.ingestion.document_parser import (
    parse_document
)


def validate_dataset():

    cv_dir = Path("data/samples/cvs")

    truth_dir = Path(
        "data/samples/ground_truth"
    )

    cv_ids = {
        path.stem
        for path in cv_dir.glob("*.txt")
    }

    truth_ids = {
        path.stem
        for path in truth_dir.glob("*.json")
    }

    if not cv_ids:
        raise ValueError("Dataset is empty")

    if cv_ids != truth_ids:
        raise ValueError(
            "CV and ground-truth IDs do not match"
        )

    for sample_id in sorted(cv_ids):

        cv_path = cv_dir / f"{sample_id}.txt"

        truth_path = truth_dir / f"{sample_id}.json"

        document = parse_document(cv_path)

        profile = StudentProfile.model_validate_json(
            truth_path.read_text(encoding="utf-8")
        )

        print(
            f"{sample_id}: "
            f"{profile.full_name} | "
            f"Education: {len(profile.education)} | "
            f"Jobs: {len(profile.work_experience)} | "
            f"Skills: {len(profile.skills)}"
        )

    print(f"\nValidated {len(cv_ids)} samples")


if __name__ == "__main__":

    validate_dataset()
