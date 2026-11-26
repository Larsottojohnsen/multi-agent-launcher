# Google Antigravity Accounts and Multi-Agent Workspaces

Google Antigravity is included in this project's multi-account integration research. A working adapter requires verified separation of authentication and local state across the intended client surfaces.

## Authentication behavior to verify

Google documents a unified authentication layer across Antigravity App, CLI, IDE integrations and SDK. A sign-in on one local surface can share credentials with the others. Start an isolation investigation with the surface and version you intend to launch. [Google Antigravity authentication](https://antigravity.google/docs/install).

## Multiple Antigravity windows and account identity

For a proposed multi-account setup, record the account shown in each window, restart the clients, and confirm that each identity remains attached to its intended workspace. Keep the same checks for any affected CLI and IDE sessions.

Browser state needs its own check. Google's built-in browser documentation describes persistent per-account cookie profiles. That establishes browser-session behavior, while application authentication still needs to pass the account checks above. [Antigravity browser use](https://antigravity.google/docs/browser).

## Adapter acceptance checklist

- Identify a supported method to select account-specific application state.
- Launch two accounts and verify their identity in the client.
- Restart both and repeat the identity check.
- Confirm which CLI and IDE credentials are affected.
- Reuse existing processes on repeated launch.
- Keep pending tasks available when another account opens.
- Verify workspace folders and local server ports.
- Document browser and desktop-control concurrency behavior.

## Current project status

The included executable launcher targets Codex. Antigravity remains an integration proposal until a reproducible implementation passes the checks above. Compatibility reports should include official documentation, client versions and sanitized reproduction steps.

[Contribute an adapter](../CONTRIBUTING.md), [multiple Codex accounts](multiple-codex-accounts-windows.md), [multiple Claude Code accounts](multiple-claude-code-accounts.md).
