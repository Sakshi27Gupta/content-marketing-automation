# Module 1: Ingest Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking.

**Goal:** Give the pipeline one deterministic entry point that turns any mix of URLs, local PDFs, and pasted text — given together in a single `ingest` call — into normalized markdown source files plus one batch manifest, with zero LLM calls anywhere in the path.
**Architecture:** `generate_content.py` (thin CLI) parses and validates `ingest`'s flags, then hands off to `ingest/fetch_source.py` (thin, deterministic normalization: type-detection, HTML→markdown, PDF text extraction, slug/file/manifest writing) which returns a batch manifest path that is immediately passed to `content_automation.opportunities.propose_opportunities` — a real, minimal, Module-1-owned function that Module 2 later extends with judgment, not a stub. `content_automation/formats.py` is the shared format-name registry every later module imports rather than redefines.
**Tech Stack:** Python 3.10+ stdlib (`argparse`, `pathlib`, `dataclasses`, `urllib.parse`, `hashlib`, `datetime`), `requests` (HTTP fetch), `beautifulsoup4` + `markdownify` (HTML→markdown), `pypdf` (PDF text extraction), `pytest` (tests, dev-only).

## Global Constraints
- Branch: create and work on `module-1-ingest` off `main` before Task 1 (by the time this module starts, main already has every earlier module merged in).
- Every task ends in exactly one commit. Never batch two tasks into one commit, never leave a task uncommitted.
- No mocks and no stubs in the exit-criteria task. The final verification must call the real OpenAI API using OPENAI_API_KEY from .env, and — for any task that runs an LLM call — confirm a real trace landed in Arize AX (project content-marketing-automation) using the ax CLI, the same way Module 0's tracing was verified (ax spans export / ax projects list, with SSL_CERT_FILE=/etc/ssl/cert.pem set first if needed on macOS).
- Any task that authors a skill file, a corpus/strategy file, a persona, a voice guide, or a rubric (i.e. judgment content, not code) must be preceded by a dedicated research task (see RESEARCH TASK RULE below). Never author judgment content from your own unaided opinion.

**Module-specific note on the OpenAI/Arize bullet above:** docs/PLAN.md is explicit that Module 1 "No LLM calls anywhere in this module — this layer's job is normalization, not judgment," and CLAUDE.md requires "ingestion stays deterministic. Resist adding LLM calls to ingestion scripts." Task 7 (exit criteria) therefore does **not** call the OpenAI API or check an Arize AX trace — there is nothing for either to show for this module. This is documented explicitly in Task 7 rather than silently skipped. No research tasks are needed in this module for the same reason: every file this module authors is code, not judgment content.

---

## File Structure

- `src/content_automation/formats.py` — the `FORMATS` registry dict (format name → skill file path). Owned by this module; Modules 2 and 3 only import it.
- `src/content_automation/opportunities.py` — `propose_opportunities(batch_path: Path, formats: list[str], num_opportunities: int, opportunities_dir: Path = OPPORTUNITIES_DIR) -> Path`: Module 1's real, working, zero-angle implementation. Module 2 replaces the function body (not its signature or output path convention) with an LLM call.
- `ingest/__init__.py` — empty; makes `ingest` importable as a package from `generate_content.py` and from tests.
- `ingest/fetch_source.py` — type detection, slugging, text/pdf/url normalization, the source-file and batch-manifest writers, and the `ingest_sources` orchestration entry point. No LLM calls.
- `ingest/sources/<slug>.md` — one normalized markdown file per ingested source (runtime output, not hand-written).
- `ingest/batches/<date>-<batch-slug>.md` — the manifest grouping one `ingest` run's sources (runtime output).
- `corpus/opportunities/<date>-<batch-slug>.md` — Module 1's zero-angle opportunities file per batch (runtime output; Module 2 populates real angles into files at this same path convention).
- `generate_content.py` — CLI entrypoint at repo root; argparse dispatcher for `ingest` (implemented here), `generate` and `publish` (stub subparsers only).
- `pyproject.toml` — adds `pytest` as a dev dependency plus `[tool.pytest.ini_options]` (Task 1); adds `requests`, `beautifulsoup4`, `markdownify`, `pypdf` as runtime dependencies (Task 3).
- `tests/content_automation/test_formats.py` — tests for the FORMATS registry.
- `tests/content_automation/test_opportunities.py` — tests for `propose_opportunities`.
- `tests/ingest/test_fetch_source.py` — tests for detection, slugging, normalization, file/manifest writing (built up across Tasks 2–4).
- `tests/test_generate_content.py` — tests for the CLI dispatcher and flag validation.

Output directories (`ingest/sources/`, `ingest/batches/`, `corpus/opportunities/`) are **not** gitignored — Task 7 commits the real files this module's demo run produces, as proof of a real end-to-end pass.

## Tasks

Run `git checkout -b module-1-ingest main` before starting Task 1.

### Task 1: FORMATS registry

**Files:**
- Create: `src/content_automation/formats.py`
- Modify: `pyproject.toml` (add `[project.optional-dependencies] dev = ["pytest"]` and `[tool.pytest.ini_options]` with `pythonpath = ["."]`, `testpaths = ["tests"]`)
- Test: `tests/content_automation/test_formats.py`

**Interfaces:**
- Consumes: nothing from an earlier module — this is the first file this module creates.
- Produces: `FORMATS: dict[str, str]`, importable as `from content_automation.formats import FORMATS`, with exactly the keys `"technical_explainer"`, `"sales_asset"`, `"video_script"` mapping to `"skills/generate_technical_explainer.md"`, `"skills/generate_sales_asset.md"`, `"skills/generate_video_script.md"`. This module's own `generate_content.py` `--formats` validation (Task 6) and Modules 2–3's skills all import this exact dict.

- [ ] **Step 1: Write the failing test.** First, add the dev/test config to `pyproject.toml`. Edit `/Users/sakshi/Documents/arize-ai/pyproject.toml` so it reads:

```toml
[project]
name = "content-automation"
version = "0.1.0"
description = "AI-powered content marketing automation system"
requires-python = ">=3.10"
dependencies = [
    "arize-otel",
    "openinference-instrumentation-mcp",
    "openinference-instrumentation-openai-agents",
    "openai-agents",
    "mcp",
    "fastmcp",
    "openai",
    "python-dotenv",
]

[project.optional-dependencies]
dev = ["pytest"]

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]
```

Then install pytest:

```bash
cd /Users/sakshi/Documents/arize-ai
.venv/bin/pip install -e ".[dev]"
```

Then write `tests/content_automation/test_formats.py`:

```python
from content_automation.formats import FORMATS


def test_formats_registry_has_exact_three_entries():
    assert FORMATS == {
        "technical_explainer": "skills/generate_technical_explainer.md",
        "sales_asset": "skills/generate_sales_asset.md",
        "video_script": "skills/generate_video_script.md",
    }


def test_formats_is_a_plain_dict():
    assert isinstance(FORMATS, dict)
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/content_automation/test_formats.py -v
```

Expected failure (collection error, `src/content_automation/formats.py` does not exist yet):

```
ModuleNotFoundError: No module named 'content_automation.formats'
```

- [ ] **Step 3: Minimal implementation.** Create `src/content_automation/formats.py`:

```python
"""Registry of content formats this system knows how to generate.

Single source of truth for format names used anywhere in the system: the
`ingest --formats` CLI flag (generate_content.py), the identify_opportunities
skill's "suggested format" field (Module 2), and the `generate` command's
dispatch to a generation skill (Module 3). A format name that is not a key
in this dict is invalid everywhere, immediately — see docs/PLAN.md's Module 2
section for why this table is the only place format names are defined.
"""

FORMATS: dict[str, str] = {
    "technical_explainer": "skills/generate_technical_explainer.md",
    "sales_asset": "skills/generate_sales_asset.md",
    "video_script": "skills/generate_video_script.md",
}
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/content_automation/test_formats.py -v
```

Expected output:

```
tests/content_automation/test_formats.py::test_formats_registry_has_exact_three_entries PASSED
tests/content_automation/test_formats.py::test_formats_is_a_plain_dict PASSED

2 passed in 0.0Xs
```

- [ ] **Step 5: Commit.**

```bash
git add pyproject.toml src/content_automation/formats.py tests/content_automation/test_formats.py
git commit -m "Add FORMATS registry and pytest test scaffolding

Single source of truth for the three content format names, imported by
--formats validation here and by Modules 2-3's skills. Also wires up
pytest as a dev dependency with repo root on sys.path for later tests."
```

---

### Task 2: Source type detection and slug generation

**Files:**
- Create: `ingest/__init__.py` (empty)
- Create: `ingest/fetch_source.py` (detection + slugging only, at this point)
- Test: `tests/ingest/test_fetch_source.py`

**Interfaces:**
- Consumes: nothing from an earlier module — pure functions over the raw `--source` string.
- Produces: `detect_source_type(source: str) -> str` returning one of `"url"`, `"pdf"`, `"text"` per docs/PLAN.md's exact detection rule; `slugify(text: str, max_length: int = 60) -> str`; `slug_for_source(source: str, source_type: str) -> str`. Task 4's `write_source_file` calls all three to name `ingest/sources/<slug>.md`.

- [ ] **Step 1: Write the failing test.**

```python
# tests/ingest/test_fetch_source.py
from ingest.fetch_source import detect_source_type, slug_for_source, slugify


def test_detect_source_type_url():
    assert detect_source_type("https://arize.com/blog/some-post") == "url"
    assert detect_source_type("http://example.com") == "url"


def test_detect_source_type_pdf_file(tmp_path):
    pdf_path = tmp_path / "whitepaper.pdf"
    pdf_path.write_bytes(b"%PDF-1.4 fake")
    assert detect_source_type(str(pdf_path)) == "pdf"


def test_detect_source_type_text_file(tmp_path):
    txt_path = tmp_path / "notes.txt"
    txt_path.write_text("some notes")
    assert detect_source_type(str(txt_path)) == "text"


def test_detect_source_type_inline_text():
    assert detect_source_type("just some pasted founder notes") == "text"
    assert detect_source_type("/no/such/file.pdf") == "text"


def test_slugify_lowercases_and_hyphenates():
    assert slugify("Multi-Agent Research System!") == "multi-agent-research-system"


def test_slugify_empty_falls_back():
    assert slugify("   ") == "source"


def test_slug_for_source_url_uses_last_path_segment():
    url = "https://arize.com/blog/common-ai-agent-failures/"
    assert slug_for_source(url, "url") == "common-ai-agent-failures"


def test_slug_for_source_file_uses_stem(tmp_path):
    p = tmp_path / "founder-notes.txt"
    p.write_text("hi")
    assert slug_for_source(str(p), "text") == "founder-notes"


def test_slug_for_source_inline_text_uses_first_words():
    text = "Why observability changes everything"
    assert slug_for_source(text, "text") == "why-observability-changes-everything"
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected failure (`ingest/` does not exist yet):

```
ModuleNotFoundError: No module named 'ingest'
```

- [ ] **Step 3: Minimal implementation.** Create `ingest/__init__.py` (empty file). Create `ingest/fetch_source.py`:

```python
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
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected output: `9 passed in 0.0Xs`.

