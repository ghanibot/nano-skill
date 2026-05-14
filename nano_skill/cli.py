"""nano-skill CLI."""
from __future__ import annotations
import argparse, json, sys


def cmd_list(args):
    from nano_skill import SkillRegistry
    r = SkillRegistry()
    skills = r.list_skills()
    for s in skills:
        status = "✓" if s["available"] else "✗"
        print(f"  {status} [{s['type']}] {s['skill_id']:<20} {s['description'][:60]}")
        print(f"      tags: {', '.join(s['tags'])}")


def cmd_run(args):
    from nano_skill import SkillRegistry
    r = SkillRegistry()
    result = r.run(args.skill_id, args.prompt)
    if result.success:
        print(result.output)
    else:
        print(f"Error: {result.error}", file=sys.stderr)
        sys.exit(1)


def cmd_find(args):
    from nano_skill import SkillRegistry
    r = SkillRegistry()
    skills = r.find_by_tag(args.tag)
    for s in skills:
        print(f"  {s.skill_id}: {s.description}")


def main():
    p = argparse.ArgumentParser(prog="nano-skill")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("list", help="List all skills").set_defaults(func=cmd_list)

    pr = sub.add_parser("run", help="Run a skill")
    pr.add_argument("skill_id")
    pr.add_argument("prompt")
    pr.set_defaults(func=cmd_run)

    pf = sub.add_parser("find", help="Find skills by tag")
    pf.add_argument("tag")
    pf.set_defaults(func=cmd_find)

    args = p.parse_args()
    if not args.cmd:
        p.print_help(); sys.exit(0)
    args.func(args)


if __name__ == "__main__":
    main()
