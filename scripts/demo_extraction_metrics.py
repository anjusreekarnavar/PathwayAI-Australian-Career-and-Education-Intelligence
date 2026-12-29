from app.evaluation.extraction_metrics import (
    evaluate_extraction
)


def main():

    expected = [
        "Python",
        "SQL",
        "Docker",
        "Git"
    ]

    predicted = [
        "python",
        "SQL",
        "Docker",
        "Kubernetes"
    ]

    metrics = evaluate_extraction(
        expected=expected,
        predicted=predicted
    )

    print(metrics.model_dump_json(indent=4))


if __name__ == "__main__":
    main()