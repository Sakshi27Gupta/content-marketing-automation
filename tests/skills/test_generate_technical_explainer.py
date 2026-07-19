# tests/skills/test_generate_technical_explainer.py
from pathlib import Path

RESEARCH_PATH = Path("docs/research/technical-explainer-structure.md")
SKILL_PATH = Path("skills/generate_technical_explainer.md")


def test_technical_explainer_skill_cites_research_and_has_required_sections():
    assert RESEARCH_PATH.exists(), "run Task 3 (research) first"
    assert SKILL_PATH.exists(), "skills/generate_technical_explainer.md has not been authored yet"

    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "docs/research/technical-explainer-structure.md" in text
    assert "## Required structure: problem -> mechanism -> example" in text
    assert "## The problem" in text
    assert "## How it actually works" in text
    assert "## A worked example" in text
    assert "## Why it matters" in text
