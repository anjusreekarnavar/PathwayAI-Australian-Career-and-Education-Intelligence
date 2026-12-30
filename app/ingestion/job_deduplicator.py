import hashlib
import re

from typing import Literal

from pydantic import BaseModel

from app.normalization.skill_normalizer import (
    normalize_text
)
def generate_fingerprint(text: str) -> str:

    normalized = normalize_text(text)

    if not normalized:
        raise ValueError("Document cannot be empty")

    return hashlib.sha256(
        normalized.encode("utf-8")
    ).hexdigest()
def jaccard_similarity(
    first: set[str],
    second: set[str]
) -> float:

    union = first | second

    if not union:
        return 0.0

    intersection = first & second

    return len(intersection) / len(union)
def generate_shingles(
    text: str,
    size: int = 3
) -> set[str]:

    if size < 1:
        raise ValueError(
            "Shingle size must be positive"
        )

    normalized = normalize_text(text)

    tokens = re.findall(
        r"[\w+#.-]+",
        normalized
    )

    if not tokens:
        return set()

    if len(tokens) < size:
        return {" ".join(tokens)}

    return {
        " ".join(tokens[i:i + size])

        for i in range(
            len(tokens) - size + 1
        )
    }
def document_similarity(
    first: str,
    second: str,
    shingle_size: int = 3
) -> float:

    first_shingles = generate_shingles(
        first,
        size=shingle_size
    )

    second_shingles = generate_shingles(
        second,
        size=shingle_size
    )

    return jaccard_similarity(
        first_shingles,
        second_shingles
    )
class DuplicateResult(BaseModel):

    classification: Literal[
        "exact_duplicate",
        "near_duplicate",
        "unique"
    ]

    similarity: float

    matched_job_id: str | None = None
class JobDeduplicator:

    def __init__(
        self,
        threshold: float = 0.8
    ):

        if not 0 < threshold <= 1:
            raise ValueError(
                "Threshold must be between 0 and 1"
            )

        self.threshold = threshold

        self.fingerprints: dict[str, str] = {}

        self.documents: dict[str, str] = {}


    def check(self, text: str) -> DuplicateResult:

        fingerprint = generate_fingerprint(text)

        if fingerprint in self.fingerprints:

            return DuplicateResult(
                classification="exact_duplicate",
                similarity=1.0,
                matched_job_id=self.fingerprints[
                    fingerprint
                ]
            )

        best_similarity = 0.0

        best_job_id = None

        for job_id, existing_text in self.documents.items():

            similarity = document_similarity(
                text,
                existing_text
            )

            if similarity > best_similarity:

                best_similarity = similarity

                best_job_id = job_id

        if best_similarity >= self.threshold:

            return DuplicateResult(
                classification="near_duplicate",
                similarity=best_similarity,
                matched_job_id=best_job_id
            )

        return DuplicateResult(
            classification="unique",
            similarity=best_similarity,
            matched_job_id=best_job_id
        )


    def add(
        self,
        job_id: str,
        text: str
    ) -> DuplicateResult:

        if job_id in self.documents:
            raise ValueError(
                f"Job ID already exists: {job_id}"
            )

        result = self.check(text)

        if result.classification == "unique":

            fingerprint = generate_fingerprint(text)

            self.fingerprints[fingerprint] = job_id

            self.documents[job_id] = text

        return result