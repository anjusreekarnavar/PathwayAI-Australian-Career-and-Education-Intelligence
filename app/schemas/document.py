from typing import Literal

from pydantic import BaseModel, Field


class ParsedDocument(BaseModel):
    filename: str

    file_type: Literal["pdf", "docx", "txt"]

    text: str = Field(min_length=1)

    page_count: int | None = Field(
        default=None,
        ge=1
    )
