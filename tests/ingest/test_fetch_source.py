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
