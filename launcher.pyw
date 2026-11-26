"""Open isolated Codex profiles using AI Multi-Instance's launch engine."""

import argparse
import ctypes
import importlib
import json
import os
from pathlib import Path
import sys
import time


def read_config(path):
    config = json.loads(path.read_text(encoding="utf-8"))
    profiles = config.get("profiles")
    if (
        not isinstance(profiles, list)
        or len(profiles) != 3
        or any(not isinstance(name, str) or not name.strip() for name in profiles)
        or len({name.casefold() for name in profiles}) != 3
    ):
        raise ValueError("Choose three distinct profile names in config.json.")
    manager = config.get("manager_path")
    if not isinstance(manager, str) or not (Path(manager) / "engine.py").is_file():
        raise ValueError("manager_path must point to the AI Multi-Instance directory.")
    return config


def launch_profiles(engine, names):
    failures = []
    engine.initialize_runtime()
    engine.set_app(engine.CODEX, persist=False)
    for name in names:
        try:
            if not engine.valid_profile_name(name):
                raise ValueError("Invalid profile name")
            # This API always supplies isolated Electron and Codex directories.
            # Electron's per-profile singleton reuses an already-open instance.
            engine.launch_profile(name)
        except Exception as error:
            failures.append(f"{name} — {type(error).__name__}: {error}")
        time.sleep(2)
    return failures


def main():
    import msvcrt

    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Launch three isolated Codex profiles")
    parser.add_argument("--profile", help="Launch one configured profile")
    args = parser.parse_args()
    config = read_config(root / "config.json")
    names = config["profiles"]
    if args.profile:
        if args.profile not in names:
            raise ValueError("The profile is missing from config.json.")
        names = [args.profile]

    with (root / "launch.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            return 0
        sys.path.insert(0, config["manager_path"])
        engine = importlib.import_module("engine")
        failures = launch_profiles(engine, names)
    if failures:
        ctypes.windll.user32.MessageBoxW(
            0, "\n\n".join(failures), "Codex Trio — launch errors", 0x10
        )
        return 1
    return 0


if __name__ == "__main__":
    try:
        if os.name != "nt":
            raise RuntimeError("Codex Trio requires Windows.")
        sys.exit(main())
    except Exception as error:
        if os.name == "nt":
            ctypes.windll.user32.MessageBoxW(0, str(error), "Codex Trio", 0x10)
        else:
            print(str(error), file=sys.stderr)
        sys.exit(1)
