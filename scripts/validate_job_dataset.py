from pathlib import Path

from app.schemas.job import JobProfile

from app.ingestion.document_parser import (
    parse_document
)


JOB_DIR = Path("data/samples/jobs")

GROUND_TRUTH_DIR = Path(
    "data/samples/job_ground_truth"
)


def main():

    job_files = sorted(JOB_DIR.glob("*.txt"))

    job_ids = {
        path.stem for path in job_files
    }

    truth_ids = {
        path.stem
        for path in GROUND_TRUTH_DIR.glob("*.json")
    }

    if not job_ids:
        raise ValueError("Job dataset is empty")

    if job_ids != truth_ids:
        raise ValueError(
            "Job advertisements and ground truth "
            "do not match"
        )

    total_skills = 0

    for job_path in job_files:

        document = parse_document(job_path)

        truth_path = (
            GROUND_TRUTH_DIR /
            f"{job_path.stem}.json"
        )

        profile = JobProfile.model_validate_json(
            truth_path.read_text(encoding="utf-8")
        )

        total_skills += len(profile.skills)

        print(
            f"{job_path.stem}: "
            f"{profile.job_title} | "
            f"Skills: {len(profile.skills)} | "
            f"Characters: {len(document.text)}"
        )

    print(f"\nTotal jobs: {len(job_files)}")

    print(f"Total skill requirements: {total_skills}")


if __name__ == "__main__":
    main()