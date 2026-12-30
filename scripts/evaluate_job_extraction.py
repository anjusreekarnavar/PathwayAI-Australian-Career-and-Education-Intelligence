import argparse
import json

from pathlib import Path
from time import perf_counter
from collections import defaultdict

from app.schemas.job import JobProfile

from app.ingestion.job_extractor import (
    extract_job_from_file
)

from app.evaluation.job_evaluator import (
    evaluate_job_profile
)

from app.evaluation.profile_evaluator import (
    aggregate_metrics
)


JOB_DIR = Path("data/samples/jobs")

GROUND_TRUTH_DIR = Path(
    "data/samples/job_ground_truth"
)

REPORT_DIR = Path("reports")
def main(model: str):

    job_files = sorted(JOB_DIR.glob("*.txt"))

    if not job_files:
        raise ValueError("Job dataset is empty")

    sample_results = []

    field_results = defaultdict(list)

    latencies = []

    for job_path in job_files:

        sample_id = job_path.stem

        print(f"Evaluating {sample_id}...")

        truth_path = (
            GROUND_TRUTH_DIR /
            f"{sample_id}.json"
        )

        expected = JobProfile.model_validate_json(
            truth_path.read_text(encoding="utf-8")
        )

        start = perf_counter()

        predicted = extract_job_from_file(
            file_path=job_path,
            model=model
        )

        latency = perf_counter() - start

        latencies.append(latency)

        metrics = evaluate_job_profile(
            expected=expected,
            predicted=predicted
        )

        for field, result in metrics.items():

            field_results[field].append(result)

        sample_results.append({
            "sample_id": sample_id,

            "latency_seconds": latency,

            "expected": expected.model_dump(),

            "predicted": predicted.model_dump(),

            "metrics": {
                field: result.model_dump()
                for field, result in metrics.items()
            }
        })

        print(f"Completed in {latency:.2f}s")
        aggregated_fields = {
        field: aggregate_metrics(results)

        for field, results in field_results.items()
    }

    all_metrics = [
        result

        for results in field_results.values()

        for result in results
    ]

    overall_metrics = aggregate_metrics(
        all_metrics
    )

    average_latency = (
        sum(latencies) / len(latencies)
    )
    report = {

        "model": model,

        "total_samples": len(job_files),

        "average_latency_seconds": average_latency,

        "overall_metrics": overall_metrics,

        "field_metrics": aggregated_fields,

        "samples": sample_results
    }

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    safe_model_name = (
        model.replace(":", "_")
        .replace("/", "_")
    )

    report_path = (
        REPORT_DIR /
        f"job_extraction_{safe_model_name}.json"
    )

    report_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )
    print("\nJob Extraction Benchmark")

    print(f"Model: {model}")

    print(f"Samples: {len(job_files)}")

    print(f"Average latency: {average_latency:.2f}s")

    print()

    print(
        f"{'Field':<25}"
        f"{'TP':>6}"
        f"{'FP':>6}"
        f"{'FN':>6}"
        f"{'Precision':>12}"
        f"{'Recall':>10}"
        f"{'F1':>10}"
    )

    for field, result in aggregated_fields.items():

        print(
            f"{field:<25}"
            f"{result['true_positives']:>6}"
            f"{result['false_positives']:>6}"
            f"{result['false_negatives']:>6}"
            f"{result['precision']:>12.4f}"
            f"{result['recall']:>10.4f}"
            f"{result['f1_score']:>10.4f}"
        )

    print("\nOverall metrics:")

    print(json.dumps(overall_metrics, indent=4))

    print(f"\nReport saved to: {report_path}")
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--model",
        default="qwen2.5:3b"
    )

    args = parser.parse_args()

    main(model=args.model)