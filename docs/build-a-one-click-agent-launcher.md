# Build a One-Click AI Agent Launcher for Windows

This guide explains how the included Multi-Agent Launcher startup app installs, configures and opens a configurable list of profiles. Read it when adapting the launcher for your own accounts or contributing another AI coding tool integration.

## Source files

| File | Responsibility |
| --- | --- |
| `setup.py` | Install the launcher, obtain the manager, create profile directories and Windows shortcuts |
| `profiles.py` | Validate account lists and resolve counts or additive upgrades |
| `launcher.pyw` | Read local configuration, lock the launch sequence and request isolated profile launches |
| `tests/test_launcher.py` | Check launch order, failure handling and configuration validation |

The Python modules use the standard library. Setup requires Git to obtain the profile engine and PowerShell to create `.lnk` files through Windows Script Host's shortcut interface.

## Install into a durable user directory

The default target is `%LOCALAPPDATA%\CodexTrioLauncher`. Keeping the runtime outside a temporary download folder gives shortcuts a stable target.

```powershell
python setup.py --profiles "Work" "Personal" "Client"
```

To choose a different installation directory, pass `--install-dir`.

```powershell
python setup.py --install-dir "$env:LOCALAPPDATA\MyAgentWorkspace" --profiles "Work" "Personal" "Client"
```

For an installation check that creates runtime files and profile directories without desktop shortcuts, use `--no-shortcuts`.

```powershell
python setup.py --install-dir "$env:TEMP\agent-launcher-test" --no-shortcuts
```

## Set a count or add accounts later

```powershell
# Start with five generated profile names.
python setup.py --count 5

# Grow an existing installation with named profiles.
python setup.py --add-profiles "Research" "Studio"
```

`--profiles`, `--count` and `--add-profiles` are mutually exclusive. Setup reuses the saved manager path and names when selection options are omitted. It creates each selected directory before atomically publishing the new configuration. A setup lock prevents concurrent installers from changing one installation at the same time.

The installed `profiles.py` module shares validation between setup and launch. Existing three-profile JSON configurations remain valid. Use setup to install both modules when upgrading an older version.

## Configure profile names and the manager path

Setup generates a local `config.json` next to the installed launcher.

```json
{
  "manager_path": "C:\\Users\\YOUR_NAME\\AppData\\Local\\CodexTrioLauncher\\ai-multi-instance",
  "profiles": ["Work", "Personal", "Client"]
}
```

The launcher requires one or more distinct names and a manager folder containing `engine.py`. Setup validates Windows-compatible names with the profile engine. Use setup to create any new profile directories and shortcuts.

## Launch profiles through the existing engine

The launch function calls `engine.initialize_runtime()`, selects `engine.CODEX` for the process and requests each profile with `engine.launch_profile(name)`.

That upstream API supplies profile-specific `CODEX_HOME` and `CODEX_ELECTRON_USER_DATA_PATH` values, and launches the installed desktop client with a separate user-data directory. [Pinned launch engine](https://github.com/Zoltak-Dev/ai-multi-instance/blob/6d76e9c372a81565dbc6ac965861a8330c4f51c2/engine.py).

The wrapper makes direct isolated launch requests so a blank profile can open for first sign-in. It adds a two-second interval between requests. The client handles reuse through its profile-specific singleton scope.

## Preserve active sessions on repeated clicks

`launch.lock` is opened and locked with Windows' `msvcrt` file locking. While one sequence holds the lock, another click exits. When the process exits, Windows releases its lock, even if the lock file remains on disk.

After a sequence has finished, another click sends new profile-open requests. Root-process IDs were checked before and after this operation on three running profiles and remained unchanged.

## Continue after a profile launch fails

Each profile launch has its own exception handling. Failures are collected, the remaining profiles are attempted, and a Windows dialog reports which requests failed. The process exits with a nonzero status when failures were collected.

A successful process launch request can still lead to a later client startup failure. The user-facing verification checklist therefore includes checking the windows and identities after launch.

## Create the Windows desktop shortcut

Setup locates `pythonw.exe` next to the Python interpreter. The shortcut uses that executable with the installed `.pyw` path as its argument, so a console window is hidden during ordinary startup.

You can also create a shortcut manually through **Desktop → New → Shortcut** with this target, adjusted for your installed paths.

```text
"C:\path\to\pythonw.exe" "C:\Users\YOUR_NAME\AppData\Local\CodexTrioLauncher\launcher.pyw"
```

Name it **Multi-Agent Launcher**. To open one configured profile, append these arguments.

```text
--profile "Work"
```

Setup passes values into PowerShell through environment variables and constructs shortcut arguments with `subprocess.list2cmdline`. Existing shortcuts with conflicting targets are preserved.

## Local state and public source code

| Local runtime path | Contents |
| --- | --- |
| `profiles.py` | Validate account lists and resolve counts or additive upgrades |
| `launcher.pyw` | Installed launch logic |
| `config.json` | Manager path and profile names |
| `ai-multi-instance/` | Downloaded profile engine |
| `CodexProfiles/<name>/.codex` under the manager | Local Codex state |
| `CodexProfiles/<name>/electron` under the manager | Electron app data |

Profile directories can contain sign-in material and conversation history. Keep runtime directories and backups private. Publish source code from a clean checkout when sharing the project. The included `.gitignore` covers common local state directories and credential filenames.

## Validate a new provider adapter

Document its executable discovery, account-state selection, credential storage and process-reuse mechanism. Test the same operations through the real shortcut used by users. Repeat with one account already open, all accounts open, one launch failure and simultaneous clicks. Confirm that ongoing work stays available.

The [Claude Code guide](multiple-claude-code-accounts.md) and [Antigravity research guide](google-antigravity-multiple-accounts.md) describe the current entry points for additional providers.
