#!/usr/bin/env python3
"""
patch_keyboard.py — Apply KBLayoutWindow layer broadcast patch to any QMK/Vial keyboard.

Usage:
    python3 patch_keyboard.py --kb <keyboard-id> --km <keymap>
    python3 patch_keyboard.py --kb planck/rev6 --km default
    python3 patch_keyboard.py --kb crkbd/rev1 --km vial
    python3 patch_keyboard.py --list              # list all keyboards in your vial-qmk clone
    python3 patch_keyboard.py --list lily58       # filter list by name

The script:
  1. Locates rules.mk and keymap.c for the given keyboard/keymap
  2. Checks whether CONSOLE_ENABLE and layer_state_set_user are already present
  3. Applies whichever changes are missing (non-destructive — never overwrites existing hooks)
  4. Prints the qmk compile command to run next

By default, looks for the vial-qmk clone at ~/vial-qmk.
Override with --vial-qmk-path.
"""

import argparse
import os
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

CONSOLE_LINE      = "CONSOLE_ENABLE = yes"
PRINT_INCLUDE     = "#include <print.h>"
HOOK_FUNCTION     = """\
layer_state_t layer_state_set_user(layer_state_t state) {
    uint8_t layer = get_highest_layer(state);
    xprintf("%d", layer);
    return state;
}"""

# Markers we check for to detect existing content
CONSOLE_MARKER    = "CONSOLE_ENABLE"
HOOK_MARKER       = "layer_state_set_user"
PRINT_MARKER      = "#include <print.h>"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def find_vial_qmk(override: str | None) -> Path:
    if override:
        p = Path(override).expanduser()
        if not p.is_dir():
            die(f"vial-qmk path not found: {p}")
        return p
    candidates = [
        Path.home() / "vial-qmk",
        Path.home() / "qmk_firmware",
    ]
    for c in candidates:
        if c.is_dir():
            return c
    die(
        "Could not find vial-qmk. Clone it first:\n"
        "  git clone https://github.com/vial-kb/vial-qmk --recurse-submodules ~/vial-qmk\n"
        "Then re-run with --vial-qmk-path ~/vial-qmk"
    )


