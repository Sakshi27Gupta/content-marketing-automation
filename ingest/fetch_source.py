"""Deterministic source ingestion: detect type, normalize to markdown, and
write a batch manifest grouping every source given in one `ingest` run.

No LLM calls happen anywhere in this file — see CLAUDE.md's "ingestion stays
deterministic" rule and docs/PLAN.md Module 1. Judgment about *what to do*
with ingested content lives in Module 2's `identify_opportunities` skill,
not here.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify
from pypdf import PdfReader

SOURCES_DIR = Path("ingest/sources")
BATCHES_DIR = Path("ingest/batches")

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


@dataclass
class IngestedSource:
    path: Path
    source_type: str
    original_location: str


def _yaml_quote(value: str) -> str:
    """Render `value` as a YAML double-quoted scalar, safe to interpolate
    directly into a hand-built frontmatter line.

    A double-quoted scalar is valid regardless of embedded colons (which
    would otherwise look like a `key: value` separator), a leading `#`
    (which would otherwise start a comment and silently drop the value),
    or other YAML-significant characters. Embedded newlines are flattened
    to spaces so the frontmatter block stays exactly one line per field.
    """
    value = value.replace("\n", " ")
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{value}"'


def _unique_path(directory: Path, slug: str, suffix: str = ".md") -> Path:
    """Return directory/slug.md, or slug-2.md, slug-3.md, ... if taken."""
    candidate = directory / f"{slug}{suffix}"
    n = 2
    while candidate.exists():
        candidate = directory / f"{slug}-{n}{suffix}"
        n += 1
    return candidate


def write_source_file(source: str, sources_dir: Path = SOURCES_DIR) -> IngestedSource:
    """Normalize one --source value and write ingest/sources/<slug>.md.

    The written file's header records exactly three fields Module 2 reads:
    type, original_location, ingested_at (UTC, YYYY-MM-DDTHH:MM:SSZ).
    """
    sources_dir.mkdir(parents=True, exist_ok=True)
    source_type, content = normalize_source(source)
    slug = slug_for_source(source, source_type)
    out_path = _unique_path(sources_dir, slug)
    ingested_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    header = (
        "---\n"
        f"type: {source_type}\n"
        f"original_location: {_yaml_quote(source)}\n"
        f"ingested_at: {ingested_at}\n"
        "---\n\n"
    )
    out_path.write_text(header + content + "\n", encoding="utf-8")
    return IngestedSource(path=out_path, source_type=source_type, original_location=source)


def write_batch_manifest(
    sources: list[IngestedSource],
    formats: list[str],
    num_opportunities: int,
    batches_dir: Path = BATCHES_DIR,
) -> Path:
    """Write ingest/batches/<date>-<batch-slug>.md listing this run's sources.

    <batch-slug> is the first source's own slug, so the manifest and its
    lead source are easy to correlate by eye.
    """
    if not sources:
        raise ValueError("write_batch_manifest requires at least one source")
    batches_dir.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    date = now.strftime("%Y-%m-%d")
    batch_slug = f"{date}-{Path(sources[0].path).stem}"
    out_path = _unique_path(batches_dir, batch_slug)
    created_at = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "---",
        f"batch_slug: {out_path.stem}",
        f"created_at: {created_at}",
        f"formats: {','.join(formats)}",
        f"num_opportunities: {num_opportunities}",
        "---",
        "",
        f"# Batch: {out_path.stem}",
        "",
        "## Sources",
    ]
    for s in sources:
        lines.append(f"- {s.path.as_posix()}")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def ingest_sources(
    sources: list[str],
    formats: list[str],
    num_opportunities: int,
    sources_dir: Path = SOURCES_DIR,
    batches_dir: Path = BATCHES_DIR,
) -> Path:
    """Ingest every --source given in one run; return the batch manifest path.

    This is the single entry point generate_content.py's `ingest` subcommand
    calls (Task 6) — one call per `ingest` run, however many --source values
    were passed.

    All-or-nothing with respect to source ingestion: if any source fails
    to ingest, every source file written by this call so far is deleted
    before the error propagates, so a source-side failure never leaves
    orphaned source files behind. This cleanup covers failures while
    writing individual sources; it does not wrap the final
    write_batch_manifest call, so a failure at that last step (e.g. a
    disk or permission error) is not itself cleaned up.
    """
    if not sources:
        raise ValueError("ingest_sources requires at least one source")
    written: list[IngestedSource] = []
    for source in sources:
        try:
            written.append(write_source_file(source, sources_dir=sources_dir))
        except Exception as exc:
            for ingested in written:
                ingested.path.unlink(missing_ok=True)
            raise RuntimeError(f"Failed to ingest source {source!r}: {exc}") from exc
    return write_batch_manifest(written, formats, num_opportunities, batches_dir=batches_dir)
