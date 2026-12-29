from time import perf_counter

from app.ingestion.profile_extractor import (
    extract_profile_from_file
)


def main():

    file_path = "data/samples/cvs/CV001.txt"

    start_time = perf_counter()

    profile = extract_profile_from_file(
        file_path=file_path,
        model="qwen2.5:3b"
    )

    elapsed_time = perf_counter() - start_time

    print(profile.model_dump_json(indent=4))

    print(
        f"\nExtraction time: "
        f"{elapsed_time:.2f} seconds"
    )


if __name__ == "__main__":

    main()
