import json

from app.schemas.job import JobProfile

from app.evaluation.extraction_metrics import (
    ExtractionMetrics,
    evaluate_extraction
)
def optional_value(
    value: str | None
) -> list[str]:

    return [value] if value else []
def extract_salary_fields(
    profile: JobProfile
) -> list[str]:

    if profile.salary is None:
        return []

    fields = []

    for key, value in profile.salary.model_dump().items():

        if value is None:
            continue

        if value == "unspecified":
            continue

        fields.append(f"{key}:{value}")

    return fields
def extract_job_evaluation_fields(
    profile: JobProfile
) -> dict[str, list[str]]:

    return {

        "job_title": optional_value(
            profile.job_title
        ),

        "company": optional_value(
            profile.company
        ),

        "location": optional_value(
            profile.location
        ),

        "employment_type": [
            profile.employment_type
        ],

        "work_arrangement": [
            profile.work_arrangement
        ],

        "skills": [
            skill.name
            for skill in profile.skills
        ],

        "skill_requirements": [
            f"{skill.name}|{skill.requirement_level}"
            for skill in profile.skills
        ],

        "education": [
            json.dumps([
                item.qualification,
                item.field_of_study,
                item.requirement_level,
                item.equivalent_experience_accepted
            ])
            for item in profile.education_requirements
        ],

        "experience": [
            json.dumps([
                item.description,
                item.minimum_years,
                item.maximum_years,
                item.requirement_level
            ])
            for item in profile.experience_requirements
        ],

        "certifications": [
            json.dumps([
                item.name,
                item.issuing_organisation,
                item.requirement_level
            ])
            for item in profile.certifications
        ],

        "salary": extract_salary_fields(profile),

        "other_requirements": profile.other_requirements,

        "responsibilities": profile.responsibilities
    }
def evaluate_job_profile(
    expected: JobProfile,
    predicted: JobProfile
) -> dict[str, ExtractionMetrics]:

    expected_fields = extract_job_evaluation_fields(
        expected
    )

    predicted_fields = extract_job_evaluation_fields(
        predicted
    )

    results = {}

    for field in expected_fields:

        results[field] = evaluate_extraction(
            expected=expected_fields[field],
            predicted=predicted_fields[field]
        )

    return results