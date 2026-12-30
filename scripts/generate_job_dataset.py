from pathlib import Path

from app.schemas.job import JobProfile


JOB_DIR = Path("data/samples/jobs")

GROUND_TRUTH_DIR = Path(
    "data/samples/job_ground_truth"
)

DATASET = []
DATASET.append({
    "id": "JOB001",

    "advertisement": """
Machine Learning Engineer
Example AI Technologies
Brisbane, Queensland

Full-time, hybrid position.

Salary: AUD 120,000–150,000 per year plus superannuation.

Required qualifications:
Bachelor's degree in Computer Science.

Required experience:
Minimum 3 years of machine learning experience.

Required skills:
Python, PyTorch, SQL and Docker.

Desirable skills:
Kubernetes, AWS and MLflow.

Responsibilities:
- Develop machine learning models.
- Deploy inference pipelines.
- Monitor model performance.
""",

    "ground_truth": {
        "job_title": "Machine Learning Engineer",
        "company": "Example AI Technologies",
        "location": "Brisbane, Queensland",
        "employment_type": "full_time",
        "work_arrangement": "hybrid",

        "salary": {
            "minimum": 120000,
            "maximum": 150000,
            "currency": "AUD",
            "period": "year",
            "includes_superannuation": False
        },

        "education_requirements": [
            {
                "qualification": "Bachelor's degree",
                "field_of_study": "Computer Science",
                "requirement_level": "required"
            }
        ],

        "experience_requirements": [
            {
                "description": "Machine learning experience",
                "minimum_years": 3,
                "requirement_level": "required"
            }
        ],

        "skills": [
            {
                "name": skill,
                "requirement_level": "required"
            }
            for skill in [
                "Python", "PyTorch", "SQL", "Docker"
            ]
        ] + [
            {
                "name": skill,
                "requirement_level": "desirable"
            }
            for skill in [
                "Kubernetes", "AWS", "MLflow"
            ]
        ],

        "responsibilities": [
            "Develop machine learning models",
            "Deploy inference pipelines",
            "Monitor model performance"
        ]
    }
})
DATASET.append({
    "id": "JOB002",

    "advertisement": """
Data Scientist
Example Analytics
Sydney, New South Wales

Full-time, onsite position.

Salary: AUD 110,000–140,000 per year
inclusive of superannuation.

Required qualifications:
Master's degree in Statistics.

Required experience:
2–4 years of data science experience.

Required skills:
Python, R, SQL and Scikit-learn.

Desirable skills:
TensorFlow and Power BI.

Responsibilities:
- Develop predictive models.
- Perform statistical analysis.
- Communicate analytical findings.
""",

    "ground_truth": {
        "job_title": "Data Scientist",
        "company": "Example Analytics",
        "location": "Sydney, New South Wales",
        "employment_type": "full_time",
        "work_arrangement": "onsite",

        "salary": {
            "minimum": 110000,
            "maximum": 140000,
            "currency": "AUD",
            "period": "year",
            "includes_superannuation": True
        },

        "education_requirements": [
            {
                "qualification": "Master's degree",
                "field_of_study": "Statistics",
                "requirement_level": "required"
            }
        ],

        "experience_requirements": [
            {
                "description": "Data science experience",
                "minimum_years": 2,
                "maximum_years": 4,
                "requirement_level": "required"
            }
        ],

        "skills": [
            {
                "name": skill,
                "requirement_level": "required"
            }
            for skill in [
                "Python", "R", "SQL", "Scikit-learn"
            ]
        ] + [
            {
                "name": skill,
                "requirement_level": "desirable"
            }
            for skill in [
                "TensorFlow", "Power BI"
            ]
        ],

        "responsibilities": [
            "Develop predictive models",
            "Perform statistical analysis",
            "Communicate analytical findings"
        ]
    }
})
DATASET.append({
    "id": "JOB003",

    "advertisement": """
MLOps Engineer
Example Cloud Systems
Melbourne, Victoria

Full-time, remote position.

Required qualifications:
Bachelor's degree in Information Technology
or equivalent professional experience.

Required experience:
Minimum 4 years of infrastructure experience.

Required skills:
Docker, Kubernetes, Terraform, Python and AWS.

Desirable skills:
MLflow, Kubeflow and Prometheus.

Desirable certifications:
Certified Kubernetes Administrator (CKA),
issued by the Linux Foundation.

Responsibilities:
- Automate machine learning deployments.
- Maintain Kubernetes infrastructure.
- Monitor production ML systems.
""",

    "ground_truth": {
        "job_title": "MLOps Engineer",
        "company": "Example Cloud Systems",
        "location": "Melbourne, Victoria",
        "employment_type": "full_time",
        "work_arrangement": "remote",

        "education_requirements": [
            {
                "qualification": "Bachelor's degree",
                "field_of_study": "Information Technology",
                "requirement_level": "required",
                "equivalent_experience_accepted": True
            }
        ],

        "experience_requirements": [
            {
                "description": "Infrastructure experience",
                "minimum_years": 4,
                "requirement_level": "required"
            }
        ],

        "skills": [
            {
                "name": skill,
                "requirement_level": "required"
            }
            for skill in [
                "Docker", "Kubernetes",
                "Terraform", "Python", "AWS"
            ]
        ] + [
            {
                "name": skill,
                "requirement_level": "desirable"
            }
            for skill in [
                "MLflow", "Kubeflow", "Prometheus"
            ]
        ],

        "certifications": [
            {
                "name": "Certified Kubernetes Administrator (CKA)",
                "issuing_organisation": "Linux Foundation",
                "requirement_level": "desirable"
            }
        ],

        "responsibilities": [
            "Automate machine learning deployments",
            "Maintain Kubernetes infrastructure",
            "Monitor production ML systems"
        ]
    }
})
DATASET.append({
    "id": "JOB004",

    "advertisement": """
AI Engineer
Example Government Solutions
Canberra, Australian Capital Territory

Contract, hybrid position.

Rate: AUD 900–1100 per day.

Required experience:
Minimum 2 years of generative AI experience.

Required skills:
Python, LangChain, RAG and FastAPI.

Desirable skills:
LangGraph and PostgreSQL.

Additional mandatory requirements:
- Australian citizenship.
- Current NV1 security clearance.

Responsibilities:
- Develop agentic AI applications.
- Implement retrieval pipelines.
- Evaluate LLM performance.
""",

    "ground_truth": {
        "job_title": "AI Engineer",
        "company": "Example Government Solutions",
        "location": "Canberra, Australian Capital Territory",
        "employment_type": "contract",
        "work_arrangement": "hybrid",

        "salary": {
            "minimum": 900,
            "maximum": 1100,
            "currency": "AUD",
            "period": "day"
        },

        "experience_requirements": [
            {
                "description": "Generative AI experience",
                "minimum_years": 2,
                "requirement_level": "required"
            }
        ],

        "skills": [
            {
                "name": skill,
                "requirement_level": "required"
            }
            for skill in [
                "Python", "LangChain", "RAG", "FastAPI"
            ]
        ] + [
            {
                "name": skill,
                "requirement_level": "desirable"
            }
            for skill in [
                "LangGraph", "PostgreSQL"
            ]
        ],

        "other_requirements": [
            "Australian citizenship",
            "Current NV1 security clearance"
        ],

        "responsibilities": [
            "Develop agentic AI applications",
            "Implement retrieval pipelines",
            "Evaluate LLM performance"
        ]
    }
})
DATASET.append({
    "id": "JOB005",

    "advertisement": """
Software Engineer
Example Software Solutions
Perth, Western Australia

Full-time position.

Technologies:
Python, JavaScript, Git and PostgreSQL.

Relevant software development experience
is required.

Desirable skills:
Docker and React.

Responsibilities:
- Develop software applications.
- Maintain backend services.
- Participate in code reviews.
""",

    "ground_truth": {
        "job_title": "Software Engineer",
        "company": "Example Software Solutions",
        "location": "Perth, Western Australia",
        "employment_type": "full_time",

        "experience_requirements": [
            {
                "description": "Software development experience",
                "requirement_level": "required"
            }
        ],

        "skills": [
            {
                "name": skill,
                "requirement_level": "unspecified"
            }
            for skill in [
                "Python", "JavaScript", "Git", "PostgreSQL"
            ]
        ] + [
            {
                "name": skill,
                "requirement_level": "desirable"
            }
            for skill in [
                "Docker", "React"
            ]
        ],

        "responsibilities": [
            "Develop software applications",
            "Maintain backend services",
            "Participate in code reviews"
        ]
    }
})
def generate_dataset():

    JOB_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    GROUND_TRUTH_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for sample in DATASET:

        sample_id = sample["id"]

        profile = JobProfile.model_validate(
            sample["ground_truth"]
        )

        job_path = JOB_DIR / f"{sample_id}.txt"

        truth_path = (
            GROUND_TRUTH_DIR /
            f"{sample_id}.json"
        )

        job_path.write_text(
            sample["advertisement"].strip(),
            encoding="utf-8"
        )

        truth_path.write_text(
            profile.model_dump_json(indent=4),
            encoding="utf-8"
        )

        print(f"Generated {sample_id}")


if __name__ == "__main__":
    generate_dataset()