from app.normalization.skill_normalizer import (
    normalize_skill,
    normalize_skills,
    get_skill_category,
    get_skill_id
)

from app.normalization.job_title_normalizer import (
    normalize_job_title
)


def main():

    skills = [
        "K8s",
        "Kubernetes",
        "Amazon Web Services",
        "Postgres",
        "PYTHON",
        "Python3",
        "sklearn",
        "C++",
        "C#",
        "UnknownTechnology"
    ]

    for skill in skills:

        print(
            f"{skill:<25} "
            f"{normalize_skill(skill):<20} "
            f"{str(get_skill_category(skill)):<25} "
            f"{get_skill_id(skill)}"
        )

    print("\nUnique normalised skills:")

    print(normalize_skills(skills))

    print("\nNormalised job titles:")

    titles = [
        "ML Engineer",
        "SRE",
        "HPC Engineer",
        "ML Ops Engineer"
    ]

    for title in titles:

        print(
            f"{title} -> "
            f"{normalize_job_title(title)}"
        )
        student_skills = [
        "K8s",
        "Postgres",
        "Amazon Web Services",
        "Python"
    ]

    required_skills = [
        "Kubernetes",
        "PostgreSQL",
        "AWS",
        "Python"
    ]

    before = (
        set(student_skills)
        & set(required_skills)
    )

    after = (
        set(normalize_skills(student_skills))
        & set(normalize_skills(required_skills))
    )

    print("\nBefore normalisation:", before)

    print("After normalisation:", after)

    print(
        "Before coverage:",
        len(before) / len(required_skills)
    )

    print(
        "After coverage:",
        len(after) / len(required_skills)
    )


if __name__ == "__main__":
    main()