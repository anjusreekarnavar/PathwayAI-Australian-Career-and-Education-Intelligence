import pytest

from app.evaluation.extraction_metrics import (
    evaluate_extraction
)


@pytest.mark.parametrize(
    "expected,predicted,precision,recall,f1",
    [
        (
            ["Python", "SQL"],
            ["Python", "SQL"],
            1.0, 1.0, 1.0
        ),
        (
            ["Python", "SQL"],
            ["Python"],
            1.0, 0.5, 2 / 3
        ),
        (
            ["Python"],
            ["Python", "SQL"],
            0.5, 1.0, 2 / 3
        ),
        (
            ["Python"],
            ["Java"],
            0.0, 0.0, 0.0
        ),
        (
            [],
            [],
            0.0, 0.0, 0.0
        ),
        (
            ["Python"],
            [" PYTHON ", "python"],
            1.0, 1.0, 1.0
        )
    ]
)
def test_extraction_metrics(
    expected,
    predicted,
    precision,
    recall,
    f1
):

    result = evaluate_extraction(
        expected,
        predicted
    )

    assert result.precision == pytest.approx(precision)
    assert result.recall == pytest.approx(recall)
    assert result.f1_score == pytest.approx(f1)