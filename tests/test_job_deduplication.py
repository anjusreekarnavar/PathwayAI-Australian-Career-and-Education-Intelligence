import pytest

from app.ingestion.job_deduplicator import (
    generate_fingerprint,
    generate_shingles,
    jaccard_similarity,
    JobDeduplicator
)


def test_normalized_fingerprint():

    assert generate_fingerprint(
        "Python and Docker"
    ) == generate_fingerprint(
        "  PYTHON AND DOCKER  "
    )


def test_different_fingerprints():

    assert generate_fingerprint(
        "Python and Docker"
    ) != generate_fingerprint(
        "Python and Kubernetes"
    )


def test_shingles():

    assert generate_shingles(
        "Develop machine learning models",
        size=2
    ) == {
        "develop machine",
        "machine learning",
        "learning models"
    }


def test_jaccard_similarity():

    first = {"Python", "AWS", "SQL", "Docker"}

    second = {
        "Python", "AWS", "SQL", "Kubernetes"
    }

    assert jaccard_similarity(
        first,
        second
    ) == pytest.approx(0.6)


def test_exact_duplicate():

    detector = JobDeduplicator()

    detector.add(
        "JOB001",
        "Python and Docker experience required"
    )

    result = detector.add(
        "JOB002",
        "PYTHON AND DOCKER EXPERIENCE REQUIRED"
    )

    assert result.classification == "exact_duplicate"

    assert result.matched_job_id == "JOB001"

    assert len(detector.documents) == 1


def test_near_duplicate():

    detector = JobDeduplicator(
        threshold=0.5
    )

    detector.add(
        "JOB001",
        "We require Python Docker and Kubernetes experience"
    )

    result = detector.add(
        "JOB002",
        "We require Python Docker and Kubernetes skills"
    )

    assert result.classification == "near_duplicate"

    assert result.matched_job_id == "JOB001"


def test_unique_document():

    detector = JobDeduplicator()

    detector.add(
        "JOB001",
        "Python machine learning engineer"
    )

    result = detector.add(
        "JOB002",
        "JavaScript frontend web developer"
    )

    assert result.classification == "unique"

    assert len(detector.documents) == 2