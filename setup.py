"""Install or expand a configurable Codex multi-account launcher on Windows."""

import argparse
import importlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from profiles import resolve_profiles


UPSTREAM_URL = "https://github.com/Zoltak-Dev/ai-multi-instance.git"
UPSTREAM_REVISION = "6d76e9c372a81565dbc6ac965861a8330c4f51c2"


def save_shortcut(path, target, arguments, working_directory, icon):
    # An existing shortcut owned by another installation stays available.
    env = dict(os.environ)
    env.update(
        TRIO_LINK=str(path),
        TRIO_TARGET=str(target),
        TRIO_ARGS=subprocess.list2cmdline(arguments),
        TRIO_WORK=str(working_directory),
        TRIO_ICON=str(icon),
    )
    script = """
$ErrorActionPreference = 'Stop'
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($env:TRIO_LINK)
if ((Test-Path -LiteralPath $env:TRIO_LINK) -and
    (($shortcut.TargetPath -ne $env:TRIO_TARGET) -or
     ($shortcut.Arguments -ne $env:TRIO_ARGS))) {
    Write-Output ('Existing shortcut preserved: ' + $env:TRIO_LINK)
    exit 0
}
$shortcut.TargetPath = $env:TRIO_TARGET
$shortcut.Arguments = $env:TRIO_ARGS
$shortcut.WorkingDirectory = $env:TRIO_WORK
$shortcut.IconLocation = $env:TRIO_ICON
$shortcut.Save()
Write-Output ('Shortcut ready: ' + $env:TRIO_LINK)
"""
    subprocess.run(
        ["powershell", "-NoProfile", "-Command", script], env=env, check=True
    )


def main():
    if os.name != "nt":
        raise RuntimeError("Setup requires Windows.")
    parser = argparse.ArgumentParser(description="Install or expand Multi-Agent Launcher")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--profiles", nargs="+", metavar="NAME", help="Choose the complete active profile list")
    selection.add_argument("--count", type=int, metavar="N", help="Set the active profile count, preserving existing names in order")
    selection.add_argument("--add-profiles", nargs="+", metavar="NAME", help="Append named profiles to the saved list")
    parser.add_argument("--manager-path", type=Path, help="Existing AI Multi-Instance directory")
    parser.add_argument("--install-dir", type=Path)
    parser.add_argument("--no-shortcuts", action="store_true", help="Install without desktop shortcuts")
    args = parser.parse_args()
    root = (args.install_dir or Path(os.environ["LOCALAPPDATA"]) / "CodexTrioLauncher").resolve()
    root.mkdir(parents=True, exist_ok=True)
    import msvcrt

    with (root / "setup.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as error:
            raise RuntimeError("Another setup is running for this installation. Retry after it finishes.") from error
        install(args, root)


def install(args, root):
    config_path = root / "config.json"
    previous = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
    if not isinstance(previous, dict):
        raise ValueError("config.json must contain a JSON object.")
    profiles = resolve_profiles(previous, args.profiles, args.count, args.add_profiles)
    manager = (args.manager_path or Path(previous.get("manager_path", root / "ai-multi-instance"))).resolve()
    source = Path(__file__).resolve().parent
    if not all((source / name).is_file() for name in ("launcher.pyw", "profiles.py")):
        raise RuntimeError("launcher.pyw and profiles.py must be next to setup.py.")
    if not manager.exists():
        manager.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".codex-trio-download-", dir=manager.parent) as download:
            checkout = Path(download) / "ai-multi-instance"
            subprocess.run(["git", "clone", UPSTREAM_URL, str(checkout)], check=True)
            subprocess.run(["git", "-C", str(checkout), "checkout", "--detach", UPSTREAM_REVISION], check=True)
            os.replace(checkout, manager)
    if not (manager / "engine.py").is_file():
        raise RuntimeError("The AI Multi-Instance directory does not contain engine.py.")
    sys.path.insert(0, str(manager))
    engine = importlib.import_module("engine")
    if any(not engine.valid_profile_name(name) for name in profiles):
        raise ValueError("A profile name contains characters Windows does not support.")
    engine.initialize_runtime()
    engine.set_app(engine.CODEX, persist=False)
    exe = engine.find_app_exe()
    if exe is None:
        raise RuntimeError("Install and open the official ChatGPT desktop app with Codex first.")
    # Initialize a fresh manager. Existing manager settings are retained.
    with engine.file_lock(engine.STATE_FILE.with_suffix(".lock")):
        state = engine._load_state()
        state.setdefault("selected_app", "codex")
        state.setdefault("codex_shared_history", False)
        engine._save_state(state)
    for name in profiles:
        engine.create_profile(name)
        engine.profile_env(name)
    for name in ("profiles.py", "launcher.pyw"):
        target = root / name
        if source / name != target:
            temporary = target.with_suffix(".tmp")
            shutil.copyfile(source / name, temporary)
            os.replace(temporary, target)
    target = root / "launcher.pyw"
    config = dict(previous, manager_path=str(manager), profiles=profiles)
    temporary = config_path.with_suffix(".tmp")
    temporary.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, config_path)
    if not args.no_shortcuts:
        pythonw = Path(sys.executable).with_name("pythonw.exe")
        if not pythonw.is_file():
            raise RuntimeError("pythonw.exe is missing next to the Python executable.")
        desktop = engine.desktop_dir()
        save_shortcut(desktop / "Multi-Agent Launcher.lnk", pythonw, [str(target)], root, exe)
        for name in profiles:
            save_shortcut(desktop / f"Codex - {name}.lnk", pythonw,
                          [str(target), "--profile", name], root, exe)
    print(f"Installation ready in {root}")
    print("Profiles: " + ", ".join(profiles))
    print("Launch Multi-Agent Launcher and complete sign-in for each new profile.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Setup stopped: {error}", file=sys.stderr)
        sys.exit(1)