- [ ] **Step 5: Commit.**

```bash
git add ingest/__init__.py ingest/fetch_source.py tests/ingest/test_fetch_source.py
git commit -m "Add source type detection and slug generation

Implements docs/PLAN.md's auto-detection rule (url / pdf-file / text-file /
inline-text, first match wins) and the slug-naming logic write_source_file
(Task 4) will use to name ingest/sources/<slug>.md files."
```

---

### Task 3: Content normalization (text, pdf, url)

**Files:**
- Modify: `pyproject.toml` (add `requests`, `beautifulsoup4`, `markdownify`, `pypdf` to `dependencies`)
- Modify: `ingest/fetch_source.py` (add `extract_pdf_text`, `html_to_markdown`, `fetch_url`, `normalize_source`)
- Test: `tests/ingest/test_fetch_source.py` (append)

**Interfaces:**
- Consumes: `detect_source_type` (Task 2, same file); the real local PDF already in the repo at `docs/TPMM - CI_SE Take Home.pdf`, used as the pdf-normalization test fixture (verified during planning: `pypdf` extracts 2152 characters of real text from it).
- Produces: `normalize_source(source: str) -> tuple[str, str]` returning `(source_type, normalized_markdown_content)`; `extract_pdf_text(path: str) -> str`; `html_to_markdown(html: str) -> str`; `fetch_url(url: str) -> str`. Task 4's `write_source_file` calls `normalize_source`.

- [ ] **Step 1: Write the failing test.** First edit `pyproject.toml`'s `dependencies` list to:

```toml
dependencies = [
    "arize-otel",
    "openinference-instrumentation-mcp",
    "openinference-instrumentation-openai-agents",
    "openai-agents",
    "mcp",
    "fastmcp",
    "openai",
    "python-dotenv",
    "requests",
    "beautifulsoup4",
    "markdownify",
    "pypdf",
]
```

Then:

```bash
.venv/bin/pip install -e ".[dev]"
```

Then append to `tests/ingest/test_fetch_source.py` (full resulting file):

```python
# tests/ingest/test_fetch_source.py
from pathlib import Path

from ingest.fetch_source import (
    detect_source_type,
    extract_pdf_text,
    html_to_markdown,
    normalize_source,
    slug_for_source,
    slugify,
)

ASSIGNMENT_PDF = Path("docs/TPMM - CI_SE Take Home.pdf")


def test_detect_source_type_url():
    assert detect_source_type("https://arize.com/blog/some-post") == "url"
    assert detect_source_type("http://example.com") == "url"


def test_detect_source_type_pdf_file(tmp_path):
    pdf_path = tmp_path / "whitepaper.pdf"
    pdf_path.write_bytes(b"%PDF-1.4 fake")
    assert detect_source_type(str(pdf_path)) == "pdf"


def test_detect_source_type_text_file(tmp_path):
    txt_path = tmp_path / "notes.txt"
    txt_path.write_text("some notes")
    assert detect_source_type(str(txt_path)) == "text"


def test_detect_source_type_inline_text():
    assert detect_source_type("just some pasted founder notes") == "text"
    assert detect_source_type("/no/such/file.pdf") == "text"


def test_slugify_lowercases_and_hyphenates():
    assert slugify("Multi-Agent Research System!") == "multi-agent-research-system"


def test_slugify_empty_falls_back():
    assert slugify("   ") == "source"


def test_slug_for_source_url_uses_last_path_segment():
    url = "https://arize.com/blog/common-ai-agent-failures/"
    assert slug_for_source(url, "url") == "common-ai-agent-failures"


def test_slug_for_source_file_uses_stem(tmp_path):
    p = tmp_path / "founder-notes.txt"
    p.write_text("hi")
    assert slug_for_source(str(p), "text") == "founder-notes"


def test_slug_for_source_inline_text_uses_first_words():
    text = "Why observability changes everything"
    assert slug_for_source(text, "text") == "why-observability-changes-everything"


def test_extract_pdf_text_reads_real_assignment_pdf():
    text = extract_pdf_text(str(ASSIGNMENT_PDF))
    assert isinstance(text, str)
    assert len(text.strip()) > 200


def test_html_to_markdown_keeps_main_content_and_strips_nav():
    html = """
    <html><body>
      <nav>Site nav link</nav>
      <main>
        <h1>Observability for AI Agents</h1>
        <p>Agents fail in new ways.</p>
      </main>
      <footer>copyright 2026</footer>
    </body></html>
    """
    markdown = html_to_markdown(html)
    assert "Observability for AI Agents" in markdown
    assert "Agents fail in new ways." in markdown
    assert "Site nav link" not in markdown
    assert "copyright 2026" not in markdown


def test_normalize_source_inline_text_returns_text_type_and_same_content():
    source_type, content = normalize_source("Some inline founder notes about agents")
    assert source_type == "text"
    assert content == "Some inline founder notes about agents"


def test_normalize_source_pdf_matches_extract_pdf_text():
    source_type, content = normalize_source(str(ASSIGNMENT_PDF))
    assert source_type == "pdf"
    assert content == extract_pdf_text(str(ASSIGNMENT_PDF))


def test_normalize_source_local_text_file_reads_file_contents(tmp_path):
    p = tmp_path / "notes.txt"
    p.write_text("Founder notes copied in directly.")
    source_type, content = normalize_source(str(p))
    assert source_type == "text"
    assert content == "Founder notes copied in directly."
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected failure:

```
ImportError: cannot import name 'extract_pdf_text' from 'ingest.fetch_source'
```

- [ ] **Step 3: Minimal implementation.** Replace `ingest/fetch_source.py` with (full file):

```python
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
    """Extract text from a local PDF, page by page, joined with blank lines."""
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(p.strip() for p in pages if p.strip())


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
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected output: `14 passed in 0.0Xs` (may take a few seconds longer than prior runs — `extract_pdf_text` parses the real assignment PDF).

