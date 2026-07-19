# tests/test_messaging_doc.py
from pathlib import Path


def test_messaging_doc_cites_research_and_covers_positioning():
    text = Path("corpus/strategy/messaging.md").read_text()
    assert "docs/research/arize-agent-observability-messaging.md" in text
    assert "OpenInference" in text
    assert "OpenTelemetry" in text
    assert "LangChain" in text
    assert "gen_ai." in text  # citation caveat must be carried forward
