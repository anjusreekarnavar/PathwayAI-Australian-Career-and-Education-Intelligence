from pydantic import BaseModel, Field, model_validator


class Education(BaseModel):
    qualification: str
    field_of_study: str | None = None
    institution: str | None = None
    country: str | None = None
    start_year: int | None = None
    end_year: int | None = None
    @model_validator(mode="after")
    def validate_years(self):

        if (
        self.start_year is not None
        and self.end_year is not None
        and self.end_year < self.start_year
        ):

            raise ValueError(
            "End year cannot be earlier than start year"
        )

        return self


class WorkExperience(BaseModel):
    job_title: str
    organisation: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    responsibilities: list[str] = Field(default_factory=list)


class Skill(BaseModel):
    name: str
    category: str | None = None
    evidence: str | None = None


class Certification(BaseModel):
    name: str
    issuing_organisation: str | None = None
    year: int | None = None


class StudentProfile(BaseModel):
    full_name: str | None = None

    education: list[Education] = Field(
        default_factory=list
    )

    work_experience: list[WorkExperience] = Field(
        default_factory=list
    )

    skills: list[Skill] = Field(
        default_factory=list
    )

    certifications: list[Certification] = Field(
        default_factory=list
    )


class StudentPreferences(BaseModel):
    career_interests: list[str] = Field(
        default_factory=list
    )

    preferred_locations: list[str] = Field(
        default_factory=list
    )

    annual_budget_aud: float | None = Field(
        default=None,
        ge=0
    )

    preferred_study_mode: str | None = None


class StudentContext(BaseModel):
    profile: StudentProfile

    preferences: StudentPreferences = Field(
        default_factory=StudentPreferences
    )