- [ ] **Step 5: Commit.**

```bash
git add pyproject.toml ingest/fetch_source.py tests/ingest/test_fetch_source.py
git commit -m "Add text/pdf/url content normalization

extract_pdf_text (pypdf), html_to_markdown (bs4 + markdownify), fetch_url
(requests), and normalize_source tying detection to the right normalizer.
Tested against the real assignment PDF, not a fixture."
```

---

### Task 4: Source-file writer, batch manifest, and ingest orchestration

**Files:**
- Modify: `ingest/fetch_source.py` (add `IngestedSource`, `_unique_path`, `SOURCES_DIR`, `BATCHES_DIR`, `write_source_file`, `write_batch_manifest`, `ingest_sources`)
- Test: `tests/ingest/test_fetch_source.py` (append)

**Interfaces:**
- Consumes: `normalize_source(source) -> (source_type, content)` (Task 3); `slug_for_source(source, source_type) -> str` (Task 2).
- Produces (for Module 2 to consume):
  - `ingest/sources/<slug>.md` file schema — YAML header with exactly the fields `type`, `original_location`, `ingested_at`, followed by the normalized markdown body:
    ```
    ---
    type: text
    original_location: We spent three weeks debugging a silent agent failure.
    ingested_at: 2026-07-19T19:44:23Z
    ---

    We spent three weeks debugging a silent agent failure.
    ```
  - `ingest/batches/<date>-<batch-slug>.md` manifest schema — YAML header (`batch_slug`, `created_at`, `formats`, `num_opportunities`) followed by a `## Sources` list of every source file path written in that run:
    ```
    ---
    batch_slug: 2026-07-19-multi-agent-research-system
    created_at: 2026-07-19T19:44:23Z
    formats: technical_explainer,sales_asset,video_script
    num_opportunities: 3
    ---

    # Batch: 2026-07-19-multi-agent-research-system

    ## Sources
    - ingest/sources/multi-agent-research-system.md
    - ingest/sources/the-role-of-opentelemetry-in-llm-observability.md
    ```
  - `write_source_file(source: str, sources_dir: Path = SOURCES_DIR) -> IngestedSource` (dataclass fields: `path: Path`, `source_type: str`, `original_location: str`).
  - `write_batch_manifest(sources: list[IngestedSource], formats: list[str], num_opportunities: int, batches_dir: Path = BATCHES_DIR) -> Path`.
  - `ingest_sources(sources: list[str], formats: list[str], num_opportunities: int, sources_dir: Path = SOURCES_DIR, batches_dir: Path = BATCHES_DIR) -> Path` — the batch manifest `Path` this returns is exactly what Task 5's `propose_opportunities(batch_path, ...)` receives as `batch_path`, and what Task 6's CLI calls.

- [ ] **Step 1: Write the failing test.** Append to `tests/ingest/test_fetch_source.py` (add these functions and the new import line to the existing file from Task 3):

