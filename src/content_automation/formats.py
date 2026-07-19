"""Registry of content formats this system knows how to generate.

Single source of truth for format names used anywhere in the system: the
`ingest --formats` CLI flag (generate_content.py), the identify_opportunities
skill's "suggested format" field (Module 2), and the `generate` command's
dispatch to a generation skill (Module 3). A format name that is not a key
in this dict is invalid everywhere, immediately — see docs/PLAN.md's Module 2
section for why this table is the only place format names are defined.
"""

FORMATS: dict[str, str] = {
    "technical_explainer": "skills/generate_technical_explainer.md",
    "sales_asset": "skills/generate_sales_asset.md",
    "video_script": "skills/generate_video_script.md",
}
