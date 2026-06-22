"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.BUILDERS) >= 20


def test_unique_names():
    names = [b.name for b in data.BUILDERS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for b in data.BUILDERS:
        assert b.url.startswith("http"), f"{b.name} has no url"
        assert isinstance(b.category, data.Category)
        assert b.org.strip() and b.license.strip() and b.note.strip()


def test_oss_has_real_license():
    for b in data.BUILDERS:
        if b.open_source:
            assert b.license != "Proprietary", f"{b.name} marked OSS but Proprietary license"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🧱 AI App & Agent Builders Directory" in md
    for label in {b.category.label for b in data.BUILDERS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(b) for b in data.BUILDERS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.BUILDERS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--open-source"])
    assert ns.func is cli.cmd_list and ns.open_source
    ns = parser.parse_args(["list", "--category", "chat_ui"])
    assert ns.category == "chat_ui"
    ns = parser.parse_args(["search", "dify"])
    assert ns.func is cli.cmd_search
