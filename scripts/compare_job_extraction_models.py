import json

from pathlib import Path


def main():

    reports = sorted(
        Path("reports").glob(
            "job_extraction_*.json"
        )
    )

    results = []

    for path in reports:

        report = json.loads(
            path.read_text(encoding="utf-8")
        )

        results.append({

            "model": report["model"],

            "overall_f1": (
                report["overall_metrics"]["f1_score"]
            ),

            "skill_f1": (
                report["field_metrics"]
                ["skills"]["f1_score"]
            ),

            "requirement_f1": (
                report["field_metrics"]
                ["skill_requirements"]["f1_score"]
            ),

            "salary_f1": (
                report["field_metrics"]
                ["salary"]["f1_score"]
            ),

            "latency": (
                report["average_latency_seconds"]
            )
        })

    results.sort(
        key=lambda item: (
            -item["overall_f1"],
            item["latency"]
        )
    )

    print(
        f"{'Model':<20}"
        f"{'Overall F1':>12}"
        f"{'Skill F1':>12}"
        f"{'Req. F1':>12}"
        f"{'Salary F1':>12}"
        f"{'Latency':>12}"
    )

    for result in results:

        print(
            f"{result['model']:<20}"
            f"{result['overall_f1']:>12.4f}"
            f"{result['skill_f1']:>12.4f}"
            f"{result['requirement_f1']:>12.4f}"
            f"{result['salary_f1']:>12.4f}"
            f"{result['latency']:>10.2f}s"
        )


if __name__ == "__main__":
    main()