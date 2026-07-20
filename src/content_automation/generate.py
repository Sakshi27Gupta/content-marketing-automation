"""Module 3: generate one draft per selected, ungenerated opportunity.

Reads every file in corpus/opportunities/ (Module 2's output schema),
resolves each selected opportunity's confirmed output format against the
FORMATS dict in generate_content.py (Module 1), calls the matching
skills/generate_*.md skill through the OpenAI Agents SDK, and writes
scratch/<format>/<date>-<slug>.md. Flips that opportunity's `generated`
field to true in place once its draft has been written. Anchors are built
with the one shared slugify_heading() helper from
content_automation.text_utils — this file never defines its own slugify
implementation.

Before each draft is saved, two independent judge agents score it in
parallel — one against skills/voice_and_style.md, one against
skills/evaluate_persuasiveness.md (draft mode) — and their 1-5 scores plus
one-line summaries are written into the draft's valid-YAML `evaluation:`
header block. The judges never block or regenerate a draft; the scores are
advisory signals the human reads at review time.
"""

import asyncio
import glob
import os
import re
from datetime import date
from types import SimpleNamespace

from agents import Agent, Runner
from pydantic import BaseModel

from content_automation.text_utils import slugify_heading
from content_automation.tracing import configure_tracing

OPPORTUNITIES_GLOB = "corpus/opportunities/*.md"
VOICE_AND_STYLE_PATH = "skills/voice_and_style.md"
PERSUASIVENESS_SKILL_PATH = "skills/evaluate_persuasiveness.md"
PUBLISHED_DIR = "corpus/published"

_OPPORTUNITY_BLOCK_RE = re.compile(r"(?ms)^## Opportunity: .*?(?=^## Opportunity: |\Z)")


def _strip_comment(value):
    return value.split("<!--")[0].strip()


def parse_opportunities(path):
    """Parse one corpus/opportunities/<date>-<slug>.md file (Module 2's
    checklist schema) into a list of dicts, one per '## Opportunity:' block.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    opportunities = []
    for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
        block = match.group(0)
        heading_line, _, body = block.partition("\n")
        title = heading_line[len("## Opportunity: "):].strip()

        def field(pattern):
            m = re.search(pattern, body)
            return _strip_comment(m.group(1)) if m else ""

        why_it_matters = field(r"(?m)^-\s*why it matters:\s*(.*)$")
        sources = field(r"(?m)^-\s*sources:\s*(.*)$")
        suggested_format = field(r"(?m)^-\s*suggested format:\s*(.*)$")
        selected = field(r"(?m)^-\s*selected:\s*(\w+)") == "true"
        format_confirmed = field(r"(?m)^-\s*format \(human-confirmed\):\s*(.*)$")
        generated = field(r"(?m)^-\s*generated:\s*(\w+)") == "true"

        opportunities.append(
            {
                "title": title,
                "anchor": slugify_heading(title),
                "why_it_matters": why_it_matters,
                "sources": sources,
                "suggested_format": suggested_format,
                "selected": selected,
                "format_confirmed": format_confirmed,
                "generated": generated,
                "source_file": path,
            }
        )
    return opportunities


def _flip_generated(path, anchor):
    """Set '- generated: false' to '- generated: true' for exactly the
    opportunity block whose slugified heading matches `anchor`, leaving
    every other block in the file untouched.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    for match in _OPPORTUNITY_BLOCK_RE.finditer(text):
        block = match.group(0)
        heading_line = block.split("\n", 1)[0]
        title = heading_line[len("## Opportunity: "):].strip()
        if slugify_heading(title) == anchor:
            new_block = re.sub(
                r"(?m)^(-\s*generated:\s*)false(.*)$",
                r"\1true\2",
                block,
                count=1,
            )
            text = text[: match.start()] + new_block + text[match.end():]
            break

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class Evaluation(BaseModel):
    """One judge's verdict on a finished draft: a 1-5 score and a one-line summary."""

    score: int
    summary: str


_VOICE_JUDGE_PREAMBLE = (
    "You are an independent editorial judge. You did NOT write the draft below and "
    "must not rewrite it. Score how well it adheres to the fixed voice-and-style "
    "rules that follow -- tone, sentence rhythm, the banned-word list, "
    "evidence-over-assertion, and the shared formatting rules. Return an integer "
    "score from 1 (off-voice) to 5 (indistinguishable from the target voice) and one "
    "specific, diagnostic one-line summary naming the single strongest or weakest "
    "point. Do not restate the number in words.\n\n"
    "# Voice and style rules (your rubric)\n\n"
)

_PERSUASIVENESS_JUDGE_PREAMBLE = (
    "You are an independent judge scoring a FINISHED draft in draft mode. You did "
    "not write it; do not assume it is good because it exists. Apply the rubric that "
    "follows and return one integer score from 1 to 5 and one specific, diagnostic "
    "one-line summary. Do not restate the number in words.\n\n"
)


async def _judge(agent_name, instructions, judge_prompt):
    """Run one judge agent over a draft and return its verdict.

    The judges are advisory and must never block a draft from being saved, so a
    judge failure returns a fallback verdict with a null score (rendered as YAML
    `null`) instead of letting the exception propagate and discard the
    already-generated draft.
    """
    agent = Agent(name=agent_name, instructions=instructions, output_type=Evaluation)
    try:
        result = await Runner.run(agent, judge_prompt)
        return result.final_output
    except Exception as exc:  # noqa: BLE001 - any judge error must not lose the draft
        return SimpleNamespace(
            score=None,
            summary=f"evaluation unavailable ({type(exc).__name__})",
        )


async def _evaluate_draft(body, confirmed_format, opp, voice_and_style, sources_block):
    """Run the voice-and-style and persuasiveness judges in parallel over one
    finished draft, independently of the writer. Returns
    {"voice_and_style": Evaluation, "persuasiveness": Evaluation}.
    """
    with open(PERSUASIVENESS_SKILL_PATH, "r", encoding="utf-8") as f:
        persuasiveness_rubric = f.read()

    judge_prompt = (
        "# Draft to evaluate\n\n"
        f"Format: {confirmed_format}\n"
        f"Opportunity: {opp['title']}\n"
        f"Why it matters: {opp['why_it_matters']}\n\n"
        f"## Source material the draft was written from\n\n{sources_block}\n\n"
        f"## The draft\n\n{body}\n"
    )

    voice_eval, persuasiveness_eval = await asyncio.gather(
        _judge(
            "judge-voice-and-style",
            _VOICE_JUDGE_PREAMBLE + voice_and_style,
            judge_prompt,
        ),
        _judge(
            "judge-persuasiveness",
            _PERSUASIVENESS_JUDGE_PREAMBLE + persuasiveness_rubric,
            judge_prompt,
        ),
    )
    return {"voice_and_style": voice_eval, "persuasiveness": persuasiveness_eval}


def _yaml_dq(text):
    """Collapse to one line and escape for a YAML double-quoted scalar."""
    collapsed = " ".join(str(text).split())
    return collapsed.replace("\\", "\\\\").replace('"', '\\"')


def _render_score(score):
    """Render a judge score as a YAML scalar: an int clamped to 1-5, or `null`
    when the judge failed and produced no score."""
    if score is None:
        return "null"
    return str(max(1, min(5, score)))


def _build_header(opp, confirmed_format, evaluation):
    """Assemble the draft's YAML frontmatter, including the two judge scores.

    The whole block is valid YAML (summaries are double-quoted and escaped) so
    Module 4's publish step can parse the scores instead of scraping prose.
    """
    opportunity_field = f"{opp['source_file']}#{opp['anchor']}"
    vs = evaluation["voice_and_style"]
    ps = evaluation["persuasiveness"]
    return (
        "---\n"
        f"source: {opp['sources']}\n"
        f"opportunity: {opportunity_field}\n"
        f"format: {confirmed_format}\n"
        "approved: false  # human sets this to true to publish it\n"
        "evaluation:\n"
        "  # scores are 1-5, written by the system's judges; informational for the human reviewer\n"
        "  voice_and_style:\n"
        f"    score: {_render_score(vs.score)}\n"
        f'    summary: "{_yaml_dq(vs.summary)}"\n'
        "  persuasiveness:\n"
        f"    score: {_render_score(ps.score)}\n"
        f'    summary: "{_yaml_dq(ps.summary)}"\n'
        "---\n\n"
    )


async def _generate_one(opp, confirmed_format, skill_path, output_dir):
    configure_tracing()

    with open(VOICE_AND_STYLE_PATH, "r", encoding="utf-8") as f:
        voice_and_style = f.read()
    with open(skill_path, "r", encoding="utf-8") as f:
        format_skill = f.read()

    source_paths = [s.strip() for s in opp["sources"].split(",") if s.strip()]
    source_blocks = []
    for source_path in source_paths:
        with open(source_path, "r", encoding="utf-8") as f:
            source_blocks.append(f"### {source_path}\n\n{f.read()}")
    sources_block = "\n\n".join(source_blocks)

    published_blocks = []
    if os.path.isdir(PUBLISHED_DIR):
        for pub_path in sorted(glob.glob(os.path.join(PUBLISHED_DIR, "*.md"))):
            with open(pub_path, "r", encoding="utf-8") as f:
                published_blocks.append(f"### {pub_path}\n\n{f.read()}")
    published_block = (
        "\n\n".join(published_blocks) if published_blocks else "(nothing published yet)"
    )

    instructions = f"{voice_and_style}\n\n---\n\n{format_skill}"
    prompt = (
        f"# Opportunity: {opp['title']}\n\n"
        f"Why it matters: {opp['why_it_matters']}\n\n"
        f"## Source material\n\n{sources_block}\n\n"
        f"## Previously published pieces (voice/consistency reference)\n\n{published_block}\n\n"
        "Write the body of the draft now, following the format skill's structure "
        "exactly. Do not include the '---' YAML frontmatter header — that is "
        "added separately by the caller."
    )

    agent = Agent(name=f"generate-{confirmed_format}", instructions=instructions)
    result = await Runner.run(agent, prompt)
    body = result.final_output.strip()

    evaluation = await _evaluate_draft(
        body=body,
        confirmed_format=confirmed_format,
        opp=opp,
        voice_and_style=voice_and_style,
        sources_block=sources_block,
    )

    slug = slugify_heading(opp["title"])
    today = date.today().isoformat()
    format_dir = os.path.join(output_dir, confirmed_format)
    os.makedirs(format_dir, exist_ok=True)
    draft_path = os.path.join(format_dir, f"{today}-{slug}.md")

    header = _build_header(opp, confirmed_format, evaluation)

    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(header + body + "\n")

    return draft_path


async def _generate_drafts_async(output_dir):
    from generate_content import FORMATS  # Module 1's single source of truth

    written = []
    for opp_path in sorted(glob.glob(OPPORTUNITIES_GLOB)):
        for opp in parse_opportunities(opp_path):
            if not opp["selected"] or opp["generated"]:
                continue

            confirmed_format = opp["format_confirmed"] or opp["suggested_format"]
            if confirmed_format not in FORMATS:
                raise ValueError(
                    f"Unknown format {confirmed_format!r} for opportunity "
                    f"{opp['title']!r} in {opp_path}. Valid formats: "
                    f"{sorted(FORMATS)}"
                )

            skill_path = FORMATS[confirmed_format]
            draft_path = await _generate_one(opp, confirmed_format, skill_path, output_dir)
            _flip_generated(opp_path, opp["anchor"])
            written.append(draft_path)

    return written


def generate_drafts(output_dir="scratch/"):
    """Scan corpus/opportunities/ for selected, ungenerated opportunities and
    write one scratch/<format>/<date>-<slug>.md draft per entry (Module 3's
    entry point, called by generate_content.py's `generate` subcommand).
    """
    return asyncio.run(_generate_drafts_async(output_dir))
