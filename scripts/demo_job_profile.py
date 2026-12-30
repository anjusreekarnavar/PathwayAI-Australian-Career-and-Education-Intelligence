from app.schemas.job import (
    JobProfile,
    JobSkill,
    EducationRequirement,
    ExperienceRequirement,
    SalaryRange
)


def main():

    job = JobProfile(

        job_title="Machine Learning Engineer",

        company="Example AI Technologies",

        location="Brisbane, Queensland",

        employment_type="full_time",

        work_arrangement="hybrid",

        salary=SalaryRange(
            minimum=120000,
            maximum=150000,
            currency="AUD",
            period="year",
            includes_superannuation=False
        ),

        education_requirements=[
            EducationRequirement(
                qualification="Bachelor's degree",
                field_of_study="Computer Science",
                requirement_level="required"
            )
        ],

        experience_requirements=[
            ExperienceRequirement(
                description="Machine learning experience",
                minimum_years=3,
                requirement_level="required"
            )
        ],

        skills=[
            JobSkill(
                name="Python",
                category="Programming",
                requirement_level="required"
            ),

            JobSkill(
                name="PyTorch",
                category="Machine Learning",
                requirement_level="required"
            ),

            JobSkill(
                name="Docker",
                category="DevOps",
                requirement_level="required"
            ),

            JobSkill(
                name="Kubernetes",
                category="DevOps",
                requirement_level="desirable"
            ),

            JobSkill(
                name="AWS",
                category="Cloud",
                requirement_level="desirable"
            )
        ],

        responsibilities=[
            "Develop machine learning models",
            "Deploy inference pipelines",
            "Monitor model performance"
        ]
    )

    print(job.model_dump_json(indent=4))
    required_skills = [
        skill.name
        for skill in job.skills
        if skill.requirement_level == "required"
    ]

    desirable_skills = [
        skill.name
        for skill in job.skills
        if skill.requirement_level == "desirable"
    ]

    print("Required skills:", required_skills)

    print("Desirable skills:", desirable_skills)


if __name__ == "__main__":
    main()