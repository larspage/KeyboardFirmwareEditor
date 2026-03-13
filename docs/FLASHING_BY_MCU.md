# Flashing Guide by MCU Type

This guide covers how to flash firmware for the three MCU families used in QMK/Vial keyboards.
Find your MCU in the table below, then follow the matching section.

---

## Which MCU does my keyboard use?

| If your keyboard looks like… | MCU | Section |
|---|---|---|
| Modern DIY split (Corne, Sofle, Ferris Sweep, silakka54) — small RP2040 Zero or Pico module | RP2040 | [→ RP2040](#rp2040) |
| Older DIY split or 60–65% (Lily58, Kyria, classic Planck, Preonic) — Pro Micro or Elite-C footprint | AVR (ATmega32u4) | [→ AVR](#avr-atmega32u4) |
| Modern prebuilt (Keychron Q/V series, GMMK Pro, KBDfans KBD75v3) | STM32 | [→ STM32](#stm32) |
| Not sure | Check your keyboard's GitHub repo — the MCU is listed in `info.json` or the README | — |

---

## RP2040

**Used by:** silakka54, Ferris Sweep, most new DIY boards, any board with a Raspberry Pi Pico or RP2040 Zero module.

**Firmware format:** `.uf2`

**Flash method:** BOOTSEL drag-and-drop — no software required.

### Entering bootloader mode

1. Unplug the keyboard
2. Hold the **BOOT** (or BOOTSEL) button on the RP2040 chip
3. While holding BOOT, plug in USB
4. Release BOOT
5. A USB drive named `RPI-RP2` appears on your desktop

> **Split keyboards:** do one half at a time. Unplug both halves, flash left, unplug left, flash right.

### Flashing

**Option A — file manager:** drag and drop the `.uf2` file onto the `RPI-RP2` drive.

**Option B — terminal (more reliable on Linux):**
```bash
cp /path/to/firmware.uf2 /media/$USER/RPI-RP2/
sync
```

The drive disappears automatically when the flash completes. Do not manually eject it.

### Verifying

Replug normally and check:
```bash
python3 -c "import hid; [print(d) for d in hid.enumerate() if d.get('usage_page') == 0xFF31]"
```
Output with `usage_page: 65329` and `usage: 116` confirms the HID console is live.

### Size note

RP2040 has 2MB of flash. `CONSOLE_ENABLE` adds ~2KB. No size concern.

---

## AVR (ATmega32u4)

**Used by:** Pro Micro, Elite-C, SparkFun Pro Micro, original Planck/Preonic (rev 6 and earlier), Lily58, Kyria, most older DIY boards.

**Firmware format:** `.hex`

**Flash method:** DFU over USB via `avrdude` or QMK Toolbox.

### ⚠ Size warning

ATmega32u4 has 32KB of flash. Most keyboards use 28–30KB at baseline.
`CONSOLE_ENABLE` adds approximately 2KB. **Check your build output for size warnings before flashing.**

If the build reports something like:
```
Program:   31800 bytes (97.0% Full)
```
…you are at risk. At 100% the build will fail. At 95%+ it may flash but behave unpredictably.

**If you are at or near the limit:** do not add `CONSOLE_ENABLE`. The matrix simulation fallback in KBLayoutWindow will still work.

### Entering bootloader mode

**Method 1 — double-tap reset:** tap the reset button on the MCU twice quickly. The keyboard
briefly disconnects and reconnects in DFU mode. You have ~8 seconds to flash before it exits.

**Method 2 — short RST+GND:** with a wire or paperclip, briefly short the RST and GND pins
on the MCU twice in quick succession. Same 8-second window.

> **Split keyboards:** do one half at a time.

### Flashing with QMK Toolbox (recommended for most users)

1. Download [QMK Toolbox](https://github.com/qmk/qmk_toolbox/releases)
2. Open QMK Toolbox
3. Load your `.hex` file
4. Put keyboard in DFU mode (double-tap reset)
5. QMK Toolbox auto-detects and flashes

### Flashing with avrdude (command line)

```bash
# Put keyboard in DFU mode first, then:
avrdude -p atmega32u4 -c avr109 -P /dev/ttyACM0 -U flash:w:firmware.hex:i
```

The port (`/dev/ttyACM0`) may vary — check `dmesg` after entering DFU mode to find the correct port.

### Verifying

Same HID console check as RP2040:
```bash
python3 -c "import hid; [print(d) for d in hid.enumerate() if d.get('usage_page') == 0xFF31]"
```

---

## STM32

**Used by:** Keychron Q series, Keychron V series, GMMK Pro, KBDfans KBD75v3, many prebuilt boards.

**Firmware format:** `.bin` (sometimes `.hex`)

**Flash method:** DFU over USB via `dfu-util` or QMK Toolbox.

### Entering bootloader mode

**Method 1 — QMK bootmagic:** if the keyboard has QMK installed, hold the top-left key while
plugging in USB. This enters the bootloader directly (no physical button needed on most boards).

**Method 2 — reset button:** some boards have a reset button on the underside. Press it while
plugged in to enter DFU mode.

**Method 3 — BOOT0 pin:** for boards without a reset button:
1. Locate the BOOT0 pin or jumper on the PCB
2. Short BOOT0 to 3.3V while connecting USB
3. The keyboard appears as a DFU device

> **Split keyboards:** uncommon on STM32, but if present, flash one half at a time.

### Flashing with QMK Toolbox (recommended)

1. Download [QMK Toolbox](https://github.com/qmk/qmk_toolbox/releases)
2. Load your `.bin` or `.hex` file
3. Put keyboard in DFU mode
4. Flash

### Flashing with dfu-util (command line)

```bash
# Install dfu-util
sudo dnf install dfu-util   # Fedora
sudo apt install dfu-util   # Debian/Ubuntu

# Put keyboard in DFU mode, then:
dfu-util -a 0 -s 0x08000000:leave -D firmware.bin
```

### Verifying

Same HID console check:
```bash
python3 -c "import hid; [print(d) for d in hid.enumerate() if d.get('usage_page') == 0xFF31]"
```

### Size note

STM32 boards typically have 256KB–512KB of flash. `CONSOLE_ENABLE` has no practical size impact.

---

## Restore / recovery

If anything goes wrong after flashing, see [BACKUP_AND_RESTORE.md](BACKUP_AND_RESTORE.md).
The hardware bootloader on all three MCU families is separate from the QMK firmware and cannot
be overwritten by a normal flash — a bricked keyboard is almost always recoverable.
