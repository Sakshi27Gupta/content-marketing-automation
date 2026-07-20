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
"""

import asyncio
import glob
import os
import re
from datetime import date

from agents import Agent, Runner

from content_automation.text_utils import slugify_heading
from content_automation.tracing import configure_tracing

OPPORTUNITIES_GLOB = "corpus/opportunities/*.md"
VOICE_AND_STYLE_PATH = "skills/voice_and_style.md"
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


async def _generate_one(opp, confirmed_format, skill_path, output_dir):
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

    slug = slugify_heading(opp["title"])
    today = date.today().isoformat()
    format_dir = os.path.join(output_dir, confirmed_format)
    os.makedirs(format_dir, exist_ok=True)
    draft_path = os.path.join(format_dir, f"{today}-{slug}.md")

    opportunity_field = f"{opp['source_file']}#{opp['anchor']}"
    header = (
        "---\n"
        f"source: {opp['sources']}\n"
        f"opportunity: {opportunity_field}\n"
        f"format: {confirmed_format}\n"
        "approved: false\n"
        "---\n\n"
    )

    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(header + body + "\n")

    return draft_path


async def _generate_drafts_async(output_dir):
    from generate_content import FORMATS  # Module 1's single source of truth

    configure_tracing()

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
