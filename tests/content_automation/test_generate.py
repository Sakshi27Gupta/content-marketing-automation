import textwrap

from content_automation.generate import parse_opportunities, _flip_generated


FIXTURE = textwrap.dedent("""\
    ## Opportunity: Why observability changes how teams ship AI features
    - why it matters: ties directly to the source's point about silent failures
    - sources: ingest/sources/some-post.md, ingest/sources/related-post.md
    - suggested format: technical_explainer
    - selected: true
    - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
    - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->

    ## Opportunity: The hidden cost of agent failures nobody logs
    - why it matters: pairs the Arize and Anthropic failure-mode material into one pain-point angle
    - sources: ingest/sources/arize-common-failures.md, ingest/sources/anthropic-multi-agent.md
    - suggested format: sales_asset
    - selected: true
    - format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->
    - generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->
    """)


def test_parse_opportunities_reads_both_blocks(tmp_path):
    path = tmp_path / "2026-07-19-demo.md"
    path.write_text(FIXTURE)

    opportunities = parse_opportunities(str(path))

    assert len(opportunities) == 2
    first, second = opportunities
    assert first["title"] == "Why observability changes how teams ship AI features"
    assert first["anchor"] == "why-observability-changes-how-teams-ship-ai-features"
    assert first["sources"] == "ingest/sources/some-post.md, ingest/sources/related-post.md"
    assert first["suggested_format"] == "technical_explainer"
    assert first["selected"] is True
    assert first["format_confirmed"] == ""
    assert first["generated"] is False
    assert second["suggested_format"] == "sales_asset"


def test_flip_generated_only_changes_target_block(tmp_path):
    path = tmp_path / "2026-07-19-demo.md"
    path.write_text(FIXTURE)

    _flip_generated(str(path), "why-observability-changes-how-teams-ship-ai-features")

    updated = path.read_text()
    opportunities = parse_opportunities(str(path))
    assert opportunities[0]["generated"] is True
    assert opportunities[1]["generated"] is False
    assert updated.count("- generated: false") == 1
    assert updated.count("- generated: true") == 1
