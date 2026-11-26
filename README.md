# Multi-Agent Launcher — Multiple IDEs, Agent Harnesses & Accounts

**Run multiple AI coding accounts side by side on Windows.** Choose how many isolated Codex desktop profiles to launch from one shortcut, keep separate logins and local history, and arrange your workspace with PowerToys FancyZones.

Looking for **multiple Codex accounts**, **multiple Claude Code accounts**, a **Google Antigravity multi-account workflow**, or a workspace with **multiple IDEs and agent harnesses**? Start with the support table and product-specific guides below.

[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/Larsottojohnsen/multi-agent-launcher?style=flat)](https://github.com/Larsottojohnsen/multi-agent-launcher/stargazers)

## What you can use today

| Tool | Available in this repository | Verification |
| --- | --- | --- |
| Codex / ChatGPT desktop | Configurable one-click Windows launcher for one or more isolated accounts | Live launch and repeated-launch checks on Windows |
| Claude Code CLI | PowerShell guide for account-specific `CLAUDE_CONFIG_DIR` sessions | Based on Anthropic's authentication documentation |
| Claude Desktop | Upstream AI Multi-Instance reference | Upstream integration, separate setup |
| Google Antigravity | Authentication and workspace research guide | Launcher integration awaiting isolation verification |

The desktop entry point is **Multi-Agent Launcher**. Existing Codex Trio shortcuts from earlier repository installs continue to use the same installed launcher path. It uses AI Multi-Instance's profile engine and your installed official ChatGPT client. Community-maintained by Lars Otto Johnsen.

## Quick start — multiple Codex accounts on Windows

Install the official ChatGPT desktop app with Codex, Python 3.9+ and Git. Open the desktop app once, then run these commands in PowerShell.

```powershell
git clone https://github.com/Larsottojohnsen/multi-agent-launcher.git
cd multi-agent-launcher
python setup.py --profiles "Work" "Personal" "Client"
```

The installer creates a durable installation under `%LOCALAPPDATA%\CodexTrioLauncher` and adds one shared desktop shortcut plus one shortcut for each selected profile.

- **Multi-Agent Launcher** opens all configured profiles.
- **Codex - Work**, **Codex - Personal**, and **Codex - Client** open individual profiles.

Open each profile shortcut and sign in with its intended account. Add local projects through **Work in → This computer**, where available in your app version.

For a three-column workspace, install PowerToys, enable FancyZones, select or create a three-zone layout, and hold **Shift** while dragging each profile window into its zone.

**[Follow the complete Codex multi-account setup →](docs/multiple-codex-accounts-windows.md)**

## Choose your account count and upgrade from three to five

Start with a number or supply your own names.

```powershell
python setup.py --count 5
python setup.py --profiles "Work" "Personal" "Client" "Research" "Studio"
```

For an existing installation, choose one upgrade command.

```powershell
# Keep the current names and add generated names until five are active.
python setup.py --count 5

# Or append two named accounts to the saved list.
python setup.py --add-profiles "Research" "Studio"
```

Existing account directories, saved logins and history are reused. Sign in separately for the new profiles. There is no fixed three-account limit. Your machine's resources and provider permissions determine a practical count.

**[Configure account counts and expand an existing installation →](docs/configure-multiple-agent-accounts.md)**

## Why keep separate AI agent accounts?

Work, personal projects and client environments often have different accounts, repositories and settings. This project provides a repeatable starting point for opening those environments together.

| Work | Personal | Client |
| --- | --- | --- |
| Account A | Account B | Account C |
| Work repositories | Personal repositories | Client repositories |
| Blue theme | Purple theme | Green theme |

Each Codex profile gets its own local Codex and Electron directories. The Windows user, filesystem and local services remain shared. File access follows your Windows and Codex permissions.

## Multiple IDEs and multiple agent harnesses

Build a workspace with account-specific windows, terminal sessions and project directories. The guide explains how client windows, account profiles and agent execution environments fit together, with product-specific support status. [Multiple IDEs and agent harnesses](docs/multiple-ides-agent-harnesses.md).

## Guides for multiple AI agent accounts

- **[Multiple Codex accounts on Windows](docs/multiple-codex-accounts-windows.md)** — install, sign in, add projects, customize themes, create FancyZones layouts and launch all profiles from one icon.
- **[Multiple Claude Code accounts](docs/multiple-claude-code-accounts.md)** — use separate configuration directories for work and personal terminal sessions.
- **[Google Antigravity accounts and workspaces](docs/google-antigravity-multiple-accounts.md)** — understand the authentication surface and checks required for a multi-account launcher.
- **[How to build a one-click AI agent launcher](docs/build-a-one-click-agent-launcher.md)** — configuration, Python code, Windows shortcuts, process reuse and installation details.

## How the Codex launcher works

```mermaid
flowchart LR
    Shortcut[Multi-Agent Launcher shortcut] --> Launcher[Python launcher]
    Launcher --> Engine[AI Multi-Instance engine]
    Engine --> Work[Work profile]
    Engine --> Personal[Personal profile]
    Engine --> Client[Client profile]
```

The launcher requests each profile in sequence, two seconds apart. The installed client uses a per-profile Electron singleton to reuse an existing instance. A local file lock prevents overlapping clicks from running multiple launch sequences. If one launch request fails, the remaining profiles are still attempted and a dialog identifies failures.

Window loading, account verification, themes and FancyZones placement are checked in the app. The launcher handles process startup. The integration uses a pinned upstream version, documented in [third-party dependencies](THIRD_PARTY.md).

## Reuse existing Codex profiles

Point setup at the folder containing your existing AI Multi-Instance `engine.py` and use the exact profile names.

```powershell
python setup.py --manager-path "C:\path\to\ai-multi-instance" --profiles "Work" "Personal" "Client"
```

Run setup again without `--profiles` to keep the saved names. Existing shortcuts pointing to another installation are preserved. Your current setup can continue using its existing installation while you try this project in another directory.

## Frequently asked questions

### Can I run multiple Codex accounts at the same time?

Choose the desired count or supply any number of profile names. Each selected desktop profile has separate local state. Sign in separately in each profile and confirm the account shown in the app. Repeated launch requests reused the same three profile processes in our Windows checks.

### Can I use multiple Claude Code accounts on one computer?

Anthropic documents account-specific `CLAUDE_CONFIG_DIR` directories for Claude Code. The [Claude Code guide](docs/multiple-claude-code-accounts.md) includes PowerShell examples and a credential-storage caveat.

### Does the launcher open multiple Antigravity accounts?

The current executable launcher targets Codex. Antigravity has a dedicated [research guide](docs/google-antigravity-multiple-accounts.md), with authentication questions and acceptance checks for a future adapter.

### Can agents code and run tests in parallel?

Yes, within the computer's resources and each tool's permissions. Use separate project directories or Git worktrees for independent edits, and different ports for simultaneous development servers. Review changes before merging work.

### Can several agents control my desktop at once?

Use a manual queue for tools that operate the shared active desktop. Let one agent finish its mouse-and-keyboard task before another starts. Command-line work can continue alongside it. Browser tools have their own session and concurrency behavior.

### Will the windows automatically snap into their columns?

This setup uses manual FancyZones placement with Shift-drag. Automatic per-profile positioning needs separate validation for your client and Windows versions.

### Can I pin the launcher to the taskbar?

Try dragging the **Multi-Agent Launcher** desktop shortcut onto the taskbar, or use **Pin to taskbar** when Windows offers it. Pinning behavior varies between Windows versions. The desktop shortcut provides the persistent launch target.

## Troubleshooting

Run the installed launcher with ordinary Python to inspect startup problems. Check for error dialogs behind other windows as well.

```powershell
python "$env:LOCALAPPDATA\CodexTrioLauncher\launcher.pyw"
```

Check the Python target in the shortcut, `manager_path` in your installed `config.json`, and whether the official desktop app opens from Start. The [full setup guide](docs/multiple-codex-accounts-windows.md) covers account selection, missing projects and window placement.

## Tests and verification

```powershell
python -m unittest discover -s tests -v
```

The regression tests cover one, three, five and ten profile launches, three-to-five upgrades, named additions, duplicate detection, continuing after a failed profile and configuration validation. They use a simulated manager.

The installer was also exercised in a fresh temporary directory and run again against the same installation. A generated shortcut using the public launcher code was tested against three already-open profiles and preserved their root process IDs. The initial local setup also opened three fresh profiles and ran harmless parallel terminal commands. These checks ran on Windows with Python 3.14 and AI Multi-Instance 2.1.0. Claude Code examples and Antigravity integration have separate verification status in their guides.

Account-expansion checks exercised the installed setup command from one to three to five profiles, both generated and named additions, repeat setup and invalid upgrade rejection. Checksums of existing test state were preserved. The installed five-profile launcher and overlapping-click lock were exercised with a simulated engine, so these checks opened no additional authenticated client windows.

## Contributing

Contributions are welcome for provider adapters, repeatable isolation checks, clearer setup instructions and compatibility reports. Include the client version, Windows version, reproduction steps and sanitized results. See the [contribution guide](CONTRIBUTING.md).

Planned work includes a verified Claude Code launcher adapter, Antigravity authentication-isolation research and reliable per-profile window placement. Adapter acceptance checks are described in the product guides.

If this project saves you repeated account and window setup, [give it a star](https://github.com/Larsottojohnsen/multi-agent-launcher/stargazers) and share the guide with someone building a multi-agent coding workspace.

## License and credits

MIT © Lars Otto Johnsen. AI Multi-Instance provides the profile engine and retains its own MIT license and attribution. [Project license](LICENSE), [third-party dependencies](THIRD_PARTY.md), [AI Multi-Instance](https://github.com/Zoltak-Dev/ai-multi-instance).
