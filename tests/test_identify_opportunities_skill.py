from pathlib import Path


def test_identify_opportunities_skill_cites_research_and_rubric():
    text = Path("skills/identify_opportunities.md").read_text()
    assert "docs/research/content-opportunity-rubric.md" in text
    assert "why_it_matters" in text
    assert "suggested_format" in text
    lowered = text.lower()
    assert "specificity" in lowered
    assert "timeliness" in lowered
    assert "provability" in lowered
