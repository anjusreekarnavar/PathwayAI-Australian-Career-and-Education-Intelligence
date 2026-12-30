import argparse

from time import perf_counter

from app.ingestion.job_extractor import (
    extract_job_from_file
)


def main(file_path: str, model: str):

    start = perf_counter()

    job = extract_job_from_file(
        file_path=file_path,
        model=model
    )

    elapsed = perf_counter() - start

    print(job.model_dump_json(indent=4))

    print(f"\nExtraction time: {elapsed:.2f} seconds")

    print("\nRequired skills:")

    for skill in job.skills:

        if skill.requirement_level == "required":

            print(f"- {skill.name}")

    print("\nDesirable skills:")

    for skill in job.skills:

        if skill.requirement_level == "desirable":

            print(f"- {skill.name}")

    print("\nUnspecified skills:")

    for skill in job.skills:

        if skill.requirement_level == "unspecified":

            print(f"- {skill.name}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Extract structured job information"
    )

    parser.add_argument(
        "--file",
        default="data/samples/jobs/JOB001.txt"
    )

    parser.add_argument(
        "--model",
        default="qwen2.5:3b"
    )

    args = parser.parse_args()

    main(
        file_path=args.file,
        model=args.model
    )