#!/usr/bin/env python3
"""Install the @wiki Codex subagent wrapper for jdex-wiki."""

from __future__ import annotations

import argparse
import shutil
from datetime import datetime
from pathlib import Path


def render(template: Path, skill_dir: Path, wiki_root: str) -> str:
    root_text = wiki_root if wiki_root else "(not configured; discover or ask for wiki_root)"
    return template.read_text(encoding="utf-8").replace("{SKILL_DIR}", str(skill_dir)).replace(
        "{WIKI_ROOT}", root_text
    )


def write_with_backup(path: Path, content: str, dry_run: bool) -> None:
    if dry_run:
        print(f"Would write {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        stamp = datetime.now().strftime("%Y%m%d%H%M%S")
        backup = path.with_name(f"{path.name}.bak-{stamp}")
        shutil.copy2(path, backup)
        print(f"Backed up {path} -> {backup}")
    path.write_text(content, encoding="utf-8")
    print(f"Wrote {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    default_skill_dir = Path(__file__).resolve().parents[1]
    parser.add_argument("--codex-home", default=str(Path.home() / ".codex"))
    parser.add_argument("--skill-dir", default=str(default_skill_dir))
    parser.add_argument("--wiki-root", default="")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).expanduser().resolve()
    codex_home = Path(args.codex_home).expanduser().resolve()
    assets = skill_dir / "assets"
    md = render(assets / "wiki-agent.md.template", skill_dir, args.wiki_root)
    toml = render(assets / "wiki-agent.toml.template", skill_dir, args.wiki_root)

    write_with_backup(codex_home / "agents/wiki.md", md, args.dry_run)
    write_with_backup(codex_home / "agents/wiki.toml", toml, args.dry_run)


if __name__ == "__main__":
    main()
