# tests/skills/test_generate_video_script.py
from pathlib import Path

RESEARCH_PATH = Path("docs/research/video-script-structure.md")
SKILL_PATH = Path("skills/generate_video_script.md")


def test_video_script_skill_cites_research_and_has_required_sections():
    assert RESEARCH_PATH.exists(), "run Task 7 (research) first"
    assert SKILL_PATH.exists(), "skills/generate_video_script.md has not been authored yet"

    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "docs/research/video-script-structure.md" in text
    assert "## Required format: numbered scenes, voiceover and on-screen text split" in text
    assert "**Voiceover:**" in text
    assert "**On-screen:**" in text
    assert "## Runtime pacing" in text
