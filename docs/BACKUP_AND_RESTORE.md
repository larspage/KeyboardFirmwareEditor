# Backup and Restore Guide

> **Read this entire document before making any firmware changes.**
> Flashing modified firmware can reset your keymap. A failed flash can leave your keyboard
> in an inconsistent state. Both problems are recoverable — but only if you backed up first.

---

## Silakka54 — Pre-Built Firmware Files

Both firmware files have been pre-built and saved in this project:

| File | What it is |
|---|---|
| `firmware/silakka54_vial_ORIGINAL.uf2` | Stock silakka54 Vial firmware — no changes — use this to restore |
| `firmware/silakka54_vial_MODIFIED.uf2` | Modified firmware with `CONSOLE_ENABLE` + layer broadcast — flash this to enable KBLayoutWindow |

> **If anything goes wrong after flashing the modified firmware**, drag `silakka54_vial_ORIGINAL.uf2`
> onto the keyboard in bootloader mode. You're back to stock.

To rebuild either file from source:
```bash
# Rebuild modified (feature/console-layer-broadcast branch)
cd ~/vial-qmk
git checkout feature/console-layer-broadcast
qmk compile -kb silakka54 -km vial

# Rebuild original (stock, no changes)
cd ~/vial-qmk
git checkout upstream/vial -- keyboards/silakka54/keymaps/vial/rules.mk keyboards/silakka54/keymaps/vial/keymap.c
qmk compile -kb silakka54 -km vial
git checkout feature/console-layer-broadcast -- keyboards/silakka54/keymaps/vial/rules.mk keyboards/silakka54/keymaps/vial/keymap.c
```

---

## Before You Start — Required Backups

You need two backups before touching anything:

1. **Your keymap/layout** — the key assignments, layers, and macros you've configured
2. **Your original firmware** — already saved at `firmware/silakka54_vial_ORIGINAL.uf2`

Do not skip the keymap backup.

---

## Step 1 — Back Up Your Keymap

Your keymap lives in the keyboard, not on your computer. If you reflash without backing up, your layout is gone.

### Using Vial

1. Open the Vial desktop app
2. Connect your keyboard
3. **File → Save current layout**
4. Save as a `.vil` file — name it something descriptive, e.g. `my-keyboard-backup-2026-03-13.vil`
5. Store it somewhere you won't lose it (not just your Downloads folder)

### Using VIA

1. Open VIA (desktop app or [usevia.app](https://usevia.app))
2. Connect your keyboard
3. **Save** button in the top-right → saves a `.json` file
4. Store it alongside your Vial backup if you use both

---

## Step 2 — Back Up Your Firmware

> **Warning:** Many keyboards do not allow you to read firmware back off the device.
> Your only reliable backup is the original firmware file **before you flash anything new.**
> If you no longer have it, download it now from the source before proceeding.

### Where to find original firmware

| Firmware | Source |
|---|---|
| QMK | [github.com/qmk/qmk_firmware](https://github.com/qmk/qmk_firmware) — find your keyboard under `keyboards/` |
| Vial | [github.com/vial-kb/vial-qmk](https://github.com/vial-kb/vial-qmk) — same structure |
| VIA | [usevia.app](https://usevia.app) links to per-keyboard firmware, or check your keyboard's GitHub repo |
| ZMK | [zmk.dev](https://zmk.dev) — GitHub Actions builds firmware per-board |
| KMK | [github.com/KMKfw/kmk_firmware](https://github.com/KMKfw/kmk_firmware) |
| Kaleidoscope | [github.com/keyboardio/Kaleidoscope](https://github.com/keyboardio/Kaleidoscope) |

Most keyboards also have their own GitHub repository maintained by the creator — check there first. The firmware file for your specific board is usually in a `releases` section or linked from the keyboard's README.

### Saving the firmware file

- For RP2040 boards: the file is a `.uf2`
- For AVR boards (Pro Micro, Elite-C): `.hex`
- For STM32 boards: `.bin` or `.hex`

Save the file with a clear name, e.g. `my-keyboard-original-firmware.uf2`. Keep it with your keymap backup.

### Advanced: read firmware directly off the device

If you want a binary dump of exactly what's on the device right now:

**RP2040:**
```bash
# Install picotool
sudo dnf install picotool   # Fedora
sudo apt install picotool   # Debian/Ubuntu

# Put keyboard in BOOTSEL mode (hold BOOT button, connect USB)
picotool save backup.uf2
```

**AVR (Pro Micro / Elite-C):**
```bash
# Put keyboard in DFU mode (double-tap reset or short RST/GND)
avrdude -p atmega32u4 -c avr109 -P /dev/ttyACM0 -U flash:r:backup.hex:i
```

**STM32:**
```bash
# Put keyboard in DFU mode
dfu-util -a 0 -s 0x08000000 -U backup.bin
```

---

## Flashing Modified Firmware

### Non-split keyboards

1. Back up keymap and firmware (above)
2. Flash the new `.uf2` / `.hex` / `.bin`
3. Verify the keyboard works
4. If something is wrong → see [Restore: Non-split](#restore-non-split) below

### Split keyboards

Split keyboards have two independent MCUs. **Both halves must be flashed to the same firmware version.** A mismatch between halves can cause incorrect layer reporting, missed keypresses, or communication failures between halves.

Flash order:
1. Flash the **left** half first
2. Disconnect left, connect **right** half
3. Flash the right half
4. Reconnect both halves and test

> **Note:** Some split keyboards use separate firmware files for each half
> (e.g. `keyboard_LEFT.uf2` and `keyboard_RIGHT.uf2`). Others use the same file for both.
> Check your keyboard's documentation — flashing the wrong file to a half may not brick it,
> but it will likely cause communication failures.

---

## Restore Scenarios

### Restore: Non-split

**Symptom:** Keyboard not working after flash, wrong behavior, or firmware error.

1. Put the keyboard in bootloader mode (BOOTSEL / double-tap reset / short RST+GND — check your board)
2. Flash your original firmware file
3. Reconnect and test
4. If the keymap reset: open Vial/VIA and load your backup `.vil` / `.json`

---

### Restore: Split — Both Halves Flashed

**Symptom:** Both halves were flashed with the new firmware, but something is wrong.

1. Flash the original firmware to the **left** half
2. Flash the original firmware to the **right** half
3. Reconnect both halves and test
4. If the keymap reset: load your backup in Vial/VIA

---

### Restore: Split — Partial Flash (Left Flashed, Right Was Not)

**Symptom:** Left half was flashed successfully. Right half still has the old firmware. The two halves are now on different firmware versions.

**Option A — Complete the flash (if the new firmware is good):**
1. Flash the new firmware to the right half
2. Both halves are now on the same version
3. Test

**Option B — Roll back both halves (if the new firmware has problems):**
1. Flash the **original** firmware to the left half (it was just changed — restore it)
2. Flash the **original** firmware to the right half (it still has old firmware — restore it to match)
3. Both halves are now back to the original version
4. Test

> Do not leave the halves on mismatched firmware versions. Even if it seems to work,
> the mismatch can cause subtle issues that are hard to diagnose later.

---

### Restore: Split — Partial Flash (Right Flashed, Left Was Not)

Same as above but reversed. The half that was not yet flashed still has the original firmware. Decide whether to complete the flash or roll both back, then flash accordingly.

---

### Restore: Bricked / Unresponsive

If the keyboard is completely unresponsive and won't enter bootloader mode normally:

**RP2040:**
- Hold the BOOT button on the MCU, then connect USB — this forces BOOTSEL mode regardless of firmware state
- The board appears as a USB drive — drag and drop the original `.uf2`

**AVR:**
- Short the RST and GND pins on the MCU twice rapidly — this forces the DFU bootloader
- Flash with `avrdude` using the original `.hex`

**STM32:**
- Short BOOT0 to 3.3V while connecting USB — forces DFU mode
- Flash with `dfu-util` using the original `.bin`

The hardware bootloader on these chips is separate from the QMK firmware and cannot be overwritten by a normal flash. A bricked keyboard is almost always recoverable.

---

## Quick Reference Checklist

Before flashing:
- [ ] Keymap backed up (`.vil` or `.json`)
- [ ] Original firmware file saved
- [ ] For split: both `.uf2` files identified (left and right, if separate)
- [ ] For split: know which half to flash first

After flashing:
- [ ] Keyboard recognized by OS
- [ ] All keys respond correctly
- [ ] Layers switch as expected
- [ ] For split: both halves connected and communicating
- [ ] HID console interface visible (if `CONSOLE_ENABLE` was added)
