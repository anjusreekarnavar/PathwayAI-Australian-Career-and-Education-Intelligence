import unicodedata

from app.normalization.skill_taxonomy import (
    SKILL_TAXONOMY
)


def normalize_text(value: str) -> str:

    value = unicodedata.normalize(
        "NFKC",
        value
    )

    return " ".join(
        value.casefold().split()
    )
def build_alias_index() -> dict[str, str]:

    alias_index = {}

    for canonical_name, metadata in SKILL_TAXONOMY.items():

        names = [
            canonical_name,
            *metadata["aliases"]
        ]

        for name in names:

            key = normalize_text(name)

            if (
                key in alias_index
                and alias_index[key] != canonical_name
            ):
                raise ValueError(
                    f"Conflicting skill alias: {name}"
                )

            alias_index[key] = canonical_name

    return alias_index


ALIAS_INDEX = build_alias_index()

def normalize_skill(skill: str) -> str:

    key = normalize_text(skill)

    return ALIAS_INDEX.get(
        key,
        skill.strip()
    )
def get_skill_category(
    skill: str
) -> str | None:

    canonical_name = normalize_skill(skill)

    metadata = SKILL_TAXONOMY.get(
        canonical_name
    )

    if metadata is None:
        return None

    return metadata["category"]
def get_skill_id(skill: str) -> str:

    canonical_name = normalize_skill(skill)

    return normalize_text(canonical_name)
def normalize_skills(
    skills: list[str]
) -> list[str]:

    normalized = {}

    for skill in skills:

        if not skill.strip():
            continue

        canonical_name = normalize_skill(skill)

        skill_id = get_skill_id(canonical_name)

        normalized.setdefault(
            skill_id,
            canonical_name
        )

    return list(normalized.values())