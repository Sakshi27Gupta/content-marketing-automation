"""Propose content opportunities from an ingested batch.

Module 1 defines the minimal, real seam this function fills: given a batch
manifest, it writes a corpus/opportunities/<batch-slug>.md file containing
zero angles. Module 2's `identify_opportunities` skill (skills/
identify_opportunities.md) replaces this function's *body* with an actual
LLM call that reads the batch's sources plus corpus/strategy/ and proposes
real angles — the file path convention and the (batch_path, formats,
num_opportunities, opportunities_dir) call signature defined here do not
change.
"""

from __future__ import annotations

from pathlib import Path

OPPORTUNITIES_DIR = Path("corpus/opportunities")


def propose_opportunities(
    batch_path: Path,
    formats: list[str],
    num_opportunities: int,
    opportunities_dir: Path = OPPORTUNITIES_DIR,
) -> Path:
    """Write corpus/opportunities/<batch-slug>.md for one ingested batch.

    This Module 1 implementation always proposes zero angles — see the
    module docstring. `batch_path` is expected to be the Path returned by
    `ingest.fetch_source.ingest_sources`.
    """
    opportunities_dir.mkdir(parents=True, exist_ok=True)
    batch_slug = Path(batch_path).stem
    out_path = opportunities_dir / f"{batch_slug}.md"
    lines = [
        "---",
        f"batch: {Path(batch_path).as_posix()}",
        f"formats_considered: {','.join(formats)}",
        f"num_opportunities_requested: {num_opportunities}",
        "---",
        "",
        f"# Opportunities for batch {batch_slug}",
        "",
        "<!-- Module 1 stub: zero angles proposed. Module 2's",
        "     identify_opportunities skill populates this file with real angles. -->",
        "",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path
