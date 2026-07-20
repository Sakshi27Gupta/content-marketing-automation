from pathlib import Path

import pytest

from content_automation import opportunities as opp_mod
from content_automation.opportunities import propose_opportunities, MAX_OPPORTUNITIES


class FakeRunResult:
    def __init__(self, final_output):
        self.final_output = final_output


@pytest.fixture
def fake_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    (tmp_path / "skills").mkdir()
    (tmp_path / "skills" / "identify_opportunities.md").write_text(
        "# Identify Opportunities skill\n\nPropose content angles.\n"
    )
    (tmp_path / "skills" / "evaluate_persuasiveness.md").write_text(
        "# Persuasiveness rubric\n\nScore each angle 1-5 in idea mode.\n"
    )

    (tmp_path / "corpus" / "strategy").mkdir(parents=True)
    (tmp_path / "corpus" / "strategy" / "personas.md").write_text(
        "# Personas\n\nTechnical buyer and hands-on engineer.\n"
    )
    (tmp_path / "corpus" / "strategy" / "messaging.md").write_text(
        "# Messaging\n\nAgent observability requires purpose-built tracing.\n"
    )

    (tmp_path / "ingest" / "sources").mkdir(parents=True)
    (tmp_path / "ingest" / "sources" / "common-ai-agent-failures.md").write_text(
        "# Common AI agent failures\n\nAgents fail silently without tracing.\n"
    )
    (tmp_path / "ingest" / "sources" / "multi-agent-research-system.md").write_text(
        "# Multi-agent research system\n\nSubagents duplicate work without limits.\n"
    )

    (tmp_path / "ingest" / "batches").mkdir(parents=True)
    batch_path = tmp_path / "ingest" / "batches" / "2026-07-19-agent-observability.md"
    batch_path.write_text(
        "---\n"
        "batch_slug: 2026-07-19-agent-observability\n"
        "created_at: 2026-07-19T19:44:23Z\n"
        "formats: technical_explainer,sales_asset,video_script\n"
        "num_opportunities: 3\n"
        "---\n\n"
        "## Sources\n"
        "- ingest/sources/common-ai-agent-failures.md\n"
        "- ingest/sources/multi-agent-research-system.md\n"
    )
    return batch_path


def test_propose_opportunities_writes_checklist_schema(fake_project, monkeypatch):
    batch_path = fake_project

    fake_output = opp_mod.OpportunityBatch(
        opportunities=[
            opp_mod.Opportunity(
                title="Why silent agent failures demand real tracing",
                why_it_matters="Ties directly to the source's point about silent failures.",
                sources=[
                    "ingest/sources/common-ai-agent-failures.md",
                    "ingest/sources/multi-agent-research-system.md",
                ],
                suggested_format="technical_explainer",
                idea_score=4,
                idea_score_rationale="strong outside-credibility hook, one clear takeaway",
            )
        ]
    )

    async def fake_run(agent, input):
        return FakeRunResult(final_output=fake_output)

    monkeypatch.setattr("agents.Runner.run", fake_run)

    result_path = propose_opportunities(
        batch_path,
        formats=["technical_explainer", "sales_asset", "video_script"],
        num_opportunities=3,
    )

    assert result_path == Path("corpus/opportunities/2026-07-19-agent-observability.md")
    text = result_path.read_text()

    # Exactly 1 opportunity was returned though 3 were requested -- confirms
    # propose_opportunities never pads a short model response back up to N.
    assert text.count("## Opportunity:") == 1
    assert "## Opportunity: Why silent agent failures demand real tracing" in text
    assert "- why it matters: Ties directly to the source's point about silent failures." in text
    assert (
        "- sources: ingest/sources/common-ai-agent-failures.md, "
        "ingest/sources/multi-agent-research-system.md" in text
    )
    assert "- suggested format: technical_explainer" in text
    assert "- idea score: 4/5" in text
    assert "strong outside-credibility hook, one clear takeaway" in text
    assert "- selected: false        <!-- human sets this to true to approve building it -->" in text
    assert (
        "- format (human-confirmed): <!-- leave blank to accept the suggestion, "
        "or write a different format -->" in text
    )
    assert (
        "- generated: false        <!-- the system sets this to true once a draft "
        "has been written; never edit by hand -->" in text
    )


def test_propose_opportunities_writes_empty_file_with_note_when_zero_pass_rubric(
    fake_project, monkeypatch, capsys
):
    batch_path = fake_project

    async def fake_run(agent, input):
        return FakeRunResult(final_output=opp_mod.OpportunityBatch(opportunities=[]))

    monkeypatch.setattr("agents.Runner.run", fake_run)

    result_path = propose_opportunities(
        batch_path,
        formats=["technical_explainer"],
        num_opportunities=3,
    )

    assert result_path.read_text() == ""
    captured = capsys.readouterr()
    assert "0 opportunities cleared" in captured.out


def test_propose_opportunities_clamps_to_hard_cap(fake_project, monkeypatch, capsys):
    batch_path = fake_project

    many = opp_mod.OpportunityBatch(
        opportunities=[
            opp_mod.Opportunity(
                title=f"Angle {i}",
                why_it_matters="reason",
                sources=["ingest/sources/common-ai-agent-failures.md"],
                suggested_format="technical_explainer",
                idea_score=3,
                idea_score_rationale="adequate but not distinctive",
            )
            for i in range(7)
        ]
    )

    async def fake_run(agent, input):
        return FakeRunResult(final_output=many)

    monkeypatch.setattr("agents.Runner.run", fake_run)

    result_path = propose_opportunities(
        batch_path,
        formats=["technical_explainer"],
        num_opportunities=7,
    )

    text = result_path.read_text()
    assert text.count("## Opportunity:") == MAX_OPPORTUNITIES
    captured = capsys.readouterr()
    assert "clamped --num-opportunities from 7 to 5" in captured.out


def test_propose_opportunities_rejects_unknown_format(fake_project):
    with pytest.raises(ValueError, match="Unknown format"):
        propose_opportunities(fake_project, formats=["not_a_real_format"], num_opportunities=3)
