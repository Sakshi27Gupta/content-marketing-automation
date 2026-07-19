# tests/test_personas_doc.py
from pathlib import Path


def test_personas_doc_cites_research_and_covers_both_personas():
    text = Path("corpus/strategy/personas.md").read_text()
    assert "docs/research/technical-audience-personas.md" in text
    assert "## Technical Buyer" in text
    assert "## Hands-On Engineer" in text
    assert "LangChain" in text
    assert "Anthropic" in text
