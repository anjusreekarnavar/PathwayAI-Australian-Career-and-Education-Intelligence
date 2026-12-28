from pathlib import Path

from app.schemas.student import StudentProfile


CV_DIR = Path("data/samples/cvs")

GROUND_TRUTH_DIR = Path(
    "data/samples/ground_truth"
)
DATASET = [
    {
        "id": "CV001",

        "cv": """Alex Taylor

EDUCATION
Bachelor of Computer Science
Example University, Australia
2018 - 2021

WORK EXPERIENCE
Software Developer
Example Technologies
2022-01 to 2024-12

Developed Python applications.
Managed SQL databases.

SKILLS
Python, SQL, Docker

CERTIFICATIONS
AWS Certified Cloud Practitioner
2024
""",

        "ground_truth": {
            "full_name": "Alex Taylor",

            "education": [
                {
                    "qualification": "Bachelor of Computer Science",
                    "field_of_study": "Computer Science",
                    "institution": "Example University",
                    "country": "Australia",
                    "start_year": 2018,
                    "end_year": 2021
                }
            ],

            "work_experience": [
                {
                    "job_title": "Software Developer",
                    "organisation": "Example Technologies",
                    "start_date": "2022-01",
                    "end_date": "2024-12",
                    "responsibilities": [
                        "Developed Python applications",
                        "Managed SQL databases"
                    ]
                }
            ],

            "skills": [
                {"name": "Python"},
                {"name": "SQL"},
                {"name": "Docker"}
            ],

            "certifications": [
                {
                    "name": "AWS Certified Cloud Practitioner",
                    "year": 2024
                }
            ]
        }
    }
]
DATASET.append(
    {
        "id": "CV002",

        "cv": """Priya Morgan

EDUCATION
Master of Information Technology
Example Institute
2020 - 2022

Bachelor of Computer Applications
Example College
2016 - 2019

EMPLOYMENT

Senior Software Engineer
Example Digital
2024-01 to Present
Designed REST APIs.

Software Engineer
Example Solutions
2022-01 to 2023-12
Developed backend services.

TECHNICAL SKILLS
Python, Java, FastAPI, PostgreSQL, Kubernetes
""",

        "ground_truth": {
            "full_name": "Priya Morgan",

            "education": [
                {
                    "qualification": "Master of Information Technology",
                    "field_of_study": "Information Technology",
                    "institution": "Example Institute",
                    "start_year": 2020,
                    "end_year": 2022
                },
                {
                    "qualification": "Bachelor of Computer Applications",
                    "field_of_study": "Computer Applications",
                    "institution": "Example College",
                    "start_year": 2016,
                    "end_year": 2019
                }
            ],

            "work_experience": [
                {
                    "job_title": "Senior Software Engineer",
                    "organisation": "Example Digital",
                    "start_date": "2024-01",
                    "end_date": "Present",
                    "responsibilities": [
                        "Designed REST APIs"
                    ]
                },
                {
                    "job_title": "Software Engineer",
                    "organisation": "Example Solutions",
                    "start_date": "2022-01",
                    "end_date": "2023-12",
                    "responsibilities": [
                        "Developed backend services"
                    ]
                }
            ],

            "skills": [
                {"name": "Python"},
                {"name": "Java"},
                {"name": "FastAPI"},
                {"name": "PostgreSQL"},
                {"name": "Kubernetes"}
            ]
        }
    }
)
DATASET.append(
    {
        "id": "CV003",

        "cv": """Daniel Wilson

Bachelor of Mechanical Engineering
Example Engineering College
2015 - 2019

Mechanical Engineer
Example Manufacturing
2020 to 2024

Performed engineering simulations.
Automated engineering calculations using Python.

SKILLS
MATLAB, AutoCAD, Python, Excel
""",

        "ground_truth": {
            "full_name": "Daniel Wilson",

            "education": [
                {
                    "qualification": "Bachelor of Mechanical Engineering",
                    "field_of_study": "Mechanical Engineering",
                    "institution": "Example Engineering College",
                    "start_year": 2015,
                    "end_year": 2019
                }
            ],

            "work_experience": [
                {
                    "job_title": "Mechanical Engineer",
                    "organisation": "Example Manufacturing",
                    "start_date": "2020",
                    "end_date": "2024",
                    "responsibilities": [
                        "Performed engineering simulations",
                        "Automated engineering calculations using Python"
                    ]
                }
            ],

            "skills": [
                {"name": "MATLAB"},
                {"name": "AutoCAD"},
                {"name": "Python"},
                {"name": "Excel"}
            ]
        }
    }
)
DATASET.append(
    {
        "id": "CV004",

        "cv": """Emily Chen

EDUCATION
Bachelor of Information Technology
Example University
2023 - 2026

ACADEMIC PROJECTS
Developed a web application using Python and Flask.

SKILLS
Python, Flask, HTML, CSS, Git
""",

        "ground_truth": {
            "full_name": "Emily Chen",

            "education": [
                {
                    "qualification": "Bachelor of Information Technology",
                    "field_of_study": "Information Technology",
                    "institution": "Example University",
                    "start_year": 2023,
                    "end_year": 2026
                }
            ],

            "work_experience": [],

            "skills": [
                {"name": "Python"},
                {"name": "Flask"},
                {"name": "HTML"},
                {"name": "CSS"},
                {"name": "Git"}
            ]
        }
    }
)
DATASET.append(
    {
        "id": "CV005",

        "cv": """Sam Roberts

Diploma of Information Technology

Data Analyst
Example Analytics

Created business dashboards.
Analysed customer datasets.

SKILLS
SQL, Power BI, Excel, Python
""",

        "ground_truth": {
            "full_name": "Sam Roberts",

            "education": [
                {
                    "qualification": "Diploma of Information Technology",
                    "field_of_study": "Information Technology"
                }
            ],

            "work_experience": [
                {
                    "job_title": "Data Analyst",
                    "organisation": "Example Analytics",
                    "responsibilities": [
                        "Created business dashboards",
                        "Analysed customer datasets"
                    ]
                }
            ],

            "skills": [
                {"name": "SQL"},
                {"name": "Power BI"},
                {"name": "Excel"},
                {"name": "Python"}
            ]
        }
    }
)
def generate_dataset():

    CV_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    GROUND_TRUTH_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for sample in DATASET:

        sample_id = sample["id"]

        cv_path = CV_DIR / f"{sample_id}.txt"

        truth_path = (
            GROUND_TRUTH_DIR / f"{sample_id}.json"
        )

        profile = StudentProfile.model_validate(
            sample["ground_truth"]
        )

        cv_path.write_text(
            sample["cv"].strip(),
            encoding="utf-8"
        )

        truth_path.write_text(
            profile.model_dump_json(indent=4),
            encoding="utf-8"
        )

        print(f"Generated: {sample_id}")


if __name__ == "__main__":

    generate_dataset()
