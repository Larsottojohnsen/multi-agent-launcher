# Multiple Claude Code Accounts with CLAUDE_CONFIG_DIR

Keep work and personal Claude Code CLI accounts in separate configuration directories. Anthropic documents this workflow for concurrent accounts. Each directory holds account-specific settings, history and a claude.ai login or API key. [Claude Code authentication](https://code.claude.com/docs/en/authentication#log-in-with-multiple-accounts).

## Windows PowerShell setup

Install Claude Code using Anthropic's instructions. In one PowerShell window, run the following and complete sign-in for your work account.

```powershell
$env:CLAUDE_CONFIG_DIR = Join-Path $env:USERPROFILE '.claude-work'
claude
```

In a second PowerShell window, choose a separate directory and sign in with your personal account.

```powershell
$env:CLAUDE_CONFIG_DIR = Join-Path $env:USERPROFILE '.claude-personal'
claude
```

Set the intended directory each time you start that account. Confirm the active identity through Claude Code's account/status view. [Environment variable reference](https://code.claude.com/docs/en/env-vars).

## Credential caveat

Keyless Claude Console sign-ins use storage outside the configuration directory, so directory separation alone cannot isolate two such sign-ins. [Authentication details](https://code.claude.com/docs/en/authentication#log-in-with-multiple-accounts).

## Integration status

These examples follow vendor documentation and await local account testing. The bundled one-click launcher currently targets Codex. A Claude Code adapter needs tests for identity, parallel sessions, process reuse and launch failures.

[Codex desktop setup](multiple-codex-accounts-windows.md), [launcher architecture](build-a-one-click-agent-launcher.md).
