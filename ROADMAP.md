# Keyboard Firmware Editor — Project Roadmap

---

> ## ⚠ Before Making Any Firmware Changes
>
> Read **[docs/BACKUP_AND_RESTORE.md](docs/BACKUP_AND_RESTORE.md)** first.
>
> You need two things before touching any firmware:
> 1. Your keymap exported from Vial or VIA (`.vil` / `.json`)
> 2. The original firmware file (`.uf2` / `.hex` / `.bin`) saved locally
>
> For split keyboards: identify whether your board uses separate LEFT/RIGHT firmware files
> or a single file for both halves. Flash order matters. Partial flashes are recoverable
> but require deliberate steps — see the restore scenarios in the backup guide.

---

## Background & Context

This project exists to solve a specific problem in **KBLayoutWindow**: there is no way to ask
a Vial/QMK keyboard which layer is currently active via the VIA or Vial HID protocol.
The VIA/Vial protocol has no "get current layer" command.

The solution comes from [vizLayer](https://github.com/joeyv120/vizLayer), a Windows-only
proof-of-concept that works by having the **keyboard firmware broadcast its own layer state**
over a separate QMK HID console interface. The app then listens passively — no polling,
no simulation, no guessing.

This project handles the **firmware side** of that solution.

---

## How the Solution Works

### Firmware side (this project)

Add two things to the keyboard firmware and reflash:

**1. `firmware/keymaps/vial/rules.mk`** — enable the HID console:
```
CONSOLE_ENABLE = yes
```

**2. `firmware/keymaps/vial/keymap.c`** — broadcast layer on every change:
```c
#include <print.h>

uint32_t layer_state_set_user(uint32_t state) {
    uint8_t layer = biton32(state);
    xprintf("%d", layer);
    return state;
}
```

`layer_state_set_user` is a QMK hook that fires automatically every time the active
layer changes. `xprintf` sends the layer number as a raw byte over the QMK HID console
interface (USB usage page `0xFF31`, usage `0x0074`).

### App side (KBLayoutWindow)

KBLayoutWindow opens the HID console interface and registers a callback. When the
firmware fires `xprintf`, the app receives the byte and updates the displayed layer.
No matrix simulation. No polling. Event-driven.

---

## Target Hardware

**Primary:** Silakka54
- Creator: [Squalius-cephalus](https://github.com/Squalius-cephalus/silakka54)
- MCU: RP2040 Zero (Raspberry Pi Pico-compatible)
- Firmware: Vial-QMK fork
- Split keyboard — **both halves** must be flashed separately
- Firmware format: `.uf2` (drag-and-drop flashing)
- Firmware wiki: https://github.com/Squalius-cephalus/silakka54/wiki/Firmware-Update

**Future:** Any QMK keyboard with Vial support (see Cross-Platform section below)

---

## Task List

### Phase 1 — Build Environment Setup

- [x] **Install QMK CLI on Fedora** — QMK 1.2.0 installed via `pip3 install --user qmk`
- [x] **Clone Vial-QMK** — cloned to `~/vial-qmk` with all submodules
- [x] **Install build dependencies on Fedora** — `arm-none-eabi-gcc` 15.2.0 + `arm-none-eabi-newlib` installed
- [x] **Run QMK setup** pointing at the Vial-QMK clone
- [x] **Verify the environment** by building the unmodified silakka54 vial keymap — clean build confirmed, original `.uf2` saved to `firmware/silakka54_vial_ORIGINAL.uf2`

### Phase 2 — Fork and Modify

- [x] **Forked** `vial-kb/vial-qmk` → `larspage/vial-qmk` on GitHub
- [x] **Local clone** `~/vial-qmk` rewired: `origin` = larspage fork, `upstream` = vial-kb original
- [x] **Feature branch** `feature/console-layer-broadcast` created and pushed
- [x] **Edited `keyboards/silakka54/keymaps/vial/rules.mk`** — added `CONSOLE_ENABLE = yes`
- [x] **Edited `keyboards/silakka54/keymaps/vial/keymap.c`** — added:
  ```c
  #include <print.h>

  layer_state_t layer_state_set_user(layer_state_t state) {
      uint8_t layer = get_highest_layer(state);
      xprintf("%d", layer);
      return state;
  }
  ```
  Note: vial-qmk uses `layer_state_t` and `get_highest_layer()` — not `uint32_t`/`biton32()` as in older QMK docs.
- [x] **Built modified firmware** — clean build, saved to `firmware/silakka54_vial_MODIFIED.uf2`
- [x] **Single shared `.uf2`** — silakka54 uses one firmware file for both halves

### Phase 3 — Flash and Test

> **Do the backup guide steps first.** See [docs/BACKUP_AND_RESTORE.md](docs/BACKUP_AND_RESTORE.md).

- [ ] **Confirm keyboard type** — split or non-split? Single firmware file or separate LEFT/RIGHT files?
- [ ] **Back up keymap** — export from Vial (File → Save current layout) or VIA before flashing
- [ ] **Save original firmware file** — download from your keyboard's repo/releases if you don't have it locally

**Non-split keyboards:**
- [ ] Put keyboard in bootloader mode
- [ ] Flash the new firmware file
- [ ] Reconnect and verify

**Split keyboards:**
- [ ] **Flash LEFT half:**
  1. Hold BOOT button on the MCU
  2. Connect left half via USB — appears as a USB drive
  3. Copy/drag the LEFT firmware file (or shared file if single-file board)
  4. Wait for the drive to disconnect — flash is complete
- [ ] **Flash RIGHT half** — same process with the RIGHT firmware file (or same file for single-file boards)
- [ ] Reconnect both halves

**Verify firmware is working:**
- [ ] All keys respond correctly
- [ ] Layers switch as expected on the physical keyboard

**Verify HID console interface appears:**
```bash
python3 -c "import hid; [print(d) for d in hid.enumerate() if d.get('usage_page') == 0xFF31]"
```
Should show a device with `usage_page=0xFF31, usage=0x0074`.
If nothing appears, `CONSOLE_ENABLE` may not have been picked up — check the build output for warnings.

- [ ] **Test layer broadcast** using `qmk console`:
  ```bash
  pip install --user pyserial
  qmk console
  # Switch layers on the keyboard — numbers should appear in terminal
  ```
- [ ] **Confirm KBLayoutWindow picks up layer changes** (requires app-side changes —
  see KBLayoutWindow roadmap below)

**If something goes wrong:** See [docs/BACKUP_AND_RESTORE.md](docs/BACKUP_AND_RESTORE.md) —
restore scenarios cover non-split, split (both halves), partial flash (one half done), and bricked boards.

### Phase 4 — Submit to Creator

- [ ] Write a clear PR description explaining:
  - What the change does and why `CONSOLE_ENABLE` is needed
  - That it is opt-in (users must flash the modified firmware)
  - That it enables third-party apps like KBLayoutWindow to display the active layer
  - Link to KBLayoutWindow as the use case
- [ ] Submit PR to https://github.com/Squalius-cephalus/silakka54
- [ ] Optionally open a GitHub issue first to gauge the creator's interest

---

## Cross-Platform / Other Keyboards (Future)

The firmware change is identical for any QMK keyboard. What varies:

| Thing that varies | Notes |
|---|---|
| Keyboard identifier | `silakka54` → whatever `-kb` flag QMK uses for the target board |
| Keymap name | Usually `vial` or `default` |
| `rules.mk` location | `keyboards/<kb>/keymaps/<km>/rules.mk` |
| Firmware format | RP2040 → `.uf2` drag-drop; STM32/ATmega → `.bin`/`.hex` via QMK Toolbox or `dfu-util` |
| Flashing method | RP2040: drag-drop; Pro Micro/Elite-C: double-tap reset + DFU |
| Split keyboard | Both halves must be flashed |

### For General User Documentation (future)

A user-facing guide should cover:
1. "Does your keyboard run QMK or Vial?" — if yes, this works
2. Finding your keyboard's QMK identifier
3. Setting up QMK CLI (link to official docs)
4. The two file edits (identical for all keyboards)
5. Flashing instructions by MCU type
6. How to verify it worked (`qmk console`)
7. Prominent warning: **back up your layout before flashing**

---

## Cautions and Warnings

> **Always back up your Vial layout before flashing.** The Vial desktop app has an
> export function. Use it. Flashing can reset your keymaps.

> **CONSOLE_ENABLE increases firmware size** slightly and adds a USB interface.
> On RP2040 this is not a concern. On smaller AVR chips (Pro Micro etc.) it may
> push firmware close to the size limit — check for size warnings in the build output.

> **The HID console is not encrypted or authenticated.** Any application with the
> right permissions can read it. This is fine for layer numbers but worth noting.

> **Split keyboards must have both halves flashed.** Flashing only one half will
> cause a mismatch and may result in incorrect layer reporting.

---

## Reference Links

| Resource | URL |
|---|---|
| Silakka54 repo | https://github.com/Squalius-cephalus/silakka54 |
| Silakka54 firmware wiki | https://github.com/Squalius-cephalus/silakka54/wiki/Firmware-Update |
| Vial-QMK repo | https://github.com/vial-kb/vial-qmk |
| QMK CLI docs | https://docs.qmk.fm/cli |
| vizLayer (inspiration) | https://github.com/joeyv120/vizLayer |
| QMK layer_state_set_user docs | https://docs.qmk.fm/custom_quantum_functions#layer-change-code |
| Reference clone on this machine | /mnt/data/referenceProjects/vizLayer |

---
---

# KBLayoutWindow — Layer Detection Rework Roadmap

> Both tracks need to land together — firmware broadcasts the layer, app listens for it.
> Canonical project: `/mnt/data/projects/KBLayoutWindow/`

## Current State (as of 2026-02-25)

Layer detection uses `id_get_keyboard_value / id_switch_matrix_state` (VIA command `0x02/0x03`)
to read which physical keys are pressed, then runs a local simulation of QMK's layer
state machine to infer the active layer.

**Known problems:**
- If a TG layer was already toggled before the app connected, initial state is wrong
- The bitmask row/col decoding may not match firmware if `matrix_row_t` is not `uint8_t`
- `read_matrix_state` may silently return `None` if firmware doesn't support the command
- Debug log shows no monitor activity beyond startup — root cause unconfirmed

## Target State

Replace the simulation with a passive HID console listener:

1. On connect, detect whether the HID console interface is present (`usage_page=0xFF31`, `usage=0x0074`)
2. If present: open it, listen for bytes, parse as layer number, update `LayerState` directly
3. If absent: fall back to existing matrix simulation (so non-console keyboards still work)

## Task List

### Phase 1 — HID Console Listener (`src/utils/hid_utils.py`)

- [ ] Add `find_console_interface(devices)` — finds interface with `usage_page=0xFF31` / `usage=0x0074`;
  falls back to `interface_number` detection on Linux where hidapi often reports usage as 0
- [ ] Add `open_console_device(path)` — opens the console interface separately from the VIA interface
- [ ] Add `read_console_layer(device)` — non-blocking read; returns `int` layer or `None`

### Phase 2 — Integrate into KeyboardMonitor (`src/core/keyboard_monitor.py`)

- [ ] Add `_console_device` attribute alongside `_current_device`
- [ ] Add `_has_console` flag — set during `_connect_device`
- [ ] In `_connect_device`: attempt to open console interface; log clearly whether found or not
- [ ] In `_read_and_update_layer`: branch on `_has_console`
  - Console path: read byte → update layer
  - Fallback path: existing matrix simulation
- [ ] In `_close_current_device`: close console interface cleanly

### Phase 3 — Cross-Platform Prep

- [ ] Verify `usage_page` / `usage` detection on Linux (hidapi often returns 0 — need interface_number fallback)
- [ ] Confirm Windows and macOS usage_page detection works as-is
- [ ] Add platform detection notes to `hid_utils.py`

### Phase 4 — Testing

- [ ] Run `diagnose_keyboard.py` against the modified firmware — confirm console interface appears
- [ ] Confirm layer number arrives correctly on layer switch
- [ ] Confirm fallback activates for keyboards without `CONSOLE_ENABLE`
- [ ] Update `STATE/CHANGELOG.md` in the Zoe repo

## File Map

```
src/
  core/
    keyboard_monitor.py   ← main changes (console listener + fallback logic)
    layer_state.py        ← no changes needed
  utils/
    hid_utils.py          ← add console interface functions
    vial_protocol.py      ← no changes needed
    keycode_labels.py     ← no changes needed
  ui/
    keyboard_widget.py    ← no changes needed
    main_window.py        ← no changes needed
```
