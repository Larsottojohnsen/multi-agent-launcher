# Configure Multiple AI Agent Accounts — Start Small and Upgrade from Three to Five

Choose how many Codex desktop profiles open from one shortcut. Start with one account, keep the default three, or create a larger workspace with custom names. The active profile list controls how many launch requests are sent.

## Choose the number of accounts

```powershell
python setup.py --count 1
python setup.py --count 3
python setup.py --count 5
```

Run the command matching your desired count. A new installation generates names such as **Profile 1** through **Profile 5**. An existing installation keeps its saved names in order and generates additional unique names when growing.

The minimum is one profile. There is no hard-coded maximum. Consider memory, CPU, provider permissions and screen space when deciding how many accounts to run concurrently.

## Choose your own profile names

```powershell
python setup.py --profiles "Work" "Personal" "Client" "Research" "Studio"
```

Supply one or more names. This command sets the complete active list in the given order. Names must be unique regardless of letter case and compatible with Windows folder names.

## Upgrade an existing three-account installation to five

Update the source checkout first.

```powershell
git pull --ff-only
```

Then choose one expansion method.

### Add two named accounts

```powershell
python setup.py --add-profiles "Research" "Studio"
```

If the saved profiles are Work, Personal and Client, the new list becomes Work, Personal, Client, Research and Studio. The saved manager path is reused. Existing directories and their saved state stay available. Setup creates the new profile directories and individual shortcuts, and updates the shared launcher configuration.

Open **Codex - Research** and **Codex - Studio**, sign in separately, and choose their project folders. Sign-in for newly created accounts is a manual step.

### Expand to five with generated names

```powershell
python setup.py --count 5
```

For the same starting list, the result is Work, Personal, Client, Profile 4 and Profile 5. Generated names skip case-insensitive collisions with existing names.

### Use a custom installation directory

Pass the same `--install-dir` used for your original installation.

```powershell
python setup.py --install-dir "$env:LOCALAPPDATA\MyAgentWorkspace" --add-profiles "Research" "Studio"
```

For the default installation, omit `--install-dir`. Existing repository installations continue to use `%LOCALAPPDATA%\CodexTrioLauncher`. Earlier **Codex Trio** shortcuts targeting that installation's `launcher.pyw` continue to launch the configured list. The installer also creates the **Multi-Agent Launcher** entry point.

## Rerun setup or reduce the active count

Running `python setup.py` with no selection options keeps the saved profiles. Repeating `--count 5` keeps a five-profile list stable. `--add-profiles` rejects a name already in the list, so use it once for each new account name.

Reducing the count selects the first N names in the saved order.

```powershell
python setup.py --count 3
```

This changes the active launch list. Profile directories and saved state remain available, and running client sessions continue. Existing individual shortcuts can still open a retained profile if it is in the current list. A shortcut for a profile removed from the list reports that it is missing from configuration.

To reactivate accounts with custom names, supply their exact names through `--profiles` or `--add-profiles`. Use the same manager directory to reuse their saved state.

## Local configuration

The installed `config.json` records the manager directory and ordered profile list. A three-profile file from an earlier repository version remains valid. Setup installs the updated launcher and its shared `profiles.py` module together.

Use the setup commands to change the list so profile directories and desktop shortcuts are prepared consistently. `--profiles`, `--count` and `--add-profiles` are mutually exclusive.

## Plan your IDE windows and agent harnesses

Five accounts can use five zones, a grid, several monitors or a smaller number of visible windows with the others available through their individual shortcuts. Configure FancyZones for your preferred visible layout. Terminal workloads can run alongside desktop windows within available resources.

[Multiple IDEs and agent harnesses](multiple-ides-agent-harnesses.md), [complete Codex setup](multiple-codex-accounts-windows.md), [launcher implementation](build-a-one-click-agent-launcher.md).
