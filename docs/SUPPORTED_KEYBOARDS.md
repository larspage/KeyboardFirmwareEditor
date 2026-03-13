# Supported Keyboards

All QMK and Vial keyboards are supported. This list is sorted by approximate popularity
and community visibility. Use it to find your keyboard's QMK identifier, MCU type,
and any board-specific notes.

**Compatibility key:**
- ✅ Confirmed working
- 🔲 Expected to work (QMK/Vial, not yet tested)
- ⚠ See notes

---

## How to use this list

1. Find your keyboard below
2. Note the **QMK identifier** and **MCU**
3. Follow [HOW_TO_ADD_YOUR_KEYBOARD.md](HOW_TO_ADD_YOUR_KEYBOARD.md) using those values
4. For flashing, see [FLASHING_BY_MCU.md](FLASHING_BY_MCU.md) for your MCU type

---

## Confirmed working

| Keyboard | QMK identifier | MCU | Split | Notes | Status |
|---|---|---|---|---|---|
| silakka54 | `silakka54` | RP2040 Zero | Yes | Single .uf2 for both halves | ✅ |

---

## Community list

> **This section is a work in progress.**
> Keyboards will be added here sorted by popularity.
> If you have tested a keyboard, open an issue or PR with the details.

### Popular DIY splits (RP2040)

| Keyboard | QMK identifier | MCU | Split | Notes | Status |
|---|---|---|---|---|---|
| Ferris Sweep | `ferris/sweep` | RP2040 | Yes | | 🔲 |
| Corne (crkbd) | `crkbd/rev1` | RP2040 or Pro Micro | Yes | Check which MCU your build uses | 🔲 |
| Sofle | `sofle` | RP2040 or Pro Micro | Yes | Multiple variants — check your build | 🔲 |
| Lily58 | `lily58` | Pro Micro / Elite-C | Yes | AVR — check size headroom | 🔲 |
| Kyria | `splitkb/kyria/rev1` | Pro Micro / Elite-C | Yes | AVR — check size headroom | 🔲 |

### Popular prebuilts (STM32)

| Keyboard | QMK identifier | MCU | Split | Notes | Status |
|---|---|---|---|---|---|
| Keychron Q1 | `keychron/q1/ansi_encoder` | STM32L432 | No | | 🔲 |
| Keychron Q2 | `keychron/q2/ansi_encoder` | STM32L432 | No | | 🔲 |
| Keychron Q3 | `keychron/q3/ansi_encoder` | STM32L432 | No | | 🔲 |
| Keychron V1 | `keychron/v1/ansi_encoder` | STM32F402 | No | | 🔲 |
| GMMK Pro | `gmmk/pro/ansi` | STM32F303 | No | | 🔲 |

### Classic QMK boards (AVR)

| Keyboard | QMK identifier | MCU | Split | Notes | Status |
|---|---|---|---|---|---|
| Planck rev6 | `planck/rev6` | STM32F303 | No | Rev6 is actually STM32, not AVR | 🔲 |
| Planck rev5 | `planck/rev5` | ATmega32u4 | No | AVR — check size | 🔲 |
| Preonic rev3 | `preonic/rev3` | STM32F303 | No | | 🔲 |
| Let's Split | `lets_split/rev2` | ATmega32u4 | Yes | AVR — check size | 🔲 |

---

## Adding to this list

If you test a keyboard:
1. Confirm the QMK identifier with `qmk compile -kb <id> -km vial`
2. Confirm the MCU from the keyboard's `info.json` or README
3. Note whether flashing worked cleanly and any caveats
4. Open a PR or issue at https://github.com/larspage/KeyboardFirmwareEditor

---

## Not supported

| Firmware | Reason |
|---|---|
| ZMK | Different architecture — no QMK `xprintf` or HID console. Layer broadcast requires a different implementation. Most wireless split keyboards (Corne wireless, Sofle wireless) use ZMK. |
| KMK | Python-based firmware. Would require a different approach. |
| Kaleidoscope | Keyboardio only. Different HID stack. |
| QMK keyboards with full AVR flash | If `CONSOLE_ENABLE` causes the firmware to exceed 32KB, it cannot be added. KBLayoutWindow falls back to matrix simulation, which still works. |
