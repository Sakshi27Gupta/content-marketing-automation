# tests/skills/test_voice_and_style.py
from pathlib import Path

RESEARCH_PATH = Path("docs/research/voice-and-style.md")
SKILL_PATH = Path("skills/voice_and_style.md")


def test_voice_and_style_skill_cites_research_and_has_required_sections():
    assert RESEARCH_PATH.exists(), "run Task 1 (research) first"
    assert SKILL_PATH.exists(), "skills/voice_and_style.md has not been authored yet"

    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "docs/research/voice-and-style.md" in text
    assert "## Voice principles" in text
    assert "## Formatting rules shared across all three formats" in text
    assert "## How the three formats stay one voice despite different shapes" in text