```python
# add to the import block at the top of tests/ingest/test_fetch_source.py:
from ingest.fetch_source import (
    IngestedSource,
    ingest_sources,
    write_batch_manifest,
    write_source_file,
)


def test_write_source_file_writes_header_and_content(tmp_path):
    sources_dir = tmp_path / "sources"
    result = write_source_file(
        "Some inline founder notes about agents", sources_dir=sources_dir
    )
    assert isinstance(result, IngestedSource)
    assert result.source_type == "text"
    assert result.original_location == "Some inline founder notes about agents"
    text = result.path.read_text(encoding="utf-8")
    assert text.startswith("---\ntype: text\n")
    assert "original_location: Some inline founder notes about agents" in text
    assert "ingested_at: " in text
    assert text.rstrip().endswith("Some inline founder notes about agents")


def test_write_source_file_dedupes_slug_collisions(tmp_path):
    sources_dir = tmp_path / "sources"
    first = write_source_file(
        "Agents fail silently without tracing", sources_dir=sources_dir
    )
    second = write_source_file(
        "Agents fail silently without tracing", sources_dir=sources_dir
    )
    assert first.path != second.path
    assert first.path.name == "agents-fail-silently-without-tracing.md"
    assert second.path.name == "agents-fail-silently-without-tracing-2.md"


def test_write_batch_manifest_lists_all_sources(tmp_path):
    sources_dir = tmp_path / "sources"
    batches_dir = tmp_path / "batches"
    written = [
        write_source_file("First source note", sources_dir=sources_dir),
        write_source_file("Second source note", sources_dir=sources_dir),
    ]
    manifest_path = write_batch_manifest(
        written, ["technical_explainer"], 3, batches_dir=batches_dir
    )
    text = manifest_path.read_text(encoding="utf-8")
    assert "formats: technical_explainer" in text
    assert "num_opportunities: 3" in text
    assert "## Sources" in text
    for s in written:
        assert s.path.as_posix() in text


def test_ingest_sources_writes_files_for_every_source_and_returns_manifest(tmp_path):
    sources_dir = tmp_path / "sources"
    batches_dir = tmp_path / "batches"
    manifest_path = ingest_sources(
        ["First inline note", "Second inline note"],
        ["technical_explainer", "sales_asset"],
        3,
        sources_dir=sources_dir,
        batches_dir=batches_dir,
    )
    assert manifest_path.exists()
    text = manifest_path.read_text(encoding="utf-8")
    written_paths = [p.as_posix() for p in sorted(sources_dir.glob("*.md"))]
    assert len(written_paths) == 2
    for p in written_paths:
        assert p in text


def test_ingest_sources_requires_at_least_one_source(tmp_path):
    import pytest

    with pytest.raises(ValueError):
        ingest_sources(
            [], ["technical_explainer"], 3,
            sources_dir=tmp_path / "s", batches_dir=tmp_path / "b",
        )
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected failure:

```
ImportError: cannot import name 'IngestedSource' from 'ingest.fetch_source'
```

- [ ] **Step 3: Minimal implementation.** Replace `ingest/fetch_source.py` with (full, final file for Module 1):

```python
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
    """Extract text from a local PDF, page by page, joined with blank lines."""
    reader = PdfReader(path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(p.strip() for p in pages if p.strip())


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
        f"original_location: {source}\n"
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
    batches_dir.mkdir(parents=True, exist_ok=True)
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    batch_slug = f"{date}-{Path(sources[0].path).stem}"
    out_path = _unique_path(batches_dir, batch_slug)
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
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
    """
    if not sources:
        raise ValueError("ingest_sources requires at least one source")
    written = [write_source_file(s, sources_dir=sources_dir) for s in sources]
    return write_batch_manifest(written, formats, num_opportunities, batches_dir=batches_dir)
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/ingest/test_fetch_source.py -v
```

Expected output: `19 passed in 0.0Xs`.

- [ ] **Step 5: Commit.**

```bash
git add ingest/fetch_source.py tests/ingest/test_fetch_source.py
git commit -m "Add source-file writer, batch manifest writer, and ingest_sources

ingest_sources() is the orchestration entry point generate_content.py's
ingest subcommand (Task 6) calls, and its returned manifest Path is what
Module 2's propose_opportunities (Task 5) receives as batch_path."
```

---

### Task 5: Opportunities stub (Module 1's minimal real seam for Module 2)

**Files:**
- Create: `src/content_automation/opportunities.py`
- Test: `tests/content_automation/test_opportunities.py`

**Interfaces:**
- Consumes: the `Path` returned by `ingest.fetch_source.ingest_sources` (Task 4) — only its filename stem is used (e.g. batch manifest `ingest/batches/2026-07-19-some-post.md` → opportunities file `corpus/opportunities/2026-07-19-some-post.md`).
- Produces: `propose_opportunities(batch_path: Path, formats: list[str], num_opportunities: int, opportunities_dir: Path = OPPORTUNITIES_DIR) -> Path`, writing `corpus/opportunities/<batch-slug>.md` with zero angles. This is a real, working, tested function — not a placeholder comment. Module 2 replaces the function *body* (never the signature or the output path convention) to read the batch's sources plus `corpus/strategy/` and populate real `## Opportunity:` entries per docs/PLAN.md's Module 2 output schema.

- [ ] **Step 1: Write the failing test.**

```python
# tests/content_automation/test_opportunities.py
from content_automation.opportunities import propose_opportunities


def test_propose_opportunities_writes_zero_angle_file(tmp_path):
    batch_path = tmp_path / "batches" / "2026-07-19-some-post.md"
    batch_path.parent.mkdir(parents=True)
    batch_path.write_text(
        "---\nbatch_slug: 2026-07-19-some-post\n---\n\n"
        "## Sources\n- ingest/sources/some-post.md\n"
    )
    opportunities_dir = tmp_path / "opportunities"

    out_path = propose_opportunities(
        batch_path,
        ["technical_explainer", "sales_asset"],
        3,
        opportunities_dir=opportunities_dir,
    )

    assert out_path == opportunities_dir / "2026-07-19-some-post.md"
    text = out_path.read_text(encoding="utf-8")
    assert f"batch: {batch_path.as_posix()}" in text
    assert "formats_considered: technical_explainer,sales_asset" in text
    assert "num_opportunities_requested: 3" in text
    assert "## Opportunity:" not in text  # zero angles in Module 1


def test_propose_opportunities_creates_opportunities_dir(tmp_path):
    batch_path = tmp_path / "b.md"
    batch_path.write_text("dummy")
    opportunities_dir = tmp_path / "nested" / "opportunities"
    assert not opportunities_dir.exists()
    propose_opportunities(
        batch_path, ["technical_explainer"], 3, opportunities_dir=opportunities_dir
    )
    assert opportunities_dir.exists()
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/content_automation/test_opportunities.py -v
```

Expected failure:

```
ModuleNotFoundError: No module named 'content_automation.opportunities'
```

- [ ] **Step 3: Minimal implementation.** Create `src/content_automation/opportunities.py`:

```python
"""Propose content opportunities from an ingested batch.

Module 1 defines the minimal, real seam this function fills: given a batch
manifest, it writes a corpus/opportunities/<batch-slug>.md file containing
zero angles. Module 2's `identify_opportunities` skill (skills/
identify_opportunities.md) replaces this function's *body* with an actual
LLM call that reads the batch's sources plus corpus/strategy/ and proposes
real angles — the file path convention and the (batch_path, formats,
num_opportunities, opportunities_dir) call signature defined here do not
change.
"""

from __future__ import annotations

from pathlib import Path

OPPORTUNITIES_DIR = Path("corpus/opportunities")


def propose_opportunities(
    batch_path: Path,
    formats: list[str],
    num_opportunities: int,
    opportunities_dir: Path = OPPORTUNITIES_DIR,
) -> Path:
    """Write corpus/opportunities/<batch-slug>.md for one ingested batch.

    This Module 1 implementation always proposes zero angles — see the
    module docstring. `batch_path` is expected to be the Path returned by
    `ingest.fetch_source.ingest_sources`.
    """
    opportunities_dir.mkdir(parents=True, exist_ok=True)
    batch_slug = Path(batch_path).stem
    out_path = opportunities_dir / f"{batch_slug}.md"
    lines = [
        "---",
        f"batch: {Path(batch_path).as_posix()}",
        f"formats_considered: {','.join(formats)}",
        f"num_opportunities_requested: {num_opportunities}",
        "---",
        "",
        f"# Opportunities for batch {batch_slug}",
        "",
        "<!-- Module 1 stub: zero angles proposed. Module 2's",
        "     identify_opportunities skill populates this file with real angles. -->",
        "",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/content_automation/test_opportunities.py -v
```

Expected output: `2 passed in 0.0Xs`.

- [ ] **Step 5: Commit.**

```bash
git add src/content_automation/opportunities.py tests/content_automation/test_opportunities.py
git commit -m "Add propose_opportunities Module 1 seam (zero angles)

Real, working, tested function ingest calls end to end. Module 2 extends
the function body only — signature and corpus/opportunities/<batch-slug>.md
path convention are the stable seam it builds on."
```

---

### Task 6: CLI entrypoint (`generate_content.py`)

**Files:**
- Create: `generate_content.py`
- Test: `tests/test_generate_content.py`

**Interfaces:**
- Consumes: `FORMATS` from `content_automation.formats` (Task 1); `ingest_sources` from `ingest.fetch_source` (Task 4); `propose_opportunities` from `content_automation.opportunities` (Task 5).
- Produces: `build_parser() -> argparse.ArgumentParser` and `main(argv: list[str] | None = None) -> int`, the stable CLI surface Modules 3 and 4 extend by replacing `run_generate` / `run_publish` — no argparse restructuring needed later. `ingest`'s exact flags, per docs/PLAN.md's "Desired end state" table: `--source` (repeatable, at least one required), `--formats` (comma-separated, validated against `FORMATS`, default: all three), `--num-opportunities` (`int`, default `3`, hard cap `5` with a printed clamp note).

- [ ] **Step 1: Write the failing test.**

```python
# tests/test_generate_content.py
from pathlib import Path

import pytest

import generate_content


def test_build_parser_registers_three_subcommands():
    parser = generate_content.build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(["not_a_real_subcommand"])
    assert parser.parse_args(["generate"]).command == "generate"
    assert parser.parse_args(["publish"]).command == "publish"
    assert parser.parse_args(["ingest", "--source", "x"]).command == "ingest"


def test_generate_subcommand_not_yet_implemented(capsys):
    exit_code = generate_content.main(["generate"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "not yet implemented (Module 3)" in captured.out


def test_publish_subcommand_not_yet_implemented(capsys):
    exit_code = generate_content.main(["publish"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "not yet implemented (Module 4)" in captured.out


def test_ingest_rejects_unknown_format():
    with pytest.raises(SystemExit) as exc_info:
        generate_content.main(
            ["ingest", "--source", "hello there", "--formats", "not_a_real_format"]
        )
    assert "Unknown format(s): not_a_real_format" in str(exc_info.value)


def test_ingest_clamps_num_opportunities_above_cap(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    exit_code = generate_content.main(
        [
            "ingest",
            "--source", "A short inline note about agent tracing",
            "--num-opportunities", "9",
        ]
    )
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "clamping to 5" in captured.out


def test_ingest_writes_source_batch_and_opportunities_files(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    exit_code = generate_content.main(
        [
            "ingest",
            "--source", "A short inline note about agent tracing",
            "--formats", "technical_explainer,sales_asset",
            "--num-opportunities", "2",
        ]
    )
    captured = capsys.readouterr()
    assert exit_code == 0
    assert list(Path("ingest/sources").glob("*.md"))
    assert list(Path("ingest/batches").glob("*.md"))
    assert list(Path("corpus/opportunities").glob("*.md"))
    assert "Batch manifest:" in captured.out
    assert "Opportunities file:" in captured.out
```

- [ ] **Step 2: Run test, confirm it fails.**

```bash
.venv/bin/python -m pytest tests/test_generate_content.py -v
```

Expected failure:

```
ModuleNotFoundError: No module named 'generate_content'
```

- [ ] **Step 3: Minimal implementation.** Create `generate_content.py` at the repo root:

```python
"""CLI entrypoint for the content-marketing-automation pipeline.

