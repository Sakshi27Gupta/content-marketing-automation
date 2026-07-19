"""Shared text-transformation helpers.

slugify_heading() is the one slugify implementation in this codebase.
Every place that turns an opportunity's '## Opportunity: <title>' heading
into an anchor imports this exact function — Module 3's generate.py below,
and later Module 4 when it recomputes an anchor to match against — so the
same input always produces the same output.
"""

import re


def slugify_heading(title: str) -> str:
    """Lowercase, strip characters outside [a-z0-9\\s-], collapse
    whitespace runs to a single '-', and strip leading/trailing '-'.
    """
    slug = title.strip().lower()
    slug = re.sub(r"[^a-z0-9\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug).strip("-")
    return slug
