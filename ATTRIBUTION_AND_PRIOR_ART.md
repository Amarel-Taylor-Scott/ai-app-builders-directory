# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party source code or assets are copied or vendored into this repository; each catalogued project or service remains governed by its own upstream license and trademark terms.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Software License Identification | Linux Foundation / SPDX Workgroup | SPDX License List & OSI Open-Source Definition | Exact OSI open-source vs source-available vs proprietary classification in `data.py` and `report.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Deterministic JSON and RFC 4180 CSV export in `main.py` (`cmd_export`). |
| Declarative Agent & Context Interoperability | Model Context Protocol (MCP) & declarative graph conventions | Public STDIO / HTTP JSON-RPC MCP specifications | Catalog taxonomy separating visual workflow graphs, low-code platforms, workspace generators, and UI layers in `data.py`. |

Please report any license metadata correction or attribution request via the repository issue tracker.
