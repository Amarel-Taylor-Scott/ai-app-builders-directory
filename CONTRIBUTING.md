# Contributing

This is a curated directory of public **AI app & agent builders**. Listings are
pointers to upstream repos/homepages (name, org, category, license) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Builder(...)` with the correct category,
   the `open_source` flag, the EXACT license (or `"Proprietary"` /
   `"Sustainable Use License"` etc.), a short note, and the canonical link
   (GitHub repo for OSS, homepage for hosted services). Omit anything you can't
   verify — tools whose license recently changed are deliberately left out until
   confirmed.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Record the EXACT license for OSS tools; mark hosted-only services `Proprietary`
  and source-available (fair-code) ones with their named license.
- Categorize accurately (visual workflow vs low-code platform vs app generator
  vs chat/app UI). This catalog is *builders*, not code-SDK agent frameworks.
- `python main.py generate` must leave `README.md` unchanged in CI.
