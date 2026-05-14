"""Built-in skill definitions for well-known external AI tools."""
from __future__ import annotations
from nano_skill.skill import Skill

BUILTIN_SKILLS = [

    # ── Claude Code ───────────────────────────────────────────────────────────
    Skill(
        skill_id="claude-code",
        name="Claude Code",
        description="Anthropic's Claude Code CLI — best for coding, code review, refactoring.",
        type="cli",
        tags=["code", "review", "refactor", "explain", "debug", "write"],
        cli_cmd="claude",
        cli_args_template='--print "{input}"',
        timeout=120,
    ),

    # ── Gemini CLI ────────────────────────────────────────────────────────────
    Skill(
        skill_id="gemini",
        name="Gemini CLI",
        description="Google Gemini CLI — strong at reasoning, search, multimodal.",
        type="cli",
        tags=["reason", "search", "vision", "summarize", "translate"],
        cli_cmd="gemini",
        cli_args_template='"{input}"',
        timeout=120,
    ),

    # ── Codex (OpenAI API) ────────────────────────────────────────────────────
    Skill(
        skill_id="codex",
        name="OpenAI Codex",
        description="OpenAI GPT-4o via API — general purpose, coding, analysis.",
        type="api",
        tags=["code", "analyze", "write", "reason"],
        timeout=60,
    ),

    # ── Ollama (local) ────────────────────────────────────────────────────────
    Skill(
        skill_id="ollama-llama3",
        name="Ollama llama3",
        description="Local llama3 via Ollama — private, offline, no API cost.",
        type="cli",
        tags=["code", "reason", "write", "offline", "private"],
        cli_cmd="ollama",
        cli_args_template='run llama3 "{input}"',
        timeout=180,
    ),

    Skill(
        skill_id="ollama-mistral",
        name="Ollama Mistral",
        description="Local Mistral via Ollama — fast, good for summarization.",
        type="cli",
        tags=["summarize", "write", "offline", "private"],
        cli_cmd="ollama",
        cli_args_template='run mistral "{input}"',
        timeout=180,
    ),

    # ── Aider (AI coding assistant) ───────────────────────────────────────────
    Skill(
        skill_id="aider",
        name="Aider",
        description="Aider AI coding assistant — edits code files directly.",
        type="cli",
        tags=["code", "edit", "refactor"],
        cli_cmd="aider",
        cli_args_template='--message "{input}" --yes',
        timeout=300,
    ),
]


def make_openai_skill(api_key: str, model: str = "gpt-4o") -> Skill:
    """Create OpenAI API skill with provided key."""
    def _call(prompt: str) -> str:
        import urllib.request, json
        payload = json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
        }).encode()
        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
        return data["choices"][0]["message"]["content"]

    return Skill(
        skill_id="openai",
        name=f"OpenAI {model}",
        description=f"OpenAI {model} via API.",
        type="api",
        tags=["code", "reason", "write", "analyze"],
        api_fn=_call,
    )


def make_anthropic_skill(api_key: str, model: str = "claude-sonnet-4-6") -> Skill:
    """Create Anthropic API skill with provided key."""
    def _call(prompt: str) -> str:
        import urllib.request, json
        payload = json.dumps({
            "model": model,
            "max_tokens": 4096,
            "messages": [{"role": "user", "content": prompt}],
        }).encode()
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=payload,
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
        return data["content"][0]["text"]

    return Skill(
        skill_id="anthropic",
        name=f"Anthropic {model}",
        description=f"Anthropic {model} via API.",
        type="api",
        tags=["code", "reason", "write", "analyze"],
        api_fn=_call,
    )
