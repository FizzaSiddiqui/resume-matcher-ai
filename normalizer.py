
import json
import re
from pathlib import Path


TAXONOMY_PATH = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "taxonomy.json"
)


def load_taxonomy():
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_skills(text: str) -> dict:
    if not isinstance(text, str) or not text.strip():
        return {
            "canonical_skills": [],
            "matched_aliases": {}
        }

    taxonomy = load_taxonomy()
    found = {}

    for canonical, aliases in taxonomy.items():
        for alias in aliases:
            pattern = (
                r"(?<![A-Za-z0-9_+#.])"
                + re.escape(alias)
                + r"(?![A-Za-z0-9_+#.])"
            )

            if re.search(pattern, text, re.IGNORECASE):
                found.setdefault(canonical, []).append(alias)

    matched_aliases = {
        skill: sorted(set(aliases))
        for skill, aliases in sorted(found.items())
    }

    return {
        "canonical_skills": sorted(found.keys()),
        "matched_aliases": matched_aliases
    }
