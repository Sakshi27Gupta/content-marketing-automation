# tests/ingest/test_fetch_source.py
from pathlib import Path

import pytest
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
