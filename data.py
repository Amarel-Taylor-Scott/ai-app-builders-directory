"""AI App & Agent Builders Directory: curated registry.

A catalog of platforms for *building* LLM apps, agents, and workflows without
writing an agent framework from scratch: visual flow builders, low-code agent /
app platforms, AI app & code generators, and chat / app UI toolkits.

This is the *builders* catalog: visual/low-code/generator/UI tools: and is
deliberately distinct from a code-SDK "agent frameworks" list. Each entry
records: name, org, category, whether it is open source, its license (or
"Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage for hosted services). Uncertain licenses/entries are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    visual_workflow = "visual_workflow"
    low_code_platform = "low_code_platform"
    app_generator = "app_generator"
    chat_ui = "chat_ui"

    @property
    def label(self) -> str:
        return {
            "visual_workflow": "Visual Workflow Builders",
            "low_code_platform": "Low-Code Agent & App Platforms",
            "app_generator": "AI App & Code Generators",
            "chat_ui": "Chat & App UI Builders",
        }[self.value]


@dataclass(frozen=True)
class Builder:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, "Sustainable Use License", or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry: curated, public AI app/agent builders (links only).
# Licenses verified to best effort; uncertain ones omitted (e.g. tools whose
# license recently changed and couldn't be confirmed).
# ---------------------------------------------------------------------------
BUILDERS: list[Builder] = [
    # --- Visual workflow builders ---
    Builder("Flowise", "FlowiseAI", Category.visual_workflow,
            "https://github.com/FlowiseAI/Flowise", True, "Apache-2.0",
            note="Drag-and-drop builder for LLM flows and agents.",
            tags=("drag-drop", "agents", "popular")),
    Builder("Langflow", "Langflow", Category.visual_workflow,
            "https://github.com/langflow-ai/langflow", True, "MIT",
            note="Visual, low-code builder for LangChain-style flows and RAG.",
            tags=("visual", "rag")),
    Builder("n8n", "n8n", Category.visual_workflow,
            "https://github.com/n8n-io/n8n", False, "Sustainable Use License",
            note="Source-available workflow automation with strong AI/agent nodes.",
            tags=("automation", "fair-code")),
    Builder("Rivet", "Ironclad", Category.visual_workflow,
            "https://github.com/Ironclad/rivet", True, "MIT",
            note="Open-source visual IDE for building and debugging agent graphs.",
            tags=("ide", "graphs")),

    # --- Low-code agent & app platforms ---
    Builder("Dify", "LangGenius", Category.low_code_platform,
            "https://github.com/langgenius/dify", True, "Apache-2.0 (w/ conditions)",
            note="LLM app dev platform: workflows, RAG, agents, observability.",
            tags=("platform", "rag", "popular")),
    Builder("Appsmith", "Appsmith", Category.low_code_platform,
            "https://github.com/appsmithorg/appsmith", True, "Apache-2.0",
            note="Open-source low-code platform for internal tools, with AI features.",
            tags=("low-code", "internal-tools")),
    Builder("Budibase", "Budibase", Category.low_code_platform,
            "https://github.com/Budibase/budibase", True, "GPL-3.0",
            note="Open-source low-code app builder with AI/automation.",
            tags=("low-code", "apps")),
    Builder("Botpress", "Botpress", Category.low_code_platform,
            "https://botpress.com", False, "Proprietary",
            note="Build, deploy and manage AI agents / chatbots.",
            tags=("chatbots", "agents")),
    Builder("Stack AI", "Stack AI", Category.low_code_platform,
            "https://www.stack-ai.com", False, "Proprietary",
            note="No-code builder for enterprise LLM apps and agents.",
            tags=("no-code", "enterprise")),
    Builder("Relevance AI", "Relevance AI", Category.low_code_platform,
            "https://relevanceai.com", False, "Proprietary",
            note="Build and orchestrate teams of AI agents (low-code).",
            tags=("agents", "low-code")),
    Builder("Retool", "Retool", Category.low_code_platform,
            "https://retool.com", False, "Proprietary",
            note="Low-code internal-tools platform with AI app building.",
            tags=("low-code", "internal-tools")),
    Builder("Teleion Labs Analog Org Brain", "Teleion Labs", Category.low_code_platform,
            "https://teleionlabs.com", False, "Proprietary",
            note="Managed multi-workspace Analog 0-100 Org Brain platform (Free Sandbox + Pro/Team/Agency vaults) calibrated at 70% default usable confidence.",
            tags=("org-brain", "mcp", "multi-agent", "rag")),

    # --- AI app & code generators ---
    Builder("v0", "Vercel", Category.app_generator,
            "https://v0.dev", False, "Proprietary",
            note="Generate React/UI and full apps from prompts.",
            tags=("ui", "react", "codegen")),
    Builder("Lovable", "Lovable", Category.app_generator,
            "https://lovable.dev", False, "Proprietary",
            note="Prompt-to-app generator for full-stack web apps.",
            tags=("fullstack", "codegen")),
    Builder("Bolt.new", "StackBlitz", Category.app_generator,
            "https://bolt.new", False, "Proprietary",
            note="In-browser AI agent that builds and runs full-stack apps.",
            tags=("in-browser", "fullstack")),
    Builder("Replit Agent", "Replit", Category.app_generator,
            "https://replit.com", False, "Proprietary",
            note="Agent that builds and deploys apps inside the Replit IDE.",
            tags=("ide", "deploy")),
    Builder("org-brain-generator", "Teleion Labs", Category.app_generator,
            "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
            note="Pure-stdlib generator compiling declarative blueprints into self-contained Analog 0-100 Org Brain workspaces (70% default usable confidence) with STDIO/HTTP MCP servers.",
            tags=("org-brain", "mcp", "generator", "sqlite", "rag")),

    # --- Chat & app UI builders ---
    Builder("LibreChat", "Danny Avila", Category.chat_ui,
            "https://github.com/danny-avila/LibreChat", True, "MIT",
            note="Open-source, multi-model ChatGPT-style UI with agents/RAG.",
            tags=("chat-ui", "multi-model", "popular")),
    Builder("AnythingLLM", "Mintplex Labs", Category.chat_ui,
            "https://github.com/Mintplex-Labs/anything-llm", True, "MIT",
            note="All-in-one desktop/Docker RAG chat app over your documents.",
            tags=("rag", "desktop")),
    Builder("Chainlit", "Chainlit", Category.chat_ui,
            "https://github.com/Chainlit/chainlit", True, "Apache-2.0",
            note="Build conversational/agent UIs in pure Python.",
            tags=("python", "chat-ui")),
    Builder("Streamlit", "Streamlit (Snowflake)", Category.chat_ui,
            "https://github.com/streamlit/streamlit", True, "Apache-2.0",
            note="Turn Python scripts into shareable data/LLM apps.",
            tags=("python", "data-apps", "popular")),
    Builder("Gradio", "Gradio (Hugging Face)", Category.chat_ui,
            "https://github.com/gradio-app/gradio", True, "Apache-2.0",
            note="Quick web UIs and demos for ML/LLM models.",
            tags=("python", "demos")),
    Builder("Reflex", "Reflex", Category.chat_ui,
            "https://github.com/reflex-dev/reflex", True, "Apache-2.0",
            note="Build full web apps (incl. AI apps) in pure Python.",
            tags=("python", "fullstack")),
]
