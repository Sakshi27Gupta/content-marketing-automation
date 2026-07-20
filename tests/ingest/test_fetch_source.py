# tests/ingest/test_fetch_source.py
from pathlib import Path

import pytest
import yaml
from pypdf import PdfWriter

from ingest.fetch_source import (
    IngestedSource,
    detect_source_type,
    extract_pdf_text,
    html_to_markdown,
    ingest_sources,
    normalize_source,
    slug_for_source,
    slugify,
    write_batch_manifest,
    write_source_file,
)

ASSIGNMENT_PDF = Path("docs/TPMM - CI_SE Take Home.pdf")


def _parse_frontmatter(text: str) -> dict:
    """Split a written source file's leading `---` block off and parse it
    as YAML, the way a real frontmatter reader would."""
    _, frontmatter, _ = text.split("---\n", 2)
    return yaml.safe_load(frontmatter)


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


@pytest.mark.skipif(
    not ASSIGNMENT_PDF.exists(),
    reason="assignment PDF is local-only, not committed to the repo",
)
def test_extract_pdf_text_reads_real_assignment_pdf():
    text = extract_pdf_text(str(ASSIGNMENT_PDF))
    assert isinstance(text, str)
    assert len(text.strip()) > 200


def test_extract_pdf_text_raises_on_scanned_image_only_pdf(tmp_path):
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    blank_pdf_path = tmp_path / "scanned.pdf"
    with open(blank_pdf_path, "wb") as f:
        writer.write(f)

    with pytest.raises(ValueError, match="No extractable text found in PDF"):
        extract_pdf_text(str(blank_pdf_path))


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


@pytest.mark.skipif(
    not ASSIGNMENT_PDF.exists(),
    reason="assignment PDF is local-only, not committed to the repo",
)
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
    assert 'original_location: "Some inline founder notes about agents"' in text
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


def test_write_source_file_escapes_colon_space_in_original_location(tmp_path):
    sources_dir = tmp_path / "sources"
    source = "Q3 roadmap: ship the agent"
    result = write_source_file(source, sources_dir=sources_dir)
    text = result.path.read_text(encoding="utf-8")
    assert text.count("---\n") == 2
    frontmatter = _parse_frontmatter(text)
    assert frontmatter["original_location"] == source


def test_write_source_file_escapes_leading_hash_in_original_location(tmp_path):
    sources_dir = tmp_path / "sources"
    source = "# agent notes"
    result = write_source_file(source, sources_dir=sources_dir)
    text = result.path.read_text(encoding="utf-8")
    assert text.count("---\n") == 2
    frontmatter = _parse_frontmatter(text)
    # Before the fix, a bare leading '#' is a YAML comment, so the parsed
    # value would silently come back empty (None) instead of the real value.
    assert frontmatter["original_location"] == source


def test_write_source_file_escapes_embedded_newline_in_original_location(tmp_path):
    sources_dir = tmp_path / "sources"
    source = "First line\nSecond line"
    result = write_source_file(source, sources_dir=sources_dir)
    text = result.path.read_text(encoding="utf-8")
    # The frontmatter block must still be exactly one line per field: a raw
    # embedded newline would break the block into extra lines.
    assert text.count("---\n") == 2
    frontmatter = _parse_frontmatter(text)
    assert "\n" not in frontmatter["original_location"]
    assert frontmatter["original_location"] == "First line Second line"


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
    with pytest.raises(ValueError):
        ingest_sources(
            [], ["technical_explainer"], 3,
            sources_dir=tmp_path / "s", batches_dir=tmp_path / "b",
        )


def test_write_batch_manifest_requires_at_least_one_source(tmp_path):
    with pytest.raises(ValueError, match="write_batch_manifest requires at least one source"):
        write_batch_manifest(
            [], ["technical_explainer"], 3, batches_dir=tmp_path / "batches"
        )


def test_ingest_sources_is_atomic_when_a_later_source_fails(tmp_path):
    """If one source in a multi-source batch fails to ingest, no files from
    the sources that succeeded before it should be left behind, and no
    batch manifest should be written."""
    sources_dir = tmp_path / "sources"
    batches_dir = tmp_path / "batches"

    # A real, on-disk PDF that `detect_source_type` will classify as "pdf"
    # but that `extract_pdf_text` will refuse (no extractable text) — the
    # same scanned/image-only-PDF failure mode the finding calls out.
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    bad_pdf_path = tmp_path / "scanned.pdf"
    with open(bad_pdf_path, "wb") as f:
        writer.write(f)

    sources = [
        "First good inline note",
        "Second good inline note",
        str(bad_pdf_path),
    ]

    with pytest.raises(RuntimeError) as exc_info:
        ingest_sources(
            sources, ["technical_explainer"], 3,
            sources_dir=sources_dir, batches_dir=batches_dir,
        )
    assert str(bad_pdf_path) in str(exc_info.value)

    assert not sources_dir.exists() or list(sources_dir.glob("*")) == []
    assert not batches_dir.exists() or list(batches_dir.glob("*")) == []
