"""Module 2: propose content opportunities from an ingested batch.

Reads the batch manifest written by Module 1's write_batch_manifest()
(ingest/batches/<date>-<slug>.md), the strategy docs in corpus/strategy/*.md,
and skills/identify_opportunities.md, then calls the OpenAI Agents SDK to
propose content angles. Writes the result to corpus/opportunities/<date>-<slug>.md
in the checklist schema from docs/PLAN.md.

This replaces ONLY the function body of Module 1's propose_opportunities
(src/content_automation/opportunities.py, Task 5 of Module 1's plan) — the
signature, parameter names, and types are Module 1's and never change here.
"""

from __future__ import annotations

import asyncio
import re
from pathlib import Path

from pydantic import BaseModel

from content_automation.formats import FORMATS
from content_automation.tracing import configure_tracing, flush

SKILL_PATH = Path("skills/identify_opportunities.md")
PERSUASIVENESS_SKILL_PATH = Path("skills/evaluate_persuasiveness.md")
STRATEGY_DIR = Path("corpus/strategy")
OPPORTUNITIES_DIR = Path("corpus/opportunities")
MAX_OPPORTUNITIES = 5


class Opportunity(BaseModel):
    title: str
    why_it_matters: str
    sources: list[str]
    suggested_format: str
    idea_score: int  # 1-5, advisory persuasiveness/shareworthiness score for the angle
    idea_score_rationale: str  # one-line justification, tied to the persuasiveness rubric


class OpportunityBatch(BaseModel):
    opportunities: list[Opportunity]


def _parse_batch_manifest(batch_path: Path) -> tuple[str, list[str]]:
    """Returns (raw_manifest_text, source_paths) read from the Module 1 batch
    manifest: YAML frontmatter (batch_slug, created_at, formats,
    num_opportunities — there is no 'date' field) followed by a '## Sources'
    section listing '- ingest/sources/<slug>.md' lines.
    """
    text = Path(batch_path).read_text()
    source_paths = re.findall(r"^- (ingest/sources/\S+\.md)\s*$", text, flags=re.MULTILINE)
    return text, source_paths


def _read_strategy_docs() -> str:
    parts = []
    for path in sorted(STRATEGY_DIR.glob("*.md")):
        parts.append(f"### {path}\n\n{path.read_text()}")
    return "\n\n".join(parts)


def propose_opportunities(
    batch_path: Path,
    formats: list[str],
    num_opportunities: int,
    opportunities_dir: Path = OPPORTUNITIES_DIR,
) -> Path:
    """Reads the batch manifest at batch_path plus corpus/strategy/*.md, calls
    the identify_opportunities skill via the OpenAI Agents SDK, and writes
    corpus/opportunities/<date>-<slug>.md (same basename as batch_path).

    Returns the Path written (e.g.
    Path("corpus/opportunities/2026-07-19-agent-observability.md")). Signature
    is Module 1's exact real signature (Task 5 of Module 1's plan) — this
    function only replaces the body Module 1 left as a zero-angle stub.
    """
    configure_tracing()

    invalid = [f for f in formats if f not in FORMATS]
    if invalid:
        raise ValueError(
            f"Unknown format(s) passed to propose_opportunities: {invalid}. "
            f"Valid options: {sorted(FORMATS)}"
        )

    clamped = min(num_opportunities, MAX_OPPORTUNITIES)
    if num_opportunities > MAX_OPPORTUNITIES:
        print(
            f"Note: clamped --num-opportunities from {num_opportunities} to "
            f"{MAX_OPPORTUNITIES} (hard cap)."
        )

    batch_text, source_paths = _parse_batch_manifest(batch_path)
    source_texts = [
        f"### {source_path}\n\n{Path(source_path).read_text()}"
        for source_path in source_paths
    ]
    strategy_text = _read_strategy_docs()
    skill_instructions = SKILL_PATH.read_text()
    persuasiveness_rubric = PERSUASIVENESS_SKILL_PATH.read_text()
    combined_instructions = (
        f"{skill_instructions}\n\n---\n\n"
        "# Persuasiveness rubric (apply in idea mode to score every angle you "
        "propose)\n\n"
        f"{persuasiveness_rubric}"
    )

    user_message = (
        f"## Batch manifest ({Path(batch_path).as_posix()})\n\n{batch_text}\n\n"
        f"## Sources\n\n{chr(10).join(source_texts)}\n\n"
        f"## Strategy reference\n\n{strategy_text}\n\n"
        f"## Constraints for this run\n\n"
        f"Allowed formats: {', '.join(formats)}\n"
        f"Number of opportunities to propose: up to {clamped}\n"
    )

    from agents import Agent, Runner

    agent = Agent(
        name="identify-opportunities",
        instructions=combined_instructions,
        output_type=OpportunityBatch,
    )
    result = asyncio.run(Runner.run(agent, input=user_message))
    proposed: OpportunityBatch = result.final_output

    opportunities_dir.mkdir(parents=True, exist_ok=True)
    output_path = opportunities_dir / Path(batch_path).name

    blocks = []
    for opp in proposed.opportunities[:clamped]:
        idea_score = max(1, min(5, opp.idea_score))
        rationale = " ".join(opp.idea_score_rationale.split())
        blocks.append(
            f"## Opportunity: {opp.title}\n"
            f"- why it matters: {opp.why_it_matters}\n"
            f"- sources: {', '.join(opp.sources)}\n"
            f"- suggested format: {opp.suggested_format}\n"
            f"- idea score: {idea_score}/5 — {rationale}\n"
            f"- selected: false        <!-- human sets this to true to approve building it -->\n"
            f"- format (human-confirmed): <!-- leave blank to accept the suggestion, or write a different format -->\n"
            f"- generated: false        <!-- the system sets this to true once a draft has been written; never edit by hand -->\n"
        )

    if not blocks:
        print(
            "Note: 0 opportunities cleared the specificity/timeliness/provability "
            "rubric for this batch -- the opportunities file was written empty."
        )
    output_path.write_text("\n".join(blocks))
    flush()
    return output_path
