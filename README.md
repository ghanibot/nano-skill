# nano-skill

**External AI worker registry for nano-eco.**

Turns Claude Code, Gemini, Codex, Ollama, and any CLI/API into **specialist contractors** that your agent organization can hire for specific tasks.

## Concept

nano-os agents are generalists. When they need specialist work, they call a skill:

```
agent needs code written → registry.run("claude-code", prompt)
agent needs document summarized → registry.run("gemini", prompt)  
agent needs offline/private task → registry.run("ollama-llama3", prompt)
```

## Install

```bash
pip install nano-skill
```

## Quick start

```python
from nano_skill import SkillRegistry

registry = SkillRegistry()  # auto-detects installed CLIs

# Use Claude Code
result = registry.run("claude-code", "Write a Python function to parse CSV files")
print(result.output)

# Find best skill for a tag
skill = registry.best_for("code")
result = skill.run("Refactor this function to be async")

# List available skills
for s in registry.list_skills():
    status = "✓" if s["available"] else "✗"
    print(f"{status} {s['skill_id']}: {s['description']}")
```

## Built-in skills

| Skill ID | Tool | Tags |
|---|---|---|
| `claude-code` | Claude Code CLI | code, review, refactor, debug |
| `gemini` | Gemini CLI | reason, search, vision, summarize |
| `codex` | OpenAI API | code, analyze, write |
| `ollama-llama3` | Ollama llama3 | code, reason, offline |
| `ollama-mistral` | Ollama Mistral | summarize, write, offline |
| `aider` | Aider | code, edit, refactor |

Auto-detects which CLIs are installed. Only registers available skills.

## API skills (with key)

```python
from nano_skill import SkillRegistry, make_anthropic_skill, make_openai_skill

registry = SkillRegistry()
registry.register(make_anthropic_skill(api_key="sk-ant-...", model="claude-sonnet-4-6"))
registry.register(make_openai_skill(api_key="sk-...", model="gpt-4o"))
```

## Custom skill

```python
from nano_skill import Skill, SkillRegistry

registry = SkillRegistry()
registry.register(Skill(
    skill_id="my-tool",
    name="My Custom Tool",
    description="Does something special.",
    type="python",
    tags=["custom"],
    python_fn=lambda prompt: my_function(prompt),
))
```

## CLI

```bash
nano-skill list              # list all skills (✓ = available)
nano-skill run claude-code "Write a hello world"
nano-skill find code         # find skills tagged "code"
```

## How it fits in nano-eco

```
nano-life agent gets task
    ↓
needs specialist work
    ↓
nano-skill registry.run("claude-code", task)
    ↓
result → stored in nano-mind
    ↓
org knowledge grows
```
