#!/usr/bin/env python3
"""Sync develop-skill (Single Source of Truth) across Antigravity/Gemini, Codex, and Claude.

What this script does (idempotent):
1. Injects/updates `global/USER_CORE.md` inside each agent's global instruction file
   (`~/.gemini/GEMINI.md`, `~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`) using
   `<!-- USER_PREFS_START --> ... <!-- USER_PREFS_END -->` markers, and removes any
   superseded `<!-- PLAYWRIGHT_ISOLATION_START -->` block so rules are never duplicated.
2. Symlinks this repository root as `user-workflow-preferences` into each agent's
   skills directory (`~/.gemini/config/skills`, `~/.codex/skills`, `~/.claude/skills`,
   `~/.agents/skills`), backing up any legacy static directory before replacing.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CORE_FILE = REPO_ROOT / "global" / "USER_CORE.md"
SKILL_NAME = "user-workflow-preferences"

START_MARKER = "<!-- USER_PREFS_START -->"
END_MARKER = "<!-- USER_PREFS_END -->"
LEGACY_PLAYWRIGHT_RE = re.compile(
    r"\n*<!-- PLAYWRIGHT_ISOLATION_START -->.*?<!-- PLAYWRIGHT_ISOLATION_END -->\n*",
    re.DOTALL,
)
BLOCK_RE = re.compile(
    re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
    re.DOTALL,
)

AGENT_TARGETS = {
    "gemini": {
        "instruction_file": Path.home() / ".gemini" / "GEMINI.md",
        "skills_dir": Path.home() / ".gemini" / "config" / "skills",
    },
    "codex": {
        "instruction_file": Path.home() / ".codex" / "AGENTS.md",
        "skills_dir": Path.home() / ".codex" / "skills",
    },
    "claude": {
        "instruction_file": Path.home() / ".claude" / "CLAUDE.md",
        "skills_dir": Path.home() / ".claude" / "skills",
    },
    "agents": {
        "instruction_file": None,
        "skills_dir": Path.home() / ".agents" / "skills",
    },
}


def upsert_instruction_file(path: Path, core_text: str, dry_run: bool) -> str:
    block = f"{START_MARKER}\n{core_text.strip()}\n{END_MARKER}"
    existing = path.read_text(encoding="utf-8") if path.exists() else ""

    # Strip legacy standalone Playwright block now unified into USER_CORE.md
    cleaned = LEGACY_PLAYWRIGHT_RE.sub("\n\n", existing)

    if BLOCK_RE.search(cleaned):
        updated = BLOCK_RE.sub(lambda _: block, cleaned, count=1)
    else:
        sep = "\n\n" if cleaned.strip() else ""
        updated = f"{cleaned.rstrip()}{sep}{block}\n"

    updated = re.sub(r"\n{3,}", "\n\n", updated).strip() + "\n"

    if updated == existing:
        return "unchanged"
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(updated, encoding="utf-8")
    return "updated"


def ensure_symlink(skills_dir: Path, dry_run: bool) -> str:
    target = skills_dir / SKILL_NAME
    if target.is_symlink() and target.resolve() == REPO_ROOT:
        return "unchanged"

    backup_note = ""
    if target.exists() and not target.is_symlink():
        ts = time.strftime("%Y%m%d-%H%M%S")
        backup = target.with_name(f"{SKILL_NAME}.bak-{ts}")
        if not dry_run:
            shutil.move(str(target), str(backup))
        backup_note = f" (backed up old dir to {backup.name})"
    elif target.is_symlink():
        if not dry_run:
            target.unlink()

    if not dry_run:
        skills_dir.mkdir(parents=True, exist_ok=True)
        target.symlink_to(REPO_ROOT)
    return f"linked{backup_note}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync develop-skill across Gemini, Codex, and Claude.")
    parser.add_argument(
        "--targets",
        nargs="+",
        choices=list(AGENT_TARGETS.keys()),
        default=list(AGENT_TARGETS.keys()),
        help="Agents to sync (default: all).",
    )
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without writing.")
    args = parser.parse_args()

    if not CORE_FILE.is_file():
        print(f"ERROR: missing {CORE_FILE}", file=sys.stderr)
        return 1

    core_text = CORE_FILE.read_text(encoding="utf-8")
    prefix = "[dry-run] " if args.dry_run else ""

    for name in args.targets:
        cfg = AGENT_TARGETS[name]
        instr = cfg["instruction_file"]
        if instr is not None:
            status = upsert_instruction_file(instr, core_text, args.dry_run)
            print(f"{prefix}{name:7s} instruction {instr}: {status}")
        skills_dir = cfg["skills_dir"]
        if skills_dir is not None:
            status = ensure_symlink(skills_dir, args.dry_run)
            print(f"{prefix}{name:7s} skill       {skills_dir / SKILL_NAME}: {status}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
