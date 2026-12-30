from pathlib import Path

from app.ingestion.job_deduplicator import (
    JobDeduplicator
)


def main():

    job_dir = Path("data/samples/jobs")

    deduplicator = JobDeduplicator(
        threshold=0.8
    )

    for path in sorted(job_dir.glob("*.txt")):

        text = path.read_text(
            encoding="utf-8"
        )

        result = deduplicator.add(
            job_id=path.stem,
            text=text
        )

        print(
            path.stem,
            result.model_dump()
        )

    original = (
        job_dir / "JOB001.txt"
    ).read_text(encoding="utf-8")

    exact_duplicate = original.upper()

    near_duplicate = original.replace(
        "Monitor model performance",
        "Track model performance"
    )

    print("\nExact duplicate test:")

    print(
        deduplicator.add(
            "JOB006",
            exact_duplicate
        ).model_dump()
    )

    print("\nNear duplicate test:")

    print(
        deduplicator.add(
            "JOB007",
            near_duplicate
        ).model_dump()
    )

    print(
        "\nUnique advertisements:",
        len(deduplicator.documents)
    )


if __name__ == "__main__":
    main()