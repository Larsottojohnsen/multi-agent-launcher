# Multiple Codex Accounts on Windows

Use your chosen number of separate ChatGPT/Codex desktop accounts on one Windows PC, open them from one shortcut, and arrange them side by side with PowerToys FancyZones.

The included Multi-Agent Launcher uses the official installed ChatGPT desktop client and a local AI Multi-Instance profile engine. Each profile has its own local app state and Codex directory.

## Requirements

- Windows 10 or 11 with an interactive desktop session.
- Official ChatGPT desktop app with Codex, opened at least once.
- Python 3.9+ with `pythonw.exe`, and Git for Windows.
- PowerToys with FancyZones for the column layout.
- The ChatGPT accounts and product access you intend to use.

Check the command-line tools in PowerShell.

```powershell
python --version
git --version
```

Install PowerToys through WinGet or Microsoft's installer.

```powershell
winget install --id Microsoft.PowerToys --exact --source winget
```

[ChatGPT download](https://chatgpt.com/download/), [Python for Windows](https://www.python.org/downloads/windows/), [Git for Windows](https://git-scm.com/downloads/win), [PowerToys installation](https://learn.microsoft.com/en-us/windows/powertoys/install).

## Install the multi-account Codex launcher

```powershell
git clone https://github.com/Larsottojohnsen/multi-agent-launcher.git
cd multi-agent-launcher
python setup.py --profiles "Work" "Personal" "Client"
```

The default installation goes into `%LOCALAPPDATA%\CodexTrioLauncher`. Setup downloads a pinned manager version, creates profile directories, installs the launcher and writes desktop shortcuts.

Use `python setup.py` for the default names **Profile 1**, **Profile 2** and **Profile 3**. Later runs without `--profiles` reuse the saved names. Use `--count 5` to expand an existing list to five accounts, or `--add-profiles "Research" "Studio"` to append named accounts. Supply any number of names with `--profiles`. Choosing new names creates the corresponding directories. Existing profile folders remain available under the manager.

### Reuse a manager you already have

```powershell
python setup.py --manager-path "C:\path\to\ai-multi-instance" --profiles "Work" "Personal" "Client"
```

Choose the folder containing `engine.py`. Matching the existing manager path and exact profile names reuses those profiles. The launcher directly requests isolated launches. When using the upstream manager menu, select Codex with `C` and **Isolated profiles** with `H` in version 2.1.0. [Upstream usage](https://github.com/Zoltak-Dev/ai-multi-instance#use).

## Expand from three accounts to five

```powershell
python setup.py --add-profiles "Research" "Studio"
```

This appends two profiles to the saved list. Existing profile folders remain available, and newly created profiles get their own shortcuts. Open each new shortcut and complete sign-in.

For generated names, use `python setup.py --count 5`. Rerunning setup with no selection options keeps your current list. [Account-count and upgrade guide](configure-multiple-agent-accounts.md).

## Sign in to each ChatGPT account

1. Open **Codex - Work** and complete sign-in with the work account.
2. Open **Codex - Personal** and choose the personal account.
3. Open **Codex - Client** and choose the client account.
4. Check the account view in each window before starting work.

Complete MFA yourself. If the browser keeps proposing the wrong account, choose another account or browser profile in the normal authentication flow.

For an app sign-in problem, close the affected profile window and use the manager's profile sign-in action, `2` in version 2.1.0. This uses the bundled Codex CLI for authentication. Open the profile again when sign-in succeeds. [Upstream authentication instructions](https://github.com/Zoltak-Dev/ai-multi-instance#sign-in-to-a-profile).

## Connect local project folders

Choose **Work in → This computer** and add the relevant existing project folders in each window. UI wording may vary with the app version.

Keep each task in its intended repository. For parallel edits within the same Git repository, consider one worktree per task. Review the changes before merging them. Use different ports for simultaneous development servers, for example `3000`, `3001` and `3002`, using the port option supported by each project.

## Give profiles recognizable themes

Open **Settings → Appearance** in each profile and select **Dark**. Where your client supports custom colors, use these as a starting point.

| Profile | Position | Background | Accent |
| --- | --- | --- | --- |
| Work | Left | `#15243A` | `#78AAFF` |
| Personal | Center | `#261B35` | `#C5A3FF` |
| Client | Right | `#142A24` | `#6EE7B7` |

Check text and button readability after changing colors. Theme settings belong to each profile's app data.

## Create a FancyZones layout for your account count

1. Open PowerToys and enable **FancyZones**.
2. Open the layout editor and select the intended monitor.
3. Choose a template or custom layout matching the number of visible windows. Three columns suit three profiles. For five, try five columns on a sufficiently wide monitor or a grid across your screens.
4. Apply the layout.
5. Hold **Shift** while dragging each window by its title bar into a zone.

Open the individual profile shortcuts one at a time if the windows share the same title. For the three-account example, place Work on the left, Personal in the center and Client on the right. For more accounts, assign each a consistent zone. [Microsoft FancyZones instructions](https://learn.microsoft.com/en-us/windows/powertoys/fancyzones).

The documented configuration uses manual placement. Before adding PowerToys Workspaces, verify that it can consistently identify the configured profiles and place them correctly after a full close and reopen. [PowerToys Workspaces](https://learn.microsoft.com/en-us/windows/powertoys/workspaces).

## Open all accounts when your PC is already running

Double-click **Multi-Agent Launcher** on your desktop. It requests all configured profiles and relies on their separate Electron singletons to reuse running instances.

Hold **Shift** and move each window into the intended FancyZones column. You can also bring up an individual profile with its own shortcut.

For taskbar access, try dragging **Multi-Agent Launcher** onto the taskbar or selecting **Pin to taskbar** when Windows offers that action. Verify that the pinned item launches all configured profiles. Keep the desktop shortcut as the persistent entry point when pinning is unavailable.

## Parallel coding and shared desktop control

Command-line work can run concurrently within system resources and the configured permissions. All profiles share the Windows user, filesystem and local services. Account-specific state directories organize the client state. Windows and Codex permissions govern local file access.

For Computer Use on the shared active desktop, use a manual queue. Let one profile finish its mouse-and-keyboard task before starting the next. Use an embedded browser for local previews when appropriate to the tool. [Computer Use documentation](https://learn.chatgpt.com/docs/computer-use).

## Verify your installation

- Confirm the account, project folder and theme in each window.
- Click **Multi-Agent Launcher** again and confirm that existing sessions remain available.
- Once tasks have finished, close the profile windows and reopen them through the shortcut.
- Arrange each window with Shift-drag.
- In a local task in each profile, run `Get-Location` and `Write-Output (6 * 7)`. Check for the intended directory and `42`.
- Try one harmless Notepad task through Computer Use while the others run terminal commands.

## Troubleshooting multiple Codex profiles

### Clicking the shortcut appears to do nothing

Check for a startup error dialog behind another window. Confirm that Python still exists at the shortcut target, and run the installed launcher with regular Python.

```powershell
python "$env:LOCALAPPDATA\CodexTrioLauncher\launcher.pyw"
```

Inspect the local `config.json` for the intended manager path and profile names. Confirm that the official app opens from Start.

### Setup preserves an existing desktop shortcut

An existing shortcut with the same name and a different target stays available. Start the new install using the command above, or create another shortcut using the [launcher build guide](build-a-one-click-agent-launcher.md).

### The wrong account opens

Use the affected profile's individual shortcut and inspect its account view. Re-authenticate within that profile and confirm the identity before opening project work.

### Windows appear in the same place

Check the selected monitor and active FancyZones layout, then Shift-drag each profile into a separate zone. Automatic per-profile window placement requires separate integration work.

## Update or remove the installation

Run `git pull --ff-only` in the source checkout and rerun `python setup.py` to update the installed launcher. Existing manager installations are reused at their current version. Check compatibility before upgrading the profile engine.

To remove the launcher, remove its shortcuts and retain any profile history you need before deleting the installation directory. When you supplied `--manager-path`, the profile data lives in that external manager directory.

## Related multi-agent account guides

[Multiple Claude Code accounts](multiple-claude-code-accounts.md), [Google Antigravity accounts](google-antigravity-multiple-accounts.md), [one-click launcher implementation](build-a-one-click-agent-launcher.md), [project overview](../README.md).
