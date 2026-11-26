# Third-party dependencies

## AI Multi-Instance

Codex Trio calls the profile and launch engine from AI Multi-Instance by Zoltak-Dev. Setup downloads it into a separate local dependency directory. The automatic installation pins commit `6d76e9c372a81565dbc6ac965861a8330c4f51c2`, which reports version 2.1.0.

The integration also calls internal configuration functions in that version. Test installation, profile isolation and repeated launches before changing the pinned commit. An existing manager supplied through `--manager-path` is reused at its current version.

The downloaded dependency retains its LICENSE file, including this copyright line.

> Copyright (c) 2026 Zoltrak-Dev

[Upstream source](https://github.com/Zoltak-Dev/ai-multi-instance), [upstream MIT license](https://github.com/Zoltak-Dev/ai-multi-instance/blob/6d76e9c372a81565dbc6ac965861a8330c4f51c2/LICENSE).

## Separately installed products

ChatGPT, Codex, Claude Code, Claude Desktop, Google Antigravity and Microsoft PowerToys are developed by their respective vendors and follow their respective terms and licenses. The guides link to those vendors' documentation. Product names identify the relevant integrations and workflows.
