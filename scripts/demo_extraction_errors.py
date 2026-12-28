from app.ingestion.profile_extractor import (
    extract_student_profile
)

from app.schemas.student import Education

from app.core.exceptions import (
    ProfileExtractionError
)

from pydantic import ValidationError


def main():

    # Test 1: Empty CV

    try:
        extract_student_profile("")

    except ValueError as error:
        print(f"Test 1: {error}")


    # Test 2: Invalid model

    try:
        extract_student_profile(
            cv_text="Alex Taylor knows Python.",
            model="nonexistent-model"
        )

    except ProfileExtractionError as error:
        print(f"Test 2: {error}")


    # Test 3: Invalid education dates

    try:
        Education(
            qualification="Bachelor of IT",
            start_year=2024,
            end_year=2020
        )

    except ValidationError as error:
        print(f"Test 3: {error}")


if __name__ == "__main__":
    main()