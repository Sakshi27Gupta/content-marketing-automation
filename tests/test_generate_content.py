# tests/test_generate_content.py
from pathlib import Path

import pytest

import generate_content
from content_automation.formats import FORMATS


def test_build_parser_registers_three_subcommands():
    parser = generate_content.build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(["not_a_real_subcommand"])
    assert parser.parse_args(["generate"]).command == "generate"
    assert parser.parse_args(["publish"]).command == "publish"
    assert parser.parse_args(["ingest", "--source", "x"]).command == "ingest"


def test_generate_subcommand_not_yet_implemented(capsys):
    exit_code = generate_content.main(["generate"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "not yet implemented (Module 3)" in captured.out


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


def test_ingest_clamps_num_opportunities_above_cap(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    exit_code = generate_content.main(
        [
            "ingest",
            "--source", "A short inline note about agent tracing",
            "--num-opportunities", "9",
        ]
    )
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "clamping to 5" in captured.out


def test_ingest_writes_source_batch_and_opportunities_files(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    exit_code = generate_content.main(
        [
            "ingest",
            "--source", "A short inline note about agent tracing",
            "--formats", "technical_explainer,sales_asset",
            "--num-opportunities", "2",
        ]
    )
    captured = capsys.readouterr()
    assert exit_code == 0
    assert list(Path("ingest/sources").glob("*.md"))
    assert list(Path("ingest/batches").glob("*.md"))
    assert list(Path("corpus/opportunities").glob("*.md"))
    assert "Batch manifest:" in captured.out
    assert "Opportunities file:" in captured.out