def die(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def find_keymap_files(vial_qmk: Path, kb: str, km: str):
    """Return (rules_mk_path, keymap_c_path) or die with a helpful message."""
    keymap_dir = vial_qmk / "keyboards" / kb / "keymaps" / km

    if not keymap_dir.is_dir():
        # Try to suggest alternatives
        kb_dir = vial_qmk / "keyboards" / kb
        if kb_dir.is_dir():
            available = [d.name for d in kb_dir.joinpath("keymaps").iterdir()
                         if d.is_dir()] if kb_dir.joinpath("keymaps").is_dir() else []
            die(
                f"Keymap '{km}' not found for keyboard '{kb}'.\n"
                f"Available keymaps: {', '.join(available) or 'none found'}\n"
                f"Try --km default or --km via"
            )
        else:
            die(
                f"Keyboard '{kb}' not found in {vial_qmk / 'keyboards'}.\n"
                f"Run with --list to see available keyboards."
            )

    rules_mk  = keymap_dir / "rules.mk"
    keymap_c  = keymap_dir / "keymap.c"

    if not rules_mk.exists():
        die(f"rules.mk not found at {rules_mk}")
    if not keymap_c.exists():
        die(f"keymap.c not found at {keymap_c}")

    return rules_mk, keymap_c


def patch_rules_mk(rules_mk: Path) -> str:
    """Add CONSOLE_ENABLE if not already present. Returns status string."""
    text = rules_mk.read_text()

    if CONSOLE_MARKER in text:
        # Check if it's already enabled
        if re.search(r"^\s*CONSOLE_ENABLE\s*=\s*yes", text, re.MULTILINE):
            return "already enabled"
        else:
            return "present but not 'yes' — check manually"

    # Append to end of file
    new_text = text.rstrip("\n") + "\n" + CONSOLE_LINE + "\n"
    rules_mk.write_text(new_text)
    return "added"


def patch_keymap_c(keymap_c: Path) -> tuple[str, str]:
    """
    Add #include <print.h> and layer_state_set_user hook if not already present.
    Returns (include_status, hook_status).
    """
    text = keymap_c.read_text()
    include_status = "already present"
    hook_status    = "already present"

    if PRINT_MARKER not in text:
        # Insert after the last #include line
        lines = text.splitlines(keepends=True)
        last_include = -1
        for i, line in enumerate(lines):
            if line.strip().startswith("#include"):
                last_include = i
        if last_include >= 0:
            lines.insert(last_include + 1, PRINT_MARKER + "\n")
        else:
            lines.insert(0, PRINT_MARKER + "\n")
        text = "".join(lines)
        include_status = "added"

    if HOOK_MARKER not in text:
        # Append hook at end of file
        text = text.rstrip("\n") + "\n\n" + HOOK_FUNCTION + "\n"
        hook_status = "added"
    else:
        # Hook exists — check if xprintf is in it
        match = re.search(
            r"layer_state_t\s+layer_state_set_user\s*\([^)]*\)\s*\{([^}]*)\}",
            text, re.DOTALL
        )
        if match and "xprintf" not in match.group(1):
            hook_status = "exists but missing xprintf — check manually"

    keymap_c.write_text(text)
    return include_status, hook_status


def list_keyboards(vial_qmk: Path, filter_term: str = "") -> None:
    keyboards_dir = vial_qmk / "keyboards"
    if not keyboards_dir.is_dir():
        die(f"keyboards/ directory not found in {vial_qmk}")

    results = []
    for rules_mk in sorted(keyboards_dir.rglob("keymaps/*/rules.mk")):
        # path is like keyboards/<kb>/keymaps/<km>/rules.mk
        rel = rules_mk.relative_to(keyboards_dir)
        parts = rel.parts  # e.g. ('planck', 'rev6', 'keymaps', 'vial', 'rules.mk')
        # find 'keymaps' separator
        try:
            km_idx = parts.index("keymaps")
        except ValueError:
            continue
        kb = "/".join(parts[:km_idx])
        km = parts[km_idx + 1]
        results.append((kb, km))

    if filter_term:
        results = [(kb, km) for kb, km in results if filter_term.lower() in kb.lower()]

    if not results:
        print(f"No keyboards found matching '{filter_term}'.")
        return

    print(f"{'Keyboard':<50} {'Keymap'}")
    print("-" * 70)
    for kb, km in results:
        print(f"{kb:<50} {km}")
    print(f"\n{len(results)} result(s)")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Patch a QMK/Vial keyboard to broadcast layer state over HID console."
    )
    parser.add_argument("--kb", help="Keyboard identifier, e.g. planck/rev6")
    parser.add_argument("--km", default="vial",
                        help="Keymap name (default: vial)")
    parser.add_argument("--vial-qmk-path", dest="vial_qmk_path",
                        help="Path to vial-qmk clone (default: ~/vial-qmk)")
    parser.add_argument("--list", nargs="?", const="", metavar="FILTER",
                        help="List available keyboards, optionally filtered by name")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be changed without writing anything")
    args = parser.parse_args()

    vial_qmk = find_vial_qmk(args.vial_qmk_path)
    print(f"Using vial-qmk at: {vial_qmk}")

    if args.list is not None:
        list_keyboards(vial_qmk, args.list)
        return 0

    if not args.kb:
        parser.print_help()
        return 1

    kb = args.kb.strip("/")
    km = args.km

    print(f"\nKeyboard : {kb}")
    print(f"Keymap   : {km}")
    print()

    rules_mk, keymap_c = find_keymap_files(vial_qmk, kb, km)
    print(f"rules.mk : {rules_mk}")
    print(f"keymap.c : {keymap_c}")
    print()

    if args.dry_run:
        print("DRY RUN — no files will be modified.\n")

    # --- rules.mk ---
    if args.dry_run:
        text = rules_mk.read_text()
        if CONSOLE_MARKER in text:
            rules_status = "already present"
        else:
            rules_status = "would add: CONSOLE_ENABLE = yes"
    else:
        rules_status = patch_rules_mk(rules_mk)
    print(f"rules.mk  CONSOLE_ENABLE : {rules_status}")

    # --- keymap.c ---
    if args.dry_run:
        text = keymap_c.read_text()
        inc_status  = "already present" if PRINT_MARKER in text else "would add: #include <print.h>"
        hook_status = "already present" if HOOK_MARKER  in text else "would add: layer_state_set_user"
    else:
        inc_status, hook_status = patch_keymap_c(keymap_c)
    print(f"keymap.c  #include <print.h>      : {inc_status}")
    print(f"keymap.c  layer_state_set_user     : {hook_status}")

    print()

    needs_review = any("manually" in s for s in [rules_status, inc_status, hook_status])
    if needs_review:
        print("⚠  One or more items need manual review — see notes above.")
        print("   Edit the files directly before building.")
    else:
        print("Patch complete. Build with:")
        print(f"  cd {vial_qmk}")
        print(f"  qmk compile -kb {kb} -km {km}")
        print()
        print("Then flash with the instructions in docs/FLASHING_BY_MCU.md.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
