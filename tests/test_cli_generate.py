import argparse

import generate_content
from content_automation import generate as generate_module
from content_automation import tracing as tracing_module


def test_run_generate_prints_written_paths(monkeypatch, capsys):
    monkeypatch.setattr(
        generate_module,
        "generate_drafts",
        lambda output_dir: [f"{output_dir}/technical_explainer/2026-07-19-demo.md"],
    )
    monkeypatch.setattr(tracing_module, "flush", lambda: None)

    args = argparse.Namespace(output="scratch")
    result = generate_content.run_generate(args)

    captured = capsys.readouterr()
    assert captured.out.strip() == "scratch/technical_explainer/2026-07-19-demo.md"
    assert result == 0


def test_run_generate_prints_message_when_nothing_selected(monkeypatch, capsys):
    monkeypatch.setattr(generate_module, "generate_drafts", lambda output_dir: [])
    monkeypatch.setattr(tracing_module, "flush", lambda: None)

    args = argparse.Namespace(output="scratch")
    result = generate_content.run_generate(args)

    captured = capsys.readouterr()
    assert "No selected, ungenerated opportunities found." in captured.out
    assert result == 0
