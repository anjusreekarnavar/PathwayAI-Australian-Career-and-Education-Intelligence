from app.schemas.student import (
    StudentProfile,
    Education,
    WorkExperience,
    Skill,
    StudentPreferences,
    StudentContext
)


profile = StudentProfile(
    full_name="Alex Taylor",

    education=[
        Education(
            qualification="Bachelor's degree",
            field_of_study="Computer Science",
            institution="Example University",
            country="Australia",
            start_year=2018,
            end_year=2021
        )
    ],

    work_experience=[
        WorkExperience(
            job_title="Software Developer",
            organisation="Example Technologies",
            start_date="2022-01",
            end_date="2024-12",
            responsibilities=[
                "Developed Python applications",
                "Managed SQL databases"
            ]
        )
    ],

    skills=[
        Skill(name="Python", category="Programming"),
        Skill(name="SQL", category="Database"),
        Skill(name="Docker", category="DevOps")
    ]
)


preferences = StudentPreferences(
    career_interests=["Machine Learning Engineer"],
    preferred_locations=["Brisbane", "Sydney"],
    annual_budget_aud=30000,
    preferred_study_mode="Full-time"
)


student = StudentContext(
    profile=profile,
    preferences=preferences
)


print(student.model_dump_json(indent=4))
