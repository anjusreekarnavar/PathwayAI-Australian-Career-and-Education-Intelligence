import pytest

from pydantic import ValidationError

from app.schemas.job import (
    JobProfile,
    JobSkill,
    SalaryRange,
    ExperienceRequirement
)


def test_valid_job_profile():

    job = JobProfile(
        job_title="AI Engineer",
        skills=[
            JobSkill(
                name="Python",
                requirement_level="required"
            )
        ]
    )

    assert job.job_title == "AI Engineer"

    assert job.skills[0].name == "Python"


def test_invalid_requirement_level():

    with pytest.raises(ValidationError):

        JobSkill(
            name="Python",
            requirement_level="invalid"
        )


def test_invalid_salary_range():

    with pytest.raises(ValidationError):

        SalaryRange(
            minimum=150000,
            maximum=100000
        )


def test_invalid_experience_range():

    with pytest.raises(ValidationError):

        ExperienceRequirement(
            description="ML experience",
            minimum_years=5,
            maximum_years=3
        )


def test_empty_job_profile():

    job = JobProfile()

    assert job.job_title is None

    assert job.skills == []

    assert job.salary is None


def test_job_json_roundtrip():

    job = JobProfile(
        job_title="Data Scientist"
    )

    restored = JobProfile.model_validate_json(
        job.model_dump_json()
    )

    assert restored == job