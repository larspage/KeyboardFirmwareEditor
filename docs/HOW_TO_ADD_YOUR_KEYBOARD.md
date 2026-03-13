# How to Add Your Keyboard

This guide walks through adding KBLayoutWindow layer detection to any QMK or Vial keyboard.
The firmware change is two lines — identical for every keyboard.

---

## Before you start

**Supported firmware:** QMK, Vial (QMK fork), VIA (if QMK-based).
ZMK, KMK, and Kaleidoscope are not supported.

**Required backups before touching anything:**
1. Export your current keymap from Vial (File → Save current layout) or VIA (Save button)
2. Note your keyboard's original firmware source so you can restore if needed

See [BACKUP_AND_RESTORE.md](BACKUP_AND_RESTORE.md) for full backup and restore instructions.

---

## Step 1 — Find your keyboard's QMK identifier

The QMK identifier is the path used to find your keyboard in the QMK/Vial-QMK source tree.
It looks like `planck/rev6`, `crkbd/rev1`, or just `lily58`.

**Option A — use the automated patch tool:**
```bash
python3 tools/patch_keyboard.py --list
```
This lists all keyboards in your local Vial-QMK clone. Search for your keyboard name.

**Option B — browse the QMK keyboard list:**
Go to https://config.qmk.fm and search for your keyboard. The identifier shown is what you need.

**Option C — check your keyboard's GitHub repo:**
Most keyboards have a README or wiki that mentions the QMK compile command:
```
qmk compile -kb <identifier> -km vial
                  ^^^^^^^^^^
                  this is your identifier
```

**Option D — check SUPPORTED_KEYBOARDS.md:**
If your keyboard is on the list, the identifier is in the table.

---

## Step 2 — Set up the build environment

You need the Vial-QMK repository and QMK CLI. If you already have these set up, skip to Step 3.

```bash
# Install QMK CLI
pip3 install --user qmk

# Clone Vial-QMK (includes QMK as a base)
git clone https://github.com/vial-kb/vial-qmk --recurse-submodules ~/vial-qmk
cd ~/vial-qmk

# Point QMK CLI at the Vial fork
qmk setup -H ~/vial-qmk

# Install build dependencies (Fedora)
sudo dnf install arm-none-eabi-gcc arm-none-eabi-newlib make

# Install build dependencies (Debian/Ubuntu)
sudo apt install gcc-arm-none-eabi libnewlib-arm-none-eabi make
```

Verify the environment by building the unmodified firmware for your keyboard:
```bash
qmk compile -kb <your-keyboard-id> -km vial
# or if your keyboard uses 'default' keymap:
qmk compile -kb <your-keyboard-id> -km default
```
A clean build here means your environment is ready. Save this unmodified `.uf2`/`.hex`/`.bin`
as your backup before making any changes.

---

## Step 3 — Apply the firmware change

**Option A — automated (recommended):**
```bash
python3 tools/patch_keyboard.py --kb <your-keyboard-id> --km vial
```
The tool will locate the correct files, check if the changes are already present,
and apply them if not. It will print a summary of what it changed.

**Option B — manual:**

Locate the two files for your keyboard:
```
~/vial-qmk/keyboards/<your-keyboard-id>/keymaps/vial/rules.mk
~/vial-qmk/keyboards/<your-keyboard-id>/keymaps/vial/keymap.c
```

**Edit `rules.mk`** — add this line:
```makefile
CONSOLE_ENABLE = yes
```

**Edit `keymap.c`** — add the include and the hook. The include goes near the top with other
includes. The hook function goes anywhere outside of other functions (typically at the bottom):
```c
#include <print.h>

layer_state_t layer_state_set_user(layer_state_t state) {
    uint8_t layer = get_highest_layer(state);
    xprintf("%d", layer);
    return state;
}
```

> **Note:** Use `layer_state_t` and `get_highest_layer()` — not `uint32_t`/`biton32()`.
> The older function signatures appear in older QMK docs but will cause a type conflict
> in modern Vial-QMK.

> **If `layer_state_set_user` is already defined in `keymap.c`:** add only the two lines
> inside the existing function body — do not create a duplicate function.

---

## Step 4 — Build

```bash
cd ~/vial-qmk
qmk compile -kb <your-keyboard-id> -km vial
```

Check the build output for:
- **Success:** `Linking: .build/....elf [OK]` — your firmware file is in `~/vial-qmk/.build/`
- **Size warning (AVR only):** if the output shows `>95% Full`, do not flash — see the
  [AVR size warning in FLASHING_BY_MCU.md](FLASHING_BY_MCU.md#avr-atmega32u4)
- **Type conflict:** if you see an error about `layer_state_set_user` already defined,
  check `keymap.c` for an existing definition and merge the two lines into it

Copy the output firmware file somewhere safe before flashing:
```bash
# Example for RP2040:
cp ~/vial-qmk/.build/<keyboard>_vial.uf2 ./firmware/<keyboard>_MODIFIED.uf2
```

---

## Step 5 — Flash

See [FLASHING_BY_MCU.md](FLASHING_BY_MCU.md) for flashing instructions specific to your MCU.

Quick reference:

| MCU | Method | File type |
|---|---|---|
| RP2040 | Hold BOOT → plug in → drag file onto `RPI-RP2` drive → `sync` | `.uf2` |
| AVR (ATmega32u4) | Double-tap reset → QMK Toolbox or `avrdude` | `.hex` |
| STM32 | DFU mode → QMK Toolbox or `dfu-util` | `.bin` |

**Split keyboards:** flash each half separately using the same firmware file.

---

## Step 6 — Verify

**Check the keyboard still works:** all keys respond, layers switch on the physical keyboard.

**Check the HID console interface is visible:**
```bash
python3 -c "import hid; [print(d) for d in hid.enumerate() if d.get('usage_page') == 0xFF31]"
```
You should see a device with `usage_page: 65329` (0xFF31) and `usage: 116` (0x0074).
If nothing appears, `CONSOLE_ENABLE` may not have been picked up — check the build output.

**Check layer broadcast is working:**
```bash
qmk console
```
Switch layers on your keyboard. You should see the layer number (0, 1, 2…) appear in the
terminal each time you switch.

**Launch KBLayoutWindow** and confirm layer changes are reflected in the app.

---

## Troubleshooting

**Build fails: `layer_state_set_user` redefined**
Your `keymap.c` already has a `layer_state_set_user` function. Add the two lines inside
the existing function instead of creating a new one.

**Build fails: size limit exceeded (AVR)**
`CONSOLE_ENABLE` won't fit. Remove it from `rules.mk`. KBLayoutWindow will fall back to
matrix simulation, which still works.

**HID console check shows nothing after flashing**
- Confirm `CONSOLE_ENABLE = yes` is in `rules.mk` (not commented out)
- Rebuild and reflash — a partial build may have cached the old rules
- On Linux, replug the keyboard after flashing to refresh hidraw device nodes

**qmk console connects but shows no numbers when switching layers**
- Confirm the `layer_state_set_user` function is in `keymap.c`
- For split keyboards: only the master half (usually left, connected to USB) outputs to the console
- Try with only the master half connected to isolate the issue

**KBLayoutWindow shows the keyboard but layer doesn't update**
- Check that the HID console interface is visible (step 6 check command)
- Restart KBLayoutWindow after confirming the console is present
