import pytest

from app.normalization.skill_normalizer import (
    normalize_skill,
    normalize_skills,
    get_skill_category
)

from app.normalization.job_title_normalizer import (
    normalize_job_title
)

from app.normalization.profile_normalizer import (
    normalize_job_profile
)

from app.schemas.job import JobProfile, JobSkill


@pytest.mark.parametrize(
    "original, expected",
    [
        ("K8s", "Kubernetes"),
        ("Postgres", "PostgreSQL"),
        ("Amazon Web Services", "AWS"),
        ("PYTHON", "Python"),
        ("sklearn", "Scikit-learn"),
        ("UnknownTechnology", "UnknownTechnology")
    ]
)
def test_skill_normalization(original, expected):

    assert normalize_skill(original) == expected


def test_distinct_programming_languages():

    assert normalize_skill("C++") != normalize_skill("C#")

    assert normalize_skill("C") != normalize_skill("C++")


def test_duplicate_skills():

    assert normalize_skills([
        "K8s",
        "Kubernetes",
        "Python",
        "PYTHON"
    ]) == [
        "Kubernetes",
        "Python"
    ]


def test_skill_category():

    assert get_skill_category("K8s") == (
        "Container Orchestration"
    )


def test_job_title():

    assert normalize_job_title("ML Engineer") == (
        "Machine Learning Engineer"
    )


def test_original_profile_preserved():

    original = JobProfile(
        job_title="ML Engineer",
        skills=[
            JobSkill(
                name="K8s",
                requirement_level="required"
            )
        ]
    )

    normalized = normalize_job_profile(original)

    assert original.skills[0].name == "K8s"

    assert normalized.skills[0].name == "Kubernetes"

    assert normalized.job_title == (
        "Machine Learning Engineer"
    )

    assert normalized.skills[0].requirement_level == (
        "required"
    )