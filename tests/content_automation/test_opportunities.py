from content_automation.opportunities import propose_opportunities


def test_propose_opportunities_writes_zero_angle_file(tmp_path):
    batch_path = tmp_path / "batches" / "2026-07-19-some-post.md"
    batch_path.parent.mkdir(parents=True)
    batch_path.write_text(
        "---\nbatch_slug: 2026-07-19-some-post\n---\n\n"
        "## Sources\n- ingest/sources/some-post.md\n"
    )
    opportunities_dir = tmp_path / "opportunities"

    out_path = propose_opportunities(
        batch_path,
        ["technical_explainer", "sales_asset"],
        3,
        opportunities_dir=opportunities_dir,
    )

    assert out_path == opportunities_dir / "2026-07-19-some-post.md"
    text = out_path.read_text(encoding="utf-8")
    assert f"batch: {batch_path.as_posix()}" in text
    assert "formats_considered: technical_explainer,sales_asset" in text
    assert "num_opportunities_requested: 3" in text
    assert "## Opportunity:" not in text  # zero angles in Module 1


def test_propose_opportunities_creates_opportunities_dir(tmp_path):
    batch_path = tmp_path / "b.md"
    batch_path.write_text("dummy")
    opportunities_dir = tmp_path / "nested" / "opportunities"
    assert not opportunities_dir.exists()
    propose_opportunities(
        batch_path, ["technical_explainer"], 3, opportunities_dir=opportunities_dir
    )
    assert opportunities_dir.exists()
