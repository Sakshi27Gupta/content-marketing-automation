"""Deterministic source ingestion: detect type, normalize to markdown, and
write a batch manifest grouping every source given in one `ingest` run.

No LLM calls happen anywhere in this file — see CLAUDE.md's "ingestion stays
deterministic" rule and docs/PLAN.md Module 1. Judgment about *what to do*
with ingested content lives in Module 2's `identify_opportunities` skill,
not here.

Built incrementally across Module 1's tasks: type detection and slugging
first, then content normalization (this version), then the file/manifest
writers.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify
from pypdf import PdfReader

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


def extract_pdf_text(path: str) -> str:
    """Extract text from a local PDF, page by page, joined with blank lines.

    Raises ValueError if no extractable text is found (e.g. a scanned or
    image-only PDF) instead of silently returning an empty string.
    """
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n\n".join(p.strip() for p in pages if p.strip())
    if not text.strip():
        raise ValueError(
            f"No extractable text found in PDF: {path} "
            "(it may be a scanned/image-only PDF)"
        )
    return text


def html_to_markdown(html: str) -> str:
    """Convert raw HTML to markdown, keeping only the main content."""
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        tag.decompose()
    main = soup.find("main") or soup.find("article") or soup.body or soup
    return markdownify(str(main), heading_style="ATX").strip()


def fetch_url(url: str) -> str:
    """Fetch a URL over HTTP(S) and return its content converted to markdown."""
    response = requests.get(
        url, timeout=30, headers={"User-Agent": "content-automation-ingest/0.1"}
    )
    response.raise_for_status()
    return html_to_markdown(response.text)


def normalize_source(source: str) -> tuple[str, str]:
    """Detect a source's type and return (source_type, normalized_markdown)."""
    source_type = detect_source_type(source)
    if source_type == "url":
        content = fetch_url(source)
    elif source_type == "pdf":
        content = extract_pdf_text(source)
    else:
        path = Path(source)
        content = path.read_text(encoding="utf-8") if path.is_file() else source
    return source_type, content
