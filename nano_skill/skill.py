"""Skill — wrapper for an external AI worker (CLI or API)."""
from __future__ import annotations
import subprocess
import os
from dataclasses import dataclass, field
from typing import Callable, Optional


@dataclass
class SkillResult:
    skill_id: str
    output: str
    success: bool
    exit_code: int = 0
    error: str = ""
    tokens_used: int = 0
    cost_usd: float = 0.0


@dataclass
class Skill:
    """
    Represents one external AI worker.
    type: "cli" | "api" | "python"
    """
    skill_id: str
    name: str
    description: str
    type: str                          # cli | api | python
    tags: list = field(default_factory=list)  # ["code", "search", "vision", ...]

    # CLI skills
    cli_cmd: str = ""                  # e.g. "claude" or "gemini"
    cli_args_template: str = "{input}" # how to pass input to CLI

    # API skills
    api_fn: Optional[Callable] = None  # callable(prompt: str) -> str

    # Python skills
    python_fn: Optional[Callable] = None  # callable(prompt: str) -> str

    # Limits
    timeout: int = 120                 # seconds

    def run(self, prompt: str, **kwargs) -> SkillResult:
        if self.type == "cli":
            return self._run_cli(prompt)
        elif self.type == "api":
            return self._run_api(prompt)
        elif self.type == "python":
            return self._run_python(prompt)
        else:
            return SkillResult(self.skill_id, "", False, error=f"Unknown type: {self.type}")

    def _run_cli(self, prompt: str) -> SkillResult:
        args = self.cli_args_template.replace("{input}", prompt)
        cmd = f"{self.cli_cmd} {args}"
        try:
            result = subprocess.run(
                cmd, shell=True, capture_output=True, text=True, timeout=self.timeout
            )
            output = result.stdout.strip()
            err = result.stderr.strip()
            return SkillResult(
                skill_id=self.skill_id,
                output=output or err,
                success=result.returncode == 0,
                exit_code=result.returncode,
                error=err if result.returncode != 0 else "",
            )
        except subprocess.TimeoutExpired:
            return SkillResult(self.skill_id, "", False, error=f"Timeout after {self.timeout}s")
        except Exception as e:
            return SkillResult(self.skill_id, "", False, error=str(e))

    def _run_api(self, prompt: str) -> SkillResult:
        try:
            output = self.api_fn(prompt)
            return SkillResult(self.skill_id, str(output), True)
        except Exception as e:
            return SkillResult(self.skill_id, "", False, error=str(e))

    def _run_python(self, prompt: str) -> SkillResult:
        try:
            output = self.python_fn(prompt)
            return SkillResult(self.skill_id, str(output), True)
        except Exception as e:
            return SkillResult(self.skill_id, "", False, error=str(e))
