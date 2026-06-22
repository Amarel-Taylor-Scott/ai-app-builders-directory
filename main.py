"""AI App & Agent Builders Directory — CLI.

Search, filter, and export a curated registry of LLM-app / agent / workflow
builders, and regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import BUILDERS, Category, Builder


def _matches(b: Builder, query: str) -> bool:
    q = query.lower()
    hay = " ".join([b.name, b.org, b.category.value, b.license,
                    b.note, " ".join(b.tags)]).lower()
    return q in hay


def _to_dict(b: Builder) -> dict:
    out = asdict(b)
    out["category"] = b.category.value
    out["tags"] = list(b.tags)
    return out


def _source_glyph(b: Builder) -> str:
    if b.open_source:
        return "🟢"
    if b.license != "Proprietary":
        return "🔃"
    return "🔒"


def _print_table(builders: list[Builder]) -> None:
    if not builders:
        print("No builders matched.")
        return
    width = max(len(b.name) for b in builders)
    for b in sorted(builders, key=lambda b: (b.category.value, b.name.lower())):
        print(f"{_source_glyph(b)} {b.name.ljust(width)}  {b.org:<24} [{b.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    builders = list(BUILDERS)
    if args.category:
        builders = [b for b in builders if b.category.value == args.category]
    if args.open_source:
        builders = [b for b in builders if b.open_source]
    if args.proprietary:
        builders = [b for b in builders if not b.open_source]
    _print_table(builders)
    print(f"\n{len(builders)} builder(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    builders = [b for b in BUILDERS if _matches(b, args.query)]
    _print_table(builders)
    print(f"\n{len(builders)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for b in BUILDERS:
        counts[b.category.label] = counts.get(b.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(BUILDERS)} builders.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    oss = sum(1 for b in BUILDERS if b.open_source)
    src_avail = sum(1 for b in BUILDERS if not b.open_source and b.license != "Proprietary")
    print(f"builders:          {len(BUILDERS)}")
    print(f"open-source:       {oss}")
    print(f"source-available:  {src_avail}")
    print(f"proprietary:       {len(BUILDERS) - oss - src_avail}")
    print(f"categories:        {len({b.category for b in BUILDERS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(b) for b in BUILDERS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "org", "category", "open_source", "license", "url"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(BUILDERS)} builders).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"ai-app-builders-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="appbuild-dir", description="AI App & Agent Builders Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List builders")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--open-source", action="store_true", help="Only open-source builders")
    pl.add_argument("--proprietary", action="store_true", help="Only proprietary / source-available")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/org/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
