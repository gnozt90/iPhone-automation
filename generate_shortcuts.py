#!/usr/bin/env python3
"""Generate iOS Shortcut (.shortcut) files from config.yaml."""

import argparse
import sys
from pathlib import Path

import yaml

from automation.actions import (
    delay, open_app, play_sound, set_brightness,
    set_volume, show_notification, wait_to_return,
)
from automation.app_ids import APPS
from automation.shortcut_builder import ShortcutBuilder

# Maps config action `type` to the builder function.
# Each lambda receives the full action dict and returns a plist-ready dict.
ACTION_BUILDERS = {
    "open_app": lambda p: open_app(APPS.get(p["app"], p["app"])),
    "delay": lambda p: delay(p.get("seconds", 3)),
    "notification": lambda p: show_notification(
        p.get("title", "Notification"),
        p.get("body", ""),
        p.get("sound", True),
    ),
    "set_brightness": lambda p: set_brightness(p.get("level", 50)),
    "set_volume": lambda p: set_volume(p.get("level", 50)),
    "wait_to_return": lambda p: wait_to_return(),
    "play_sound": lambda p: play_sound(),
}


def build_shortcut(cfg: dict) -> ShortcutBuilder:
    builder = ShortcutBuilder(
        name=cfg.get("name", "Automation"),
        icon_color=cfg.get("icon_color", "blue"),
        icon_glyph=cfg.get("icon_glyph", "star"),
    )
    for action_cfg in cfg.get("actions", []):
        action_type = action_cfg.get("type")
        if action_type not in ACTION_BUILDERS:
            print(f"    [warn] Unknown action type '{action_type}' — skipped")
            continue
        builder.add_action(ACTION_BUILDERS[action_type](action_cfg))
    return builder


def generate_all(config_path: str, output_dir: str) -> None:
    with open(config_path) as f:
        config = yaml.safe_load(f)

    automations = config.get("automations", {})
    if not automations:
        print("No automations found in config.")
        return

    print(f"Generating {len(automations)} shortcut(s) → '{output_dir}/'\n")
    generated = []

    for key, cfg in automations.items():
        name = cfg.get("name", key)
        suggested = cfg.get("suggested_time", "—")
        print(f"  [{suggested}]  {name}")
        builder = build_shortcut(cfg)
        path = builder.save(output_dir)
        generated.append((name, suggested, path))
        print(f"           -> {path}")

    print(f"\n{len(generated)} shortcut(s) written.\n")
    _print_instructions(generated)


def _print_instructions(generated: list) -> None:
    width = 60
    print("=" * width)
    print("  NEXT STEPS: TRANSFER & SCHEDULE ON iPHONE")
    print("=" * width)

    print("""
STEP 1 — Copy shortcuts to your iPhone
  AirDrop (easiest):
    Open Finder, select all .shortcut files in shortcuts/,
    and AirDrop them to your iPhone.
    Tap "Add Shortcut" on each prompt.

  iCloud Drive:
    Move the shortcuts/ folder into iCloud Drive.
    On iPhone: Files → iCloud Drive → tap each file → Add Shortcut.

  Email / Messages:
    Attach the .shortcut files to an email to yourself,
    then tap the attachment on iPhone → Add Shortcut.

STEP 2 — Schedule each shortcut to run daily
  On iPhone:
    1. Open the Shortcuts app.
    2. Tap the "Automation" tab (bottom center).
    3. Tap "+" → "Create Personal Automation".
    4. Choose "Time of Day".
    5. Set the time and select "Daily".
    6. Tap "Next" → search for and select your shortcut.
    7. Turn OFF "Ask Before Running" for silent execution.
    8. Tap "Done".

Suggested schedule:
""")
    for name, suggested, _ in generated:
        print(f"  {suggested:>5}  {name}")
    print()


def list_apps() -> None:
    print(f"\n  {'Name':<22} Bundle ID")
    print(f"  {'-'*22} {'-'*42}")
    for name, bundle_id in sorted(APPS.items()):
        print(f"  {name:<22} {bundle_id}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate iOS .shortcut files from config.yaml",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  python generate_shortcuts.py                   # build all shortcuts
  python generate_shortcuts.py -c my.yaml        # custom config file
  python generate_shortcuts.py --list-apps       # show available app names
""",
    )
    parser.add_argument("-c", "--config", default="config.yaml",
                        help="YAML config file (default: config.yaml)")
    parser.add_argument("-o", "--output", default="shortcuts",
                        help="Output directory (default: shortcuts/)")
    parser.add_argument("--list-apps", action="store_true",
                        help="Print all built-in app names and exit")
    args = parser.parse_args()

    if args.list_apps:
        list_apps()
        return

    if not Path(args.config).exists():
        print(f"Error: '{args.config}' not found.")
        sys.exit(1)

    generate_all(args.config, args.output)


if __name__ == "__main__":
    main()
