import json

from pathlib import Path


REPORT_DIR = Path("reports")


def main():

    reports = sorted(
        REPORT_DIR.glob("cv_extraction_*.json")
    )

    results = []

    for report_path in reports:

        report = json.loads(
            report_path.read_text(encoding="utf-8")
        )

        metrics = report["overall_metrics"]

        results.append({
            "model": report["model"],
            "samples": report["total_samples"],
            "precision": metrics["precision"],
            "recall": metrics["recall"],
            "f1_score": metrics["f1_score"],
            "latency": report["average_latency_seconds"]
        })

    results.sort(
        key=lambda item: (
            -item["f1_score"],
            item["latency"]
        )
    )

    print(
        f"{'Model':<20}"
        f"{'Samples':>8}"
        f"{'Precision':>12}"
        f"{'Recall':>10}"
        f"{'F1':>10}"
        f"{'Latency':>12}"
    )

    print("-" * 72)

    for result in results:

        print(
            f"{result['model']:<20}"
            f"{result['samples']:>8}"
            f"{result['precision']:>12.4f}"
            f"{result['recall']:>10.4f}"
            f"{result['f1_score']:>10.4f}"
            f"{result['latency']:>10.2f} s"
        )


if __name__ == "__main__":
    main()