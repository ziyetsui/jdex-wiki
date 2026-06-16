#!/usr/bin/env python3
"""Small utilities for the jdex-wiki skill."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from pathlib import Path
from textwrap import dedent


PRIMARY_JDEX_REL = Path(
    "00-09 System Management/00 System Management/00.00 JDex for the system/00_Index.md"
)

DEFAULT_DIRS = [
    "00-09 System Management/00 System Management/00.00 JDex for the system",
    "00-09 System Management/00 System Management/00.01 Inbox for the system",
    "00-09 System Management/00 System Management/00.09 Archive for the system",
    "10-19 Career and Commercial/11 Career Materials",
    "10-19 Career and Commercial/12 Commercial Work",
    "20-29 Projects and Builds/21 Active Projects",
    "20-29 Projects and Builds/22 Product and Web Builds",
    "30-39 Automation and Operations/31 Agent Workflows",
    "30-39 Automation and Operations/32 Scripts and Tools",
    "40-49 Content and Media/41 Brand and Content",
    "40-49 Content and Media/42 Media Production",
    "50-59 Knowledge and Resources/51 Knowledge Systems",
    "50-59 Knowledge and Resources/52 Specs and Templates",
    "50-59 Knowledge and Resources/53 Courses and Learning",
]

JD_RE = re.compile(r"^(?P<ac>\d{2})\.(?P<id>\d{2})(?:\s+|$)")
CAT_RE = re.compile(r"^(?P<ac>\d{2})(?:\s+|$)")
RESERVED_IDS = {0, 1, 9}


def primary_jdex(root: Path) -> Path:
    return root / PRIMARY_JDEX_REL


def has_jdex(path: Path) -> bool:
    return primary_jdex(path).is_file()


def discover(start: Path) -> Path | None:
    current = start.resolve()
    if current.is_file():
        current = current.parent
    for candidate in [current, *current.parents]:
        if has_jdex(candidate):
            return candidate
    for raw in [
        os.environ.get("LOCAL_WIKI_ROOT"),
        os.environ.get("WIKI_ROOT"),
        str(Path.home() / "wiki"),
        str(Path.home() / "Documents/wiki"),
    ]:
        if not raw:
            continue
        candidate = Path(raw).expanduser()
        if has_jdex(candidate):
            return candidate.resolve()
    return None


def default_jdex_markdown(title: str) -> str:
    return dedent(
        f"""\
        # {title} JDex

        This local wiki uses Johnny.Decimal-style numbering. Do not use PARA as the primary structure.

        ## 1. Structure Rules

        ```text
        Area     50-59 Knowledge and Resources
        Category 51 Knowledge Systems
        ID       51.11 Example Topic
        ```

        - Top level is an Area range: `00-09`, `10-19`, `20-29`.
        - Second level is a Category: `51 Knowledge Systems`.
        - Third level is an ID folder: `51.11 Example Topic`.
        - Files live inside ID folders, not directly inside Area or Category folders.
        - `.00`, `.01`, and `.09` are reserved for JDex, Inbox, and Archive style folders.

        ## 2. Current Directory Map

        ```text
        00-09 System Management
        └─ 00 System Management
           ├─ 00.00 JDex for the system
           ├─ 00.01 Inbox for the system
           └─ 00.09 Archive for the system

        10-19 Career and Commercial
        ├─ 11 Career Materials
        └─ 12 Commercial Work

        20-29 Projects and Builds
        ├─ 21 Active Projects
        └─ 22 Product and Web Builds

        30-39 Automation and Operations
        ├─ 31 Agent Workflows
        └─ 32 Scripts and Tools

        40-49 Content and Media
        ├─ 41 Brand and Content
        └─ 42 Media Production

        50-59 Knowledge and Resources
        ├─ 51 Knowledge Systems
        ├─ 52 Specs and Templates
        └─ 53 Courses and Learning
        ```

        ## 3. New ID Process

        1. If unsure, place material in `00.01 Inbox for the system`.
        2. Choose the Area.
        3. Choose the Category.
        4. Assign the next available ID in that Category.
        5. Name the folder `AC.ID Title`.
        6. Update this JDex.

        ## 4. Next Available IDs

        ```text
        00 System Management      -> 00.02
        11 Career Materials       -> 11.11
        12 Commercial Work        -> 12.11
        21 Active Projects        -> 21.11
        22 Product and Web Builds -> 22.11
        31 Agent Workflows        -> 31.11
        32 Scripts and Tools      -> 32.11
        41 Brand and Content      -> 41.11
        42 Media Production       -> 42.11
        51 Knowledge Systems      -> 51.11
        52 Specs and Templates    -> 52.11
        53 Courses and Learning   -> 53.11
        ```

        ## 5. Classification Meanings

        ```text
        Career and Commercial   career, job search, paid work, partnerships, sales, growth
        Projects and Builds     apps, websites, codebases, active product builds
        Automation and Ops      scripts, agents, automations, workflows
        Content and Media       brand assets, publishing, video, images, social content
        Knowledge and Resources reference libraries, courses, templates, research
        System Management       JDex, Inbox, Archive, migration logs, system files
        ```
        """
    )


def init(root: Path, title: str) -> None:
    root = root.expanduser().resolve()
    jdex = primary_jdex(root)
    if jdex.exists():
        raise SystemExit(f"JDex already exists: {jdex}")
    for rel in DEFAULT_DIRS:
        (root / rel).mkdir(parents=True, exist_ok=True)
    jdex.write_text(default_jdex_markdown(title), encoding="utf-8")
    print(json.dumps({"root": str(root), "jdex": str(jdex)}, ensure_ascii=False, indent=2))


def next_id(category: Path) -> str:
    category = category.expanduser().resolve()
    if not category.is_dir():
        raise SystemExit(f"Category does not exist: {category}")
    cat_match = CAT_RE.match(category.name)
    if not cat_match:
        raise SystemExit(f"Category folder must start with two digits: {category.name}")
    ac = cat_match.group("ac")
    used: set[int] = set()
    for child in category.iterdir():
        if not child.is_dir():
            continue
        match = JD_RE.match(child.name)
        if not match or match.group("ac") != ac:
            continue
        used.add(int(match.group("id")))
    candidate = 11
    while candidate in used or candidate in RESERVED_IDS:
        candidate += 1
    return f"{ac}.{candidate:02d}"


def summarize_target(target: Path, limit: int) -> dict:
    target = target.expanduser().resolve()
    if not target.exists():
        raise SystemExit(f"Target does not exist: {target}")
    if target.is_file():
        return {
            "path": str(target),
            "kind": "file",
            "suffix": target.suffix.lower() or "(none)",
            "size_bytes": target.stat().st_size,
        }
    children = sorted(target.iterdir(), key=lambda p: p.name.lower())
    suffixes: Counter[str] = Counter()
    dir_count = 0
    file_count = 0
    for path in target.rglob("*"):
        if path.is_dir():
            dir_count += 1
        elif path.is_file():
            file_count += 1
            suffixes[path.suffix.lower() or "(none)"] += 1
    return {
        "path": str(target),
        "kind": "directory",
        "immediate_children": [child.name for child in children[:limit]],
        "immediate_child_count": len(children),
        "recursive_dir_count": dir_count,
        "recursive_file_count": file_count,
        "file_types": dict(suffixes.most_common(20)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_discover = sub.add_parser("discover", help="Find a JDex wiki root")
    p_discover.add_argument("--start", default=".", help="Path to start searching from")

    p_init = sub.add_parser("init", help="Initialize a new JDex wiki root")
    p_init.add_argument("--root", required=True, help="Wiki root to initialize")
    p_init.add_argument("--title", default="Local Wiki", help="JDex title prefix")

    p_next = sub.add_parser("next-id", help="Compute the next ID for a category")
    p_next.add_argument("--category", required=True, help="Category directory path")

    p_summary = sub.add_parser("summarize-target", help="Summarize a target folder or file")
    p_summary.add_argument("--target", required=True, help="Target folder or file")
    p_summary.add_argument("--limit", type=int, default=40, help="Immediate child listing limit")

    args = parser.parse_args()
    if args.command == "discover":
        root = discover(Path(args.start))
        if not root:
            raise SystemExit("No JDex wiki root found")
        print(root)
    elif args.command == "init":
        init(Path(args.root), args.title)
    elif args.command == "next-id":
        print(next_id(Path(args.category)))
    elif args.command == "summarize-target":
        print(json.dumps(summarize_target(Path(args.target), args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
