# tests/test_generate_content.py
from pathlib import Path

import pytest

import generate_content
from content_automation import generate as generate_module
from content_automation import tracing as tracing_module
from content_automation.formats import FORMATS


def test_build_parser_registers_three_subcommands():
    parser = generate_content.build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(["not_a_real_subcommand"])
    assert parser.parse_args(["generate"]).command == "generate"
    assert parser.parse_args(["publish"]).command == "publish"
    assert parser.parse_args(["ingest", "--source", "x"]).command == "ingest"


def test_generate_subcommand_wires_to_generate_drafts(monkeypatch, capsys):
    # Task 11 replaced the Module 1 stub for `generate`; this test now
    # verifies the real func-based dispatch reaches generate_drafts() rather
    # than asserting the superseded "not yet implemented" stub message.
    monkeypatch.setattr(
        generate_module,
        "generate_drafts",
        lambda output_dir: [f"{output_dir}technical_explainer/2026-07-19-demo.md"],
    )
    monkeypatch.setattr(tracing_module, "flush", lambda: None)

    exit_code = generate_content.main(["generate"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "scratch/technical_explainer/2026-07-19-demo.md" in captured.out


def test_publish_subcommand_not_yet_implemented(capsys):
    exit_code = generate_content.main(["publish"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "not yet implemented (Module 4)" in captured.out


def test_ingest_rejects_unknown_format():
    with pytest.raises(SystemExit) as exc_info:
        generate_content.main(
            ["ingest", "--source", "hello there", "--formats", "not_a_real_format"]
        )
    assert "Unknown format(s): not_a_real_format" in str(exc_info.value)


def test_parse_formats_empty_string_defaults_to_all_formats():
    assert generate_content._parse_formats("") == list(FORMATS.keys())


def test_parse_formats_commas_only_defaults_to_all_formats():
    assert generate_content._parse_formats(",,") == list(FORMATS.keys())


def test_clamp_num_opportunities_floors_zero_to_default(capsys):
    result = generate_content._clamp_num_opportunities(0)
    captured = capsys.readouterr()
    assert result == generate_content.DEFAULT_NUM_OPPORTUNITIES
    assert "below 1" in captured.out


def test_clamp_num_opportunities_floors_negative_to_default(capsys):
    result = generate_content._clamp_num_opportunities(-3)
    captured = capsys.readouterr()
    assert result == generate_content.DEFAULT_NUM_OPPORTUNITIES
    assert "below 1" in captured.out


def test_ingest_wiring_uses_mocked_ingest_sources_and_propose_opportunities(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.chdir(tmp_path)

    def fake_ingest_sources(sources, formats, num_opportunities):
        path = Path("ingest/batches/2026-07-19-note.md")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            "batch_slug: 2026-07-19-note\n"
            "created_at: 2026-07-19T19:44:23Z\n"
            f"formats: {','.join(formats)}\n"
            f"num_opportunities: {num_opportunities}\n"
            "---\n\n"
            "## Sources\n- ingest/sources/note.md\n"
        )
        return path

    calls = {}

    def fake_propose_opportunities(batch_path, formats, num_opportunities):
        calls["batch_path"] = batch_path
        calls["formats"] = formats
        calls["num_opportunities"] = num_opportunities
        out = Path("corpus/opportunities/2026-07-19-note.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("## Opportunity: Test\n")
        return out

    # Patch the names bound inside generate_content's own namespace, not the
    # source modules — see the "Interfaces" note above.
    monkeypatch.setattr(generate_content, "ingest_sources", fake_ingest_sources)
    monkeypatch.setattr(generate_content, "propose_opportunities", fake_propose_opportunities)

    exit_code = generate_content.main(
        ["ingest", "--source", "some pasted note", "--num-opportunities", "9"]
    )

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "corpus/opportunities/2026-07-19-note.md" in captured.out
    assert "clamping to 5" in captured.out  # run_ingest clamps 9 down to the hard cap
    assert calls["batch_path"] == Path("ingest/batches/2026-07-19-note.md")
    assert calls["num_opportunities"] == 5
    assert calls["formats"] == ["technical_explainer", "sales_asset", "video_script"]
