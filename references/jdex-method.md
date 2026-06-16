# JDex Method

## Shape

A JDex wiki is a local directory tree with three stable levels:

```text
Area     50-59 Knowledge and Resources
Category 51 Knowledge Systems
ID       51.17 Daily Fitness
```

Rules:

- Areas use ranges: `00-09`, `10-19`, ... `90-99`.
- Categories use two digits: `51 Knowledge Systems`.
- IDs use `AC.ID Title`: `51.17 Daily Fitness`.
- Files live inside ID folders, not directly inside Area or Category folders.
- `.00`, `.01`, and `.09` are reserved for JDex, Inbox, and Archive style folders.

## Primary JDex

Default path:

```text
00-09 System Management/00 System Management/00.00 JDex for the system/00_Index.md
```

The JDex should include:

- structure rules
- current directory map
- process for adding IDs
- next available IDs
- classification口径 / category meanings

The JDex is the local source of truth. If the filesystem and JDex disagree, inspect both and make the smallest correction that preserves real user content.

## Default Taxonomy

Use this starter taxonomy for users who do not already have one:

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

Adjust names to the user's world, but keep the numeric shape stable.

## Classification Heuristics

Prefer the folder's purpose over surface keywords.

- A codebase named "health-app" belongs in Projects/Builds, not Health.
- A video raw-footage folder belongs in Content/Media.
- A course about coding belongs in Knowledge/Resources.
- A daily personal routine tracker can belong in Knowledge Systems if the wiki has no Life/Health category.
- Ambiguous mixed downloads go to Inbox.

Avoid keyword-only routing. Words like "training", "growth", "health", "运动", or "工具" often appear in unrelated product docs.

## Adding A New ID

1. Read the JDex.
2. Inspect the target lightly.
3. Choose Area and Category.
4. Scan sibling folders for existing `AC.ID ` prefixes.
5. Ignore `.00`, `.01`, `.09`.
6. Pick the next unused ID.
7. Move or create `AC.ID Title`.
8. Update the JDex directory map and next-ID hint.
9. Verify.

## Inbox Policy

Use Inbox when:

- classification is unclear
- the folder is a mixed dump
- the target path is unreadable
- the destination would collide
- the user wants collection first and classification later

Inbox is not failure. It is a safe holding state.
