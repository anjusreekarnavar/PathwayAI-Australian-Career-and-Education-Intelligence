import json

from pathlib import Path
from time import perf_counter
from collections import defaultdict

from app.schemas.student import StudentProfile

from app.ingestion.profile_extractor import (
    extract_profile_from_file
)

from app.evaluation.profile_evaluator import (
    evaluate_profile,
    aggregate_metrics
)


CV_DIR = Path("data/samples/cvs")

GROUND_TRUTH_DIR = Path(
    "data/samples/ground_truth"
)

REPORT_DIR = Path("reports")

MODEL = "qwen2.5:3b"
def main():

    cv_files = sorted(CV_DIR.glob("*.txt"))

    if not cv_files:
        raise ValueError("No CV files found")

    sample_results = []

    field_results = defaultdict(list)

    latencies = []

    for cv_path in cv_files:

        print(f"Evaluating {cv_path.name}")

        truth_path = (
            GROUND_TRUTH_DIR /
            f"{cv_path.stem}.json"
        )

        expected = StudentProfile.model_validate_json(
            truth_path.read_text(encoding="utf-8")
        )

        start = perf_counter()

        predicted = extract_profile_from_file(
            file_path=cv_path,
            model=MODEL
        )

        latency = perf_counter() - start

        latencies.append(latency)

        metrics = evaluate_profile(
            expected=expected,
            predicted=predicted
        )

        for field, result in metrics.items():

            field_results[field].append(result)

        sample_results.append({
            "sample_id": cv_path.stem,
            "latency_seconds": latency,
            "expected": expected.model_dump(),
            "predicted": predicted.model_dump(),
            "metrics": {
                field: result.model_dump()
                for field, result in metrics.items()
            }
        })

        print(f"Completed in {latency:.2f} seconds")
        field_summary = {
        field: aggregate_metrics(results)
        for field, results in field_results.items()
    }

    all_results = [
        result
        for results in field_results.values()
        for result in results
    ]

    overall_metrics = aggregate_metrics(
        all_results
    )

    average_latency = (
        sum(latencies) / len(latencies)
    )
    report = {
        "model": MODEL,
        "total_samples": len(sample_results),
        "average_latency_seconds": average_latency,
        "overall_metrics": overall_metrics,
        "field_metrics": field_summary,
        "samples": sample_results
    }

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = (
        REPORT_DIR / "cv_extraction_report.json"
    )

    report_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("\nEvaluation Summary")

    print(json.dumps({
        "model": MODEL,
        "total_samples": len(sample_results),
        "average_latency_seconds": average_latency,
        "overall_metrics": overall_metrics,
        "field_metrics": field_summary
    }, indent=4))

    print(f"\nReport saved to: {report_path}")

if __name__ == "__main__":
    main()