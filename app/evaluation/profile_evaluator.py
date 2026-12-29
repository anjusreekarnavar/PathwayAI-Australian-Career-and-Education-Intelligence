from app.schemas.student import StudentProfile

from app.evaluation.extraction_metrics import (
    ExtractionMetrics,
    evaluate_extraction
)
def extract_evaluation_fields(
    profile: StudentProfile
) -> dict[str, list[str]]:

    return {
        "full_name": (
            [profile.full_name]
            if profile.full_name
            else []
        ),

        "education": [
            item.qualification
            for item in profile.education
        ],

        "work_experience": [
            item.job_title
            for item in profile.work_experience
        ],

        "skills": [
            item.name
            for item in profile.skills
        ],

        "certifications": [
            item.name
            for item in profile.certifications
        ]
    }
def evaluate_profile(
    expected: StudentProfile,
    predicted: StudentProfile
) -> dict[str, ExtractionMetrics]:

    expected_fields = extract_evaluation_fields(
        expected
    )

    predicted_fields = extract_evaluation_fields(
        predicted
    )

    results = {}

    for field in expected_fields:

        results[field] = evaluate_extraction(
            expected=expected_fields[field],
            predicted=predicted_fields[field]
        )

    return results
def aggregate_metrics(
    results: list[ExtractionMetrics]
) -> dict:

    tp = sum(
        result.true_positives
        for result in results
    )

    fp = sum(
        result.false_positives
        for result in results
    )

    fn = sum(
        result.false_negatives
        for result in results
    )

    precision = tp / (tp + fp) if tp + fp else 0.0

    recall = tp / (tp + fn) if tp + fn else 0.0

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    return {
        "true_positives": tp,
        "false_positives": fp,
        "false_negatives": fn,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score
    }