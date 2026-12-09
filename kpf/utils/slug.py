from __future__ import annotations

import re


def slugify(value: str, max_length: int = 48) -> str:
    """Convert arbitrary text into a clean kebab-case slug trimmed at word boundaries."""
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not cleaned:
        return "run"
    if len(cleaned) <= max_length:
        return cleaned
    truncated = cleaned[:max_length]
    if "-" in truncated and cleaned[max_length : max_length + 1] != "-":
        head = truncated.rsplit("-", 1)[0]
        if head:
            return head
    return truncated.rstrip("-")
