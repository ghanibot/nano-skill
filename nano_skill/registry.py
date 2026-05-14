"""SkillRegistry — manages all external AI workers."""
from __future__ import annotations
import shutil
from typing import Dict, List, Optional

from nano_skill.skill import Skill, SkillResult
from nano_skill.builtins import BUILTIN_SKILLS


class SkillRegistry:
    """
    Central registry for all external AI workers.
    Comes with built-in skills for Claude Code, Codex, Gemini, Ollama.
    Agents call registry.run("claude-code", prompt) to use any worker.

    Usage:
        registry = SkillRegistry()
        result = registry.run("claude-code", "Write a Python function to sort a list")
        print(result.output)
    """

    def __init__(self, auto_detect: bool = True) -> None:
        self._skills: Dict[str, Skill] = {}
        if auto_detect:
            self._load_builtins()

    def register(self, skill: Skill) -> None:
        self._skills[skill.skill_id] = skill

    def unregister(self, skill_id: str) -> None:
        self._skills.pop(skill_id, None)

    def get(self, skill_id: str) -> Optional[Skill]:
        return self._skills.get(skill_id)

    def run(self, skill_id: str, prompt: str, **kwargs) -> SkillResult:
        """Run a skill by ID. Raises KeyError if not found."""
        skill = self._skills.get(skill_id)
        if not skill:
            available = list(self._skills.keys())
            return SkillResult(skill_id, "", False,
                               error=f"Skill '{skill_id}' not found. Available: {available}")
        return skill.run(prompt, **kwargs)

    def find_by_tag(self, tag: str) -> List[Skill]:
        """Find skills that can handle a given capability tag."""
        return [s for s in self._skills.values() if tag in s.tags]

    def best_for(self, tag: str) -> Optional[Skill]:
        """Return first available skill matching a tag."""
        matches = self.find_by_tag(tag)
        return matches[0] if matches else None

    def list_skills(self) -> List[dict]:
        return [
            {
                "skill_id": s.skill_id,
                "name": s.name,
                "type": s.type,
                "tags": s.tags,
                "description": s.description,
                "available": self._check_available(s),
            }
            for s in self._skills.values()
        ]

    def _check_available(self, skill: Skill) -> bool:
        if skill.type == "cli":
            cmd = skill.cli_cmd.split()[0]
            return shutil.which(cmd) is not None
        if skill.type in ("api", "python"):
            return skill.api_fn is not None or skill.python_fn is not None
        return False

    def _load_builtins(self) -> None:
        for skill in BUILTIN_SKILLS:
            # Only register CLI skills if binary exists
            if skill.type == "cli":
                cmd = skill.cli_cmd.split()[0]
                if shutil.which(cmd):
                    self._skills[skill.skill_id] = skill
            else:
                self._skills[skill.skill_id] = skill
