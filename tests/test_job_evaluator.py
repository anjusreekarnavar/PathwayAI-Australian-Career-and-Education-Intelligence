import pytest

from app.schemas.job import (
    JobProfile,
    JobSkill,
    SalaryRange
)

from app.evaluation.job_evaluator import (
    evaluate_job_profile
)


def test_perfect_skill_extraction():

    profile = JobProfile(
        skills=[
            JobSkill(
                name="Python",
                requirement_level="required"
            )
        ]
    )

    results = evaluate_job_profile(
        profile,
        profile
    )

    assert results["skills"].f1_score == 1.0

    assert results["skill_requirements"].f1_score == 1.0


def test_incorrect_requirement_level():

    expected = JobProfile(
        skills=[
            JobSkill(
                name="Kubernetes",
                requirement_level="desirable"
            )
        ]
    )

    predicted = JobProfile(
        skills=[
            JobSkill(
                name="Kubernetes",
                requirement_level="required"
            )
        ]
    )

    results = evaluate_job_profile(
        expected,
        predicted
    )

    assert results["skills"].f1_score == 1.0

    assert results["skill_requirements"].f1_score == 0.0

    assert results["skill_requirements"].false_positives == 1

    assert results["skill_requirements"].false_negatives == 1


def test_incorrect_salary():

    expected = JobProfile(
        salary=SalaryRange(
            minimum=120000,
            maximum=150000
        )
    )

    predicted = JobProfile(
        salary=SalaryRange(
            minimum=120000,
            maximum=160000
        )
    )

    results = evaluate_job_profile(
        expected,
        predicted
    )

    assert results["salary"].true_positives == 1

    assert results["salary"].false_positives == 1

    assert results["salary"].false_negatives == 1

    assert results["salary"].f1_score == pytest.approx(0.5)


def test_unsupported_salary_extraction():

    expected = JobProfile()

    predicted = JobProfile(
        salary=SalaryRange(
            minimum=100000,
            currency="AUD"
        )
    )

    results = evaluate_job_profile(
        expected,
        predicted
    )

    assert results["salary"].true_positives == 0

    assert results["salary"].false_positives == 2


def test_missing_skill():

    expected = JobProfile(
        skills=[
            JobSkill(name="Python"),
            JobSkill(name="Docker")
        ]
    )

    predicted = JobProfile(
        skills=[
            JobSkill(name="Python")
        ]
    )

    results = evaluate_job_profile(
        expected,
        predicted
    )

    assert results["skills"].precision == 1.0

    assert results["skills"].recall == 0.5

    assert results["skills"].f1_score == pytest.approx(
        2 / 3
    )