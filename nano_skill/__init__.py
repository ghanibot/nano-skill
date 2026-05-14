"""nano-skill — external AI worker registry for nano-eco."""
from nano_skill.skill import Skill, SkillResult
from nano_skill.registry import SkillRegistry
from nano_skill.builtins import make_openai_skill, make_anthropic_skill

__all__ = ["Skill", "SkillResult", "SkillRegistry", "make_openai_skill", "make_anthropic_skill"]
__version__ = "0.1.0"
