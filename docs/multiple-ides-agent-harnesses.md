# Multiple IDEs and Multiple Agent Harnesses on One Computer

Plan a multi-agent coding workspace with separate accounts, project directories and launch settings. This guide covers the workspace decisions behind searches such as **multiple IDE instances**, **multiple agent harnesses**, **parallel coding agents** and **multiple AI accounts**.

## IDE windows, account profiles and agent harnesses

An IDE window gives you an editing workspace. An account profile selects a login and its associated local state. An agent harness provides the execution environment that lets a model gather context, use tools and continue a task. OpenAI describes its harness as the underlying system behind Codex's app, CLI and IDE extension. [OpenAI's Codex harness overview](https://developers.openai.com/blog/codex-as-a-platform).

Choose these pieces for each task. For example, a client project can have its own account profile, repository worktree, terminal session and desktop window. Opening another window establishes an additional view. Confirm the account and state selection separately in each tool.

## What this launcher configures

| Workspace component | Current project behavior |
| --- | --- |
| Multiple Codex desktop accounts | Configurable profile list and one-click startup |
| Three-to-five account upgrades | Named additions or a desired count through setup |
| Claude Code terminal sessions | Vendor-documented separate-directory guide |
| Claude Desktop profiles | Reference to the upstream profile manager |
| Google Antigravity accounts | Authentication-isolation research and adapter checklist |
| IDE extension account selection | Verify in each extension and client version |
| Window layout | Manual FancyZones placement |

## Run multiple IDE instances with separate project work

Choose a project directory for each task. If tasks share a Git repository, use separate worktrees when independent edits are needed. Keep development-server ports distinct and check the working directory before running build or test commands.

For each IDE or desktop client, verify the account shown in that surface. Record which settings and authentication are shared with its CLI, extension or companion application. Product-specific profile mechanisms belong in their respective adapters and guides.

## Run multiple agent harnesses in parallel

Give each harness a defined task, working directory and output location. Review changes before integrating them. Anthropic's work on long-running harnesses describes the importance of persistent progress and context across sessions. [Anthropic's harness research](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents).

Independent terminal jobs can proceed concurrently within machine resources and configured permissions. For tools that use the shared active desktop, queue mouse-and-keyboard work. Browser sessions need tool-specific checks for authentication, cookies and concurrency.

## Start with three accounts and grow to five

```powershell
python setup.py --profiles "Work" "Personal" "Client"
```

Later, append the additional accounts.

```powershell
python setup.py --add-profiles "Research" "Studio"
```

The saved profile list grows while earlier profile directories are reused. The shared shortcut launches all configured accounts. Complete sign-in for new profiles and choose a FancyZones layout that suits the number of visible windows.

## Product-specific setup

- [Multiple Codex accounts on Windows](multiple-codex-accounts-windows.md)
- [Multiple Claude Code accounts](multiple-claude-code-accounts.md)
- [Google Antigravity account research](google-antigravity-multiple-accounts.md)
- [Configure profile counts and expand existing accounts](configure-multiple-agent-accounts.md)

## Contribute another IDE or agent harness adapter

Include its supported account-state selection, executable discovery, process-reuse behavior and version-specific validation. Demonstrate separate identities across restart, repeated launches and active tasks. Add the verified behavior to the support table and link the official documentation. [Contribution guide](../CONTRIBUTING.md).
