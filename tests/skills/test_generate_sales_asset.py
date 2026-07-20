# tests/skills/test_generate_sales_asset.py
from pathlib import Path

RESEARCH_PATH = Path("docs/research/sales-asset-structure.md")
SKILL_PATH = Path("skills/generate_sales_asset.md")


def test_sales_asset_skill_cites_research_and_has_required_sections():
    assert RESEARCH_PATH.exists(), "run Task 5 (research) first"
    assert SKILL_PATH.exists(), "skills/generate_sales_asset.md has not been authored yet"

    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "docs/research/sales-asset-structure.md" in text
    assert "## Required structure: a sales-enablement one-pager" in text
    assert "## Headline" in text
    assert "## Who it's for" in text
    assert "## The problem" in text
    assert "## The angle" in text
    assert "## Proof points" in text
    assert "## Talk track" in text
    assert "## Discovery questions" in text
    assert "## Objection handling" in text
    assert "## The ask" in text
