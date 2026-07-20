# tests/skills/test_evaluate_persuasiveness.py
from pathlib import Path

RESEARCH_PATH = Path("docs/research/persuasiveness-and-shareworthiness.md")
SKILL_PATH = Path("skills/evaluate_persuasiveness.md")


def test_persuasiveness_skill_cites_research_and_has_required_sections():
    assert RESEARCH_PATH.exists(), "run the persuasiveness research synthesis first"
    assert SKILL_PATH.exists(), "skills/evaluate_persuasiveness.md has not been authored yet"

    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "docs/research/persuasiveness-and-shareworthiness.md" in text
    assert "## The five dimensions" in text
    assert "## The 1-5 scale" in text
    # Both application modes are documented so the same rubric can score an idea
    # (Module 2) and a finished draft (Module 3).
    assert "### Idea mode" in text
    assert "### Draft mode" in text
