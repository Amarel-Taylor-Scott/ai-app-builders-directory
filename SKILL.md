---
name: ai-app-builders-directory
description: Pure-stdlib curated directory and CLI for AI app and agent builders across visual workflow builders, low-code agent platforms, declarative app/workspace generators, and chat UI toolkits.
---

# ai-app-builders-directory

Use this skill to list, filter (by category or OSI open-source license), search, export, and regenerate the curated directory of AI app and agent builders (`appbuild-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Builder` record captures `name`, `org`, `category` (`visual_workflow`, `low_code_platform`, `app_generator`, `chat_ui`), `url`, OSI `open_source` boolean, verified `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all AI app builders or filter open-source / category subsets
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category app_generator
python3 main.py list --category low_code_platform

# 2. Search across builder names, organizations, capabilities, and tags
python3 main.py search org-brain
python3 main.py search rag
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/ai_app_builders.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When wiring generated AI apps or multi-agent workflows (`org-brain-generator`, `Teleion Labs Analog Org Brain`, `Dify`, `Langflow`, `LibreChat`) to organizational memory, represent every retrieved document, symbol, and context signal on continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention scales calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), retaining sub-`70%` signals in the analog manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