Subcommands: ingest (Module 1, implemented here), generate (Module 3, not
yet implemented), publish (Module 4, not yet implemented). See docs/PLAN.md
"Desired end state" for the full command-line contract this implements.
"""

from __future__ import annotations

import argparse
import sys

from content_automation.formats import FORMATS
from content_automation.opportunities import propose_opportunities
from ingest.fetch_source import ingest_sources

MAX_OPPORTUNITIES = 5
DEFAULT_NUM_OPPORTUNITIES = 3


def _parse_formats(raw: str | None) -> list[str]:
    """Validate --formats against FORMATS; unknown names fail immediately,
    before any downstream call, with the list of valid options."""
    if raw is None:
        return list(FORMATS.keys())
    requested = [f.strip() for f in raw.split(",") if f.strip()]
    unknown = [f for f in requested if f not in FORMATS]
    if unknown:
        valid = ", ".join(sorted(FORMATS.keys()))
        raise SystemExit(
            f"Unknown format(s): {', '.join(unknown)}. Valid options: {valid}"
        )
    return requested


def _clamp_num_opportunities(requested: int) -> int:
    """Cap at MAX_OPPORTUNITIES, printing a note if clamped. Never fails."""
    if requested > MAX_OPPORTUNITIES:
        print(
            f"Note: --num-opportunities {requested} exceeds the cap of "
            f"{MAX_OPPORTUNITIES}; clamping to {MAX_OPPORTUNITIES}."
        )
        return MAX_OPPORTUNITIES
    return requested


def run_ingest(args: argparse.Namespace) -> int:
    formats = _parse_formats(args.formats)
    num_opportunities = _clamp_num_opportunities(args.num_opportunities)
    batch_path = ingest_sources(args.source, formats, num_opportunities)
    opportunities_path = propose_opportunities(batch_path, formats, num_opportunities)
    print(f"Batch manifest: {batch_path}")
    print(f"Opportunities file: {opportunities_path}")
    return 0


def run_generate(args: argparse.Namespace) -> int:
    print("not yet implemented (Module 3)")
    return 1


def run_publish(args: argparse.Namespace) -> int:
    print("not yet implemented (Module 4)")
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="generate_content.py")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest_parser = subparsers.add_parser(
        "ingest", help="Ingest one or more sources and propose opportunities"
    )
    ingest_parser.add_argument(
        "--source",
        action="append",
        required=True,
        help="A URL, file path, or inline text. Repeatable — pass it once per source.",
    )
    ingest_parser.add_argument(
        "--formats",
        default=None,
        help="Comma-separated subset of: " + ", ".join(FORMATS.keys()),
    )
    ingest_parser.add_argument(
        "--num-opportunities",
        type=int,
        default=DEFAULT_NUM_OPPORTUNITIES,
    )
    ingest_parser.set_defaults(func=run_ingest)

    generate_parser = subparsers.add_parser(
        "generate", help="Generate drafts for selected opportunities (Module 3)"
    )
    generate_parser.add_argument("--output", default="scratch/")
    generate_parser.set_defaults(func=run_generate)

    publish_parser = subparsers.add_parser(
        "publish", help="Publish approved drafts (Module 4)"
    )
    publish_parser.add_argument("--output", default="approved/")
    publish_parser.set_defaults(func=run_publish)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Run test, confirm it passes.**

```bash
.venv/bin/python -m pytest tests/test_generate_content.py -v
```

Expected output: `6 passed in 0.0Xs`.

- [ ] **Step 5: Commit.**

```bash
git add generate_content.py tests/test_generate_content.py
git commit -m "Add generate_content.py CLI with ingest/generate/publish subcommands

ingest is fully implemented (flag validation, clamping, ingest_sources +
propose_opportunities call). generate/publish are stable stub subparsers
Modules 3-4 fill in without restructuring argparse."
```

---

### Task 7: Exit criteria verification

**Files:** none created — this task runs the real CLI and commits its real output.

- [ ] **Step 1: Run ingest for real** against all four locked-in demo URLs from docs/PLAN.md, one inline pasted-text source, AND the real local assignment PDF (`docs/TPMM - CI_SE Take Home.pdf`), all in a single `ingest` call, from the repo root. This one call is what proves docs/PLAN.md's Module 1 verification bar — "url + text + pdf together" — while also covering all four locked-in demo URLs:

```bash
cd /Users/sakshi/Documents/arize-ai
.venv/bin/python generate_content.py ingest \
  --source "https://www.anthropic.com/engineering/multi-agent-research-system" \
  --source "https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/" \
  --source "https://arize.com/blog/common-ai-agent-failures/" \
  --source "https://blog.langchain.com/on-agent-frameworks-and-agent-observability/" \
  --source "We spent three weeks debugging a silent agent failure with no tracing in place, and it was miserable." \
  --source "docs/TPMM - CI_SE Take Home.pdf" \
  --formats technical_explainer,sales_asset,video_script \
  --num-opportunities 3
```

Expected stdout (paths exact; this was verified against the real, live URLs while writing this plan):

```
Batch manifest: ingest/batches/2026-07-19-multi-agent-research-system.md
Opportunities file: corpus/opportunities/2026-07-19-multi-agent-research-system.md
```

- [ ] **Step 2: Confirm each source got a correctly-typed file.**

```bash
for f in ingest/sources/*.md; do echo "== $f =="; head -4 "$f"; echo; done
```

Expected output (six files; `ingested_at` timestamps will show the actual run time — this is real per-run data, not a placeholder):

```
== ingest/sources/common-ai-agent-failures.md ==
---
type: url
original_location: https://arize.com/blog/common-ai-agent-failures/
ingested_at: 2026-07-19T19:44:22Z

== ingest/sources/multi-agent-research-system.md ==
---
type: url
original_location: https://www.anthropic.com/engineering/multi-agent-research-system
ingested_at: 2026-07-19T19:44:21Z

== ingest/sources/on-agent-frameworks-and-agent-observability.md ==
---
type: url
original_location: https://blog.langchain.com/on-agent-frameworks-and-agent-observability/
ingested_at: 2026-07-19T19:44:23Z

== ingest/sources/the-role-of-opentelemetry-in-llm-observability.md ==
---
type: url
original_location: https://arize.com/blog/the-role-of-opentelemetry-in-llm-observability/
ingested_at: 2026-07-19T19:44:22Z

== ingest/sources/tpmm-ci-se-take-home.md ==
---
type: pdf
original_location: docs/TPMM - CI_SE Take Home.pdf
ingested_at: 2026-07-19T19:44:24Z

== ingest/sources/we-spent-three-weeks-debugging-a-silent-agent.md ==
---
type: text
original_location: We spent three weeks debugging a silent agent failure with no tracing in place, and it was miserable.
ingested_at: 2026-07-19T19:44:23Z
```

Confirm four `type: url`, one `type: text`, and one `type: pdf` — proving auto-detection ran correctly across a mixed batch (url + text + pdf, matching docs/PLAN.md's Module 1 verification bar) with no `--source-type` flag anywhere on the command line.

- [ ] **Step 3: Show the batch manifest's real contents** (this is the concrete deliverable this task must produce):

```bash
cat "ingest/batches/2026-07-19-multi-agent-research-system.md"
```

Expected output:

```
---
batch_slug: 2026-07-19-multi-agent-research-system
created_at: 2026-07-19T19:44:23Z
formats: technical_explainer,sales_asset,video_script
num_opportunities: 3
---

# Batch: 2026-07-19-multi-agent-research-system

## Sources
- ingest/sources/multi-agent-research-system.md
- ingest/sources/the-role-of-opentelemetry-in-llm-observability.md
- ingest/sources/common-ai-agent-failures.md
- ingest/sources/on-agent-frameworks-and-agent-observability.md
- ingest/sources/we-spent-three-weeks-debugging-a-silent-agent.md
- ingest/sources/tpmm-ci-se-take-home.md
```

All six sources from the single `ingest` call are listed together in the one manifest, proving both the "one shared batch of context" requirement and docs/PLAN.md's url+text+pdf verification bar.

- [ ] **Step 4: Confirm the opportunities seam ran too** (Module 1's zero-angle stub, real and working):

```bash
cat "corpus/opportunities/2026-07-19-multi-agent-research-system.md"
```

Expected output:

```
---
batch: ingest/batches/2026-07-19-multi-agent-research-system.md
formats_considered: technical_explainer,sales_asset,video_script
num_opportunities_requested: 3
---

# Opportunities for batch 2026-07-19-multi-agent-research-system

<!-- Module 1 stub: zero angles proposed. Module 2's
     identify_opportunities skill populates this file with real angles. -->
```

- [ ] **Step 5: Run the full test suite one last time** to confirm nothing in this final real run broke any earlier task's tests:

```bash
.venv/bin/python -m pytest tests/ -v
```

Expected output: all tests from Tasks 1–6 passed (`40 passed` across `tests/content_automation/test_formats.py`, `tests/content_automation/test_opportunities.py`, `tests/ingest/test_fetch_source.py`, `tests/test_generate_content.py`).

**On the OpenAI/Arize AX trace requirement:** this module makes zero LLM calls — docs/PLAN.md Module 1 states this explicitly ("No LLM calls anywhere in this module — this layer's job is normalization, not judgment"), and CLAUDE.md requires ingestion to stay deterministic. There is therefore no OpenAI API call to make and no new trace to confirm in Arize AX (project `content-marketing-automation`) for this module — Module 0's tracing setup (`configure_tracing()`) is untouched and already verified via `scripts/verify_tracing.py`. The first task in this system that will make a real, traced LLM call is Module 2's `identify_opportunities` skill.

- [ ] **Step 6: Commit.**

```bash
git add ingest/sources ingest/batches corpus/opportunities
git commit -m "Verify Module 1 exit criteria: real multi-source ingest run

One ingest call against the four locked-in demo URLs, one inline
pasted-text source, and the real assignment PDF (docs/TPMM - CI_SE Take
Home.pdf). Confirms auto-detection (4x url, 1x text, 1x pdf) and the
batch manifest grouping all six sources together, with no --source-type
flag and no LLM calls anywhere in the path."
```