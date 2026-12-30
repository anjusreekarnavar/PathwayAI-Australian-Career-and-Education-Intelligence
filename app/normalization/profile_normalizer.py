from app.schemas.student import StudentProfile

from app.schemas.job import JobProfile

from app.normalization.skill_normalizer import (
    normalize_skill,
    get_skill_category
)

from app.normalization.job_title_normalizer import (
    normalize_job_title
)
def normalize_student_profile(
    profile: StudentProfile
) -> StudentProfile:

    normalized = profile.model_copy(
        deep=True
    )

    for skill in normalized.skills:

        skill.name = normalize_skill(
            skill.name
        )

        category = get_skill_category(
            skill.name
        )

        if category is not None:
            skill.category = category

    return normalized
def normalize_job_profile(
    profile: JobProfile
) -> JobProfile:

    normalized = profile.model_copy(
        deep=True
    )

    if normalized.job_title:

        normalized.job_title = normalize_job_title(
            normalized.job_title
        )

    for skill in normalized.skills:

        skill.name = normalize_skill(
            skill.name
        )

        category = get_skill_category(
            skill.name
        )

        if category is not None:
            skill.category = category

    return normalized