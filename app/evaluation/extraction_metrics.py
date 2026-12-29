from pydantic import BaseModel


class ExtractionMetrics(BaseModel):

    true_positives: int
    false_positives: int
    false_negatives: int

    precision: float
    recall: float
    f1_score: float

    matched: list[str]
    unexpected: list[str]
    missing: list[str]
def normalize_value(value: str) -> str:

    return " ".join(value.casefold().split())
def evaluate_extraction(
    expected: list[str],
    predicted: list[str]
) -> ExtractionMetrics:

    expected_set = {
        normalize_value(value)
        for value in expected
        if value.strip()
    }

    predicted_set = {
        normalize_value(value)
        for value in predicted
        if value.strip()
    }

    matched = expected_set & predicted_set

    unexpected = predicted_set - expected_set

    missing = expected_set - predicted_set

    tp = len(matched)
    fp = len(unexpected)
    fn = len(missing)

    precision = (
        tp / (tp + fp)
        if tp + fp > 0
        else 0.0
    )

    recall = (
        tp / (tp + fn)
        if tp + fn > 0
        else 0.0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0
        else 0.0
    )

    return ExtractionMetrics(
        true_positives=tp,
        false_positives=fp,
        false_negatives=fn,
        precision=precision,
        recall=recall,
        f1_score=f1_score,
        matched=sorted(matched),
        unexpected=sorted(unexpected),
        missing=sorted(missing)
    )
expected_set = {"python", "sql", "docker", "git"}

predicted_set = {
    "python", "sql", "docker", "kubernetes"
}