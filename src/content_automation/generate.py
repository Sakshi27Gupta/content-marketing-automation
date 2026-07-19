"""Module 3: parse corpus/opportunities/*.md (Module 2's checklist schema).

generate_drafts(), the orchestration entry point that calls the OpenAI
Agents SDK, is added in a later task — this file starts with just the
deterministic parsing and in-place field-flip logic. Anchors are built
with the one shared slugify_heading() helper from
content_automation.text_utils — this file never defines its own slugify
implementation.
"""

import re

from content_automation.text_utils import slugify_heading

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
