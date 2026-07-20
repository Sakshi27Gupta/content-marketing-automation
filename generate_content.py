"""CLI entrypoint for the content-marketing-automation pipeline.

Subcommands: ingest (Module 1, implemented here), generate (Module 3, not
yet implemented), publish (Module 4, not yet implemented). See docs/PLAN.md
"Desired end state" for the full command-line contract this implements.
"""

from __future__ import annotations

import argparse
import sys

from dotenv import load_dotenv

load_dotenv()

from content_automation.formats import FORMATS
from content_automation.opportunities import MAX_OPPORTUNITIES, propose_opportunities
from ingest.fetch_source import ingest_sources

DEFAULT_NUM_OPPORTUNITIES = 3


def _parse_formats(raw: str | None) -> list[str]:
    """Validate --formats against FORMATS; unknown names fail immediately,
    before any downstream call, with the list of valid options.

    An empty or comma-only string (e.g. "" or ",") is treated the same as
    --formats being omitted entirely: it reads as "no preference" rather
    than a hard mistake, so it defaults to all formats instead of erroring
    or silently producing an empty list."""
    if raw is None:
        return list(FORMATS.keys())
    requested = [f.strip() for f in raw.split(",") if f.strip()]
    if not requested:
        return list(FORMATS.keys())
    unknown = [f for f in requested if f not in FORMATS]
    if unknown:
        valid = ", ".join(sorted(FORMATS.keys()))
        raise SystemExit(
            f"Unknown format(s): {', '.join(unknown)}. Valid options: {valid}"
        )
    return requested


def _clamp_num_opportunities(requested: int) -> int:
    """Cap at MAX_OPPORTUNITIES and floor at 1, printing a note if adjusted.
    Never fails."""
    if requested > MAX_OPPORTUNITIES:
        print(
            f"Note: --num-opportunities {requested} exceeds the cap of "
            f"{MAX_OPPORTUNITIES}; clamping to {MAX_OPPORTUNITIES}."
        )
        return MAX_OPPORTUNITIES
    if requested < 1:
        print(
            f"Note: --num-opportunities {requested} is below 1; using the "
            f"default of {DEFAULT_NUM_OPPORTUNITIES}."
        )
        return DEFAULT_NUM_OPPORTUNITIES
    return requested


def run_ingest(args: argparse.Namespace) -> int:
    formats = _parse_formats(args.formats)
    num_opportunities = _clamp_num_opportunities(args.num_opportunities)
    batch_path = ingest_sources(args.source, formats, num_opportunities)
    opportunities_path = propose_opportunities(batch_path, formats, num_opportunities)
    print(f"Batch manifest: {batch_path}")
    print(f"Opportunities file: {opportunities_path}")
    return 0


def run_generate(args: argparse.Namespace) -> int:
    from content_automation.generate import generate_drafts
    from content_automation.tracing import flush

    written = generate_drafts(output_dir=args.output)
    flush()
    if not written:
        print("No selected, ungenerated opportunities found.")
        return 0
    for path in written:
        print(path)
    return 0


def run_publish(args: argparse.Namespace) -> int:
    print("not yet implemented (Module 4)")
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="generate_content.py")
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest_parser = subparsers.add_parser(
        "ingest", help="Ingest one or more sources and propose opportunities"
    )
    ingest_parser.add_argument(
        "--source",
        action="append",
        required=True,
        help="A URL, file path, or inline text. Repeatable — pass it once per source.",
    )
    ingest_parser.add_argument(
        "--formats",
        default=None,
        help="Comma-separated subset of: " + ", ".join(FORMATS.keys()),
    )
    ingest_parser.add_argument(
        "--num-opportunities",
        type=int,
        default=DEFAULT_NUM_OPPORTUNITIES,
    )
    ingest_parser.set_defaults(func=run_ingest)

    generate_parser = subparsers.add_parser(
        "generate", help="Generate drafts for selected opportunities (Module 3)"
    )
    generate_parser.add_argument("--output", default="scratch/")
    generate_parser.set_defaults(func=run_generate)

    publish_parser = subparsers.add_parser(
        "publish", help="Publish approved drafts (Module 4)"
    )
    publish_parser.add_argument("--output", default="approved/")
    publish_parser.set_defaults(func=run_publish)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
