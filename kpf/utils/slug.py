from __future__ import annotations

import re


def slugify(value: str, max_length: int = 48) -> str:
    """Convert arbitrary text into a clean kebab-case filesystem slug."""
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not cleaned:
        return "run"
    return cleaned[:max_length].rstrip("-")
