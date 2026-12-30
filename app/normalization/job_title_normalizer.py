from app.normalization.skill_normalizer import (
    normalize_text
)


JOB_TITLE_ALIASES = {

    "Machine Learning Engineer": [
        "ML Engineer"
    ],

    "AI Engineer": [
        "Artificial Intelligence Engineer"
    ],

    "MLOps Engineer": [
        "ML Ops Engineer",
        "Machine Learning Operations Engineer"
    ],

    "Data Scientist": [],

    "Data Engineer": [],

    "Software Engineer": [],

    "DevOps Engineer": [
        "Dev Ops Engineer"
    ],

    "Site Reliability Engineer": [
        "SRE"
    ],

    "High Performance Computing Engineer": [
        "HPC Engineer"
    ]
}


TITLE_INDEX = {
    normalize_text(alias): canonical_name

    for canonical_name, aliases
    in JOB_TITLE_ALIASES.items()

    for alias in [canonical_name, *aliases]
}


def normalize_job_title(title: str) -> str:

    return TITLE_INDEX.get(
        normalize_text(title),
        title.strip()
    )