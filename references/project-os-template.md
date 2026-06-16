# Project OS Template

Use this reference only when the target is an active project or the user asks for the Chen Tian / bootcamp-style structure.

## Core Idea

The template is a project operating system:

```text
tool context + spec ledger + workflow logs + wN project instances + publishing surface
```

It is not meant for every archive. Use it for active building work where humans and AI need stable operating context.

## Recommended Root

```text
project-root/
  00_Index.md
  .AGENTS.md

  .codex/
    agents/
    commands/
    skills/

  .templates/
  .rules/
  .scripts/
  .chats/

  specs/
    w1/
    w2/

  w1/project-slug/
  w2/project-slug/

  site/
  vendors/
  product-registry.md
```

## Meanings

- `00_Index.md`: root map and entry points.
- `.AGENTS.md`: local AI working rules.
- `.codex/agents`: role definitions such as `wiki`.
- `.codex/commands`: reusable command flows.
- `.codex/skills`: project-local skills.
- `.templates`: document/task templates.
- `.rules`: stable policies and coding boundaries.
- `.scripts`: deterministic helpers.
- `.chats`: important prompt/workflow logs.
- `specs`: stable facts and decisions.
- `wN/project-slug`: active project artifacts.
- `site`: browsable output or portfolio surface.
- `vendors`: external references and snapshots.

## When To Apply

Apply this inside an ID folder when the ID is an active build, for example:

```text
21.19 Screenshot Tool/
  00_Index.md
  .codex/
  specs/
  w1/pagegrab/
```

Do not force this structure onto simple archives, personal notes, media folders, or one-off references.
