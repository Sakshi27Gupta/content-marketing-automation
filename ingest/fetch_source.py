"""Deterministic source ingestion: detect type, normalize to markdown, and
write a batch manifest grouping every source given in one `ingest` run.

No LLM calls happen anywhere in this file — see CLAUDE.md's "ingestion stays
deterministic" rule and docs/PLAN.md Module 1. Judgment about *what to do*
with ingested content lives in Module 2's `identify_opportunities` skill,
not here.

Built incrementally across Module 1's tasks: type detection and slugging
first (this version), then content normalization, then the file/manifest
writers.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from urllib.parse import urlparse

_SLUG_RE = re.compile(r"[^a-z0-9]+")


def detect_source_type(source: str) -> str:
    """Return "url", "pdf", or "text" for a raw --source string.

    Checked in order, first match wins (docs/PLAN.md Module 1):
    1. starts with http:// or https://             -> "url"
    2. a path to a file that exists, ending .pdf    -> "pdf"
    3. a path to a file that exists (anything else) -> "text"
    4. anything else                                -> "text" (inline content)
    """
    if source.startswith("http://") or source.startswith("https://"):
        return "url"
    path = Path(source)
    if path.is_file():
        if path.suffix.lower() == ".pdf":
            return "pdf"
        return "text"
    return "text"


def slugify(text: str, max_length: int = 60) -> str:
    """Lowercase, hyphenate, and truncate text into a filesystem-safe slug."""
    text = text.strip().lower()
    text = _SLUG_RE.sub("-", text).strip("-")
    if not text:
        text = "source"
    return text[:max_length].rstrip("-")


def slug_for_source(source: str, source_type: str) -> str:
    """Derive a human-readable slug for a source, before de-duplication."""
    if source_type == "url":
        parsed = urlparse(source)
        segment = parsed.path.rstrip("/").rsplit("/", 1)[-1] or parsed.netloc
        return slugify(segment)
    if source_type in ("pdf", "text") and Path(source).is_file():
        return slugify(Path(source).stem)
    words = " ".join(source.split()[:8])
    slug = slugify(words)
    if slug == "source":
        digest = hashlib.sha1(source.encode("utf-8")).hexdigest()[:8]
        return f"inline-{digest}"
    return slug
