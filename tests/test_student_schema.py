import pytest

from pydantic import ValidationError

from app.schemas.student import (
    Education,
    Skill,
    StudentProfile,
    StudentPreferences
)
def test_valid_education():

    education = Education(
        qualification="Bachelor of Computer Science",
        start_year=2018,
        end_year=2021
    )

    assert education.start_year == 2018
    assert education.end_year == 2021
def test_invalid_education_dates():

    with pytest.raises(ValidationError):

        Education(
            qualification="Bachelor of IT",
            start_year=2024,
            end_year=2020
        )
def test_missing_education_information():

    education = Education(
        qualification="Diploma of IT"
    )

    assert education.institution is None
    assert education.country is None
    assert education.start_year is None
    assert education.end_year is None

def test_empty_student_profile():

    profile = StudentProfile()

    assert profile.full_name is None
    assert profile.education == []
    assert profile.work_experience == []
    assert profile.skills == []
    assert profile.certifications == []

def test_negative_budget():

    with pytest.raises(ValidationError):

        StudentPreferences(
            annual_budget_aud=-5000
        )
def test_student_skills():

    profile = StudentProfile(
        full_name="Alex Taylor",
        skills=[
            Skill(name="Python"),
            Skill(name="Docker")
        ]
    )

    assert len(profile.skills) == 2

    assert profile.skills[0].name == "Python"

    assert profile.skills[1].name == "Docker"
def test_profile_json_roundtrip():

    original_profile = StudentProfile(
        full_name="Alex Taylor",
        skills=[
            Skill(name="Python"),
            Skill(name="SQL")
        ]
    )

    json_data = original_profile.model_dump_json()

    restored_profile = StudentProfile.model_validate_json(
        json_data
    )

    assert original_profile == restored_profile