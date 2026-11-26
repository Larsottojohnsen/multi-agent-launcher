# Contributing to Multi-Agent Launcher

Useful contributions include reproducible account-isolation checks, provider adapters, configurable account-count upgrades, Windows compatibility reports and clearer setup instructions.

## Report a problem

Open an issue with the affected client and version, Windows version, Python version, reproduction steps, expected behavior and observed result. Include sanitized error messages. Keep account tokens, conversation content and private repository paths out of public reports.

## Propose a provider integration

Describe the supported launch command, account-state selection, credential persistence and repeated-launch behavior. Link the relevant official documentation. Include a reproducible validation for separate accounts, restart behavior and preservation of active sessions.

Claude Code and Antigravity have product-specific guides under `docs/`. Update the support table when an adapter's implementation and verification change.

## Cover profile-count changes

Check a one-profile setup, an existing three-profile configuration, a three-to-five upgrade, named additions, duplicate names and repeated setup. Confirm that earlier profile directories and saved state remain available after changes. Keep IDE and agent harness support status aligned with what has been verified.

## Run checks

Use Python 3.9+ and run the regression suite from the repository root.

```powershell
python -m unittest discover -s tests -v
```

Use a separate temporary installation for setup checks. The `--no-shortcuts` option allows installation checks without creating desktop entries.

## Improve the documentation

Write in English, use product names precisely and keep support status current. Add complete reproduction steps for new workflows and link vendor documentation near claims about authentication or isolation. Keep headings aligned with the actual task the guide solves.
