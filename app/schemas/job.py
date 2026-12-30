from typing import Literal

from pydantic import (
    BaseModel,
    Field,
    model_validator
)
class JobSkill(BaseModel):

    name: str

    category: str | None = None

    requirement_level: Literal[
        "required",
        "desirable",
        "unspecified"
    ] = "unspecified"

    evidence: str | None = None
class EducationRequirement(BaseModel):

    qualification: str

    field_of_study: str | None = None

    requirement_level: Literal[
        "required",
        "desirable",
        "unspecified"
    ] = "unspecified"

    equivalent_experience_accepted: bool | None = None
class ExperienceRequirement(BaseModel):

    description: str

    minimum_years: float | None = Field(
        default=None,
        ge=0
    )

    maximum_years: float | None = Field(
        default=None,
        ge=0
    )

    requirement_level: Literal[
        "required",
        "desirable",
        "unspecified"
    ] = "unspecified"

    @model_validator(mode="after")
    def validate_experience(self):

        if (
            self.minimum_years is not None
            and self.maximum_years is not None
            and self.maximum_years < self.minimum_years
        ):
            raise ValueError(
                "Maximum experience cannot be less "
                "than minimum experience"
            )

        return self
class SalaryRange(BaseModel):

    minimum: float | None = Field(
        default=None,
        ge=0
    )

    maximum: float | None = Field(
        default=None,
        ge=0
    )

    currency: str | None = None

    period: Literal[
        "hour",
        "day",
        "week",
        "month",
        "year",
        "unspecified"
    ] = "unspecified"

    includes_superannuation: bool | None = None

    @model_validator(mode="after")
    def validate_salary(self):

        if (
            self.minimum is not None
            and self.maximum is not None
            and self.maximum < self.minimum
        ):
            raise ValueError(
                "Maximum salary cannot be less "
                "than minimum salary"
            )

        return self
class CertificationRequirement(BaseModel):

    name: str

    issuing_organisation: str | None = None

    requirement_level: Literal[
        "required",
        "desirable",
        "unspecified"
    ] = "unspecified"
class JobProfile(BaseModel):

    job_title: str | None = None

    company: str | None = None

    location: str | None = None

    employment_type: Literal[
        "full_time",
        "part_time",
        "contract",
        "casual",
        "internship",
        "unspecified"
    ] = "unspecified"

    work_arrangement: Literal[
        "onsite",
        "hybrid",
        "remote",
        "unspecified"
    ] = "unspecified"

    salary: SalaryRange | None = None

    education_requirements: list[
        EducationRequirement
    ] = Field(default_factory=list)

    experience_requirements: list[
        ExperienceRequirement
    ] = Field(default_factory=list)

    skills: list[JobSkill] = Field(
        default_factory=list
    )

    certifications: list[
        CertificationRequirement
    ] = Field(default_factory=list)

    responsibilities: list[str] = Field(
        default_factory=list
    )

    other_requirements: list[str] = Field(
        default_factory=list
    )

    summary: str | None = None