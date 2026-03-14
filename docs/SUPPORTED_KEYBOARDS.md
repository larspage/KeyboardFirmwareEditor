# Supported Keyboards

**Compatibility key:**
- ✅ Confirmed working
- 🔲 Expected to work (QMK/Vial, not yet tested)
- ⚠ See notes (usually AVR size risk)
- ❌ Not supported

---

## How to use this list

1. Find your keyboard below
2. Note the **QMK identifier** and **MCU**
3. Follow [HOW_TO_ADD_YOUR_KEYBOARD.md](HOW_TO_ADD_YOUR_KEYBOARD.md)
4. For flashing, see [FLASHING_BY_MCU.md](FLASHING_BY_MCU.md) for your MCU type

**About the Layout / Hardware Repo column:**
The graphical layout you see in Vial/VIA comes from a keyboard-definition JSON file, not
from open PCB hardware. Many commercial boards publish only the JSON (enough for Vial to
draw the layout and remap keys) without releasing PCB schematics. The column links to
wherever those files live — firmware repo, VIA definitions repo, or full open-hardware repo
depending on what the designer published.

---

## QMK / Vial — Supported

### Confirmed working

| Keyboard | QMK identifier | MCU | Split | Config | Layout / Hardware repo | Status |
|---|---|---|---|---|---|---|
| silakka54 | `silakka54` | RP2040 Zero | Yes | Vial | https://github.com/Squalius-cephalus/silakka54 | ✅ |

### Popular prebuilts — STM32

> STM32 keyboards have ample flash. `CONSOLE_ENABLE` has no size impact.
> Flash via DFU — see [FLASHING_BY_MCU.md → STM32](FLASHING_BY_MCU.md#stm32).

| Keyboard | QMK identifier | MCU | Split | Config | Layout / Hardware repo | Status |
|---|---|---|---|---|---|---|
| Keychron Q1 | `keychron/q1/ansi_encoder` | STM32L432 | No | VIA/Vial | https://github.com/Keychron | 🔲 |
| Keychron Q1 Max | `keychron/q1_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron Q1 Pro | `keychron/q1_pro/ansi_encoder` | STM32L432 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron Q3 | `keychron/q3/ansi_encoder` | STM32L432 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron Q3 Max | `keychron/q3_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron Q5 Max | `keychron/q5_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron Q13 Max | `keychron/q13_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | Alice layout — https://github.com/Keychron | 🔲 |
| Keychron V3 Max | `keychron/v3_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron V5 Max | `keychron/v5_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Keychron V6 Max | `keychron/v6_max/ansi_encoder` | ARM Cortex-M4 | No | VIA | https://github.com/Keychron | 🔲 |
| Glorious GMMK Pro | `gmmk/pro/ansi` | STM32F303 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/gmmk/pro | 🔲 |
| Glorious GMMK 3 Wireless | `gmmk/gmmk3` | STM32 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/gmmk | 🔲 |
| Drop CTRL | `drop/ctrl/rev1` | ATSAMD51 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/drop/ctrl | 🔲 |
| Drop ALT | `drop/alt/rev1` | ATSAMD51 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/drop/alt | 🔲 |
| Drop CTRL V2 | `drop/ctrl/rev2` | STM32 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/drop/ctrl | 🔲 |
| Drop ALT V2 | `drop/alt/rev2` | STM32 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/drop/alt | 🔲 |
| Drop SHIFT V2 | `drop/shift/rev2` | STM32 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/drop/shift | 🔲 |
| CannonKeys (all models) | varies | STM32/ATmega32U4 | No | VIA | VIA JSONs: https://docs.cannonkeys.com/via-json-loading/ | 🔲 |

> **Keychron special editions note:** Q1 Orange/Yellow/Gold/Red/Retro/Green/Purple use
> ATmega32U4 (AVR), not STM32. Check your exact model — flashing method differs.

### Popular DIY splits — RP2040

> Flash via drag-and-drop — see [FLASHING_BY_MCU.md → RP2040](FLASHING_BY_MCU.md#rp2040).

| Keyboard | QMK identifier | MCU | Split | Config | Layout / Hardware repo | Status |
|---|---|---|---|---|---|---|
| silakka54 | `silakka54` | RP2040 Zero | Yes | Vial | https://github.com/Squalius-cephalus/silakka54 | ✅ |
| Ferris Sweep | `ferris/sweep` | RP2040 | Yes | Vial | https://github.com/davidphilipbarr/Sweep | 🔲 |
| Waveshare RP2040-Keyboard-3 | `waveshare/rp2040_keyboard_3` | RP2040 | No | VIA | https://github.com/qmk/qmk_firmware/tree/master/keyboards/waveshare | 🔲 |

### Popular DIY splits — AVR (ATmega32U4)

> ⚠ **Check firmware size before flashing.** ATmega32U4 has 32KB flash.
> `CONSOLE_ENABLE` adds ~2KB. Build first and check the output for size warnings.
> See [FLASHING_BY_MCU.md → AVR](FLASHING_BY_MCU.md#avr-atmega32u4).

| Keyboard | QMK identifier | MCU | Split | Config | Layout / Hardware repo | Status |
|---|---|---|---|---|---|---|
| Corne (crkbd) | `crkbd/rev1` | ATmega32U4 or RP2040 | Yes | VIA/Vial | https://github.com/foostan/crkbd | ⚠ |
| Sofle | `sofle/rev1` | ATmega32U4 or RP2040 | Yes | VIA/Vial | https://github.com/josefadamcik/SofleKeyboard | ⚠ |
| Lily58 | `lily58` | ATmega32U4 | Yes | VIA/Vial | https://github.com/kata0510/Lily58 | ⚠ |
| Kyria | `splitkb/kyria/rev1` | ATmega32U4 | Yes | VIA/Vial | https://github.com/splitkb/kyria | ⚠ |
| Planck rev5 | `planck/rev5` | ATmega32U4 | No | VIA/Vial | https://github.com/olkb/planck-hardware | ⚠ |
| Planck rev6 | `planck/rev6` | STM32F303 | No | VIA/Vial | https://github.com/olkb/planck-hardware | 🔲 |
| Preonic rev3 | `preonic/rev3` | STM32F303 | No | VIA/Vial | https://github.com/olkb/preonic-hardware | 🔲 |
| Let's Split | `lets_split/rev2` | ATmega32U4 | Yes | VIA/Vial | https://github.com/climbalima/let-s-Split-v2 | ⚠ |
| Ergodox EZ | `ergodox_ez` | ATmega32U4 | Yes | Oryx/VIA | https://github.com/zsa/ergodox-ez-firmware | 🔲 |

---

## ZMK — Not supported (yet)

ZMK is used by wireless split keyboards running on nRF52840. It does not have QMK's
`xprintf` / HID console interface. KBLayoutWindow falls back to matrix simulation for
these keyboards.

> Many popular splits exist in **both** wired (QMK) and wireless (ZMK) variants.
> If your board has a **nice!nano** controller, it's ZMK.
> If it has a **Pro Micro or Elite-C**, it's QMK.

| Keyboard | MCU | Hardware repo | Notes |
|---|---|---|---|
| Corne / crkbd (wireless) | nRF52840 (nice!nano) | https://github.com/foostan/crkbd | Wired version is QMK |
| Kyria (wireless) | nRF52840 (nice!nano) | https://github.com/splitkb/kyria | Wired version is QMK |
| Ferris Sweep (wireless) | nRF52840 (nice!nano) | https://github.com/davidphilipbarr/Sweep | Wired version is QMK |
| Lily58 (wireless) | nRF52840 | https://github.com/kata0510/Lily58 | Wired version is QMK |
| Sofle (wireless) | nRF52840 | https://github.com/josefadamcik/SofleKeyboard | Wired version is QMK |
| Kinesis Advantage360 Pro | nRF52840 | https://kinesis-ergo.com | Kinesis Clique configurator |

---

## Proprietary firmware — Not supported

| Keyboard | Notes |
|---|---|
| Ducky One 2 Mini / One X / One 3 | Nuvoton MCU, proprietary Ducky firmware |
| Leopold FC660C / FC660M | Hardware DIP switches only |
| Varmilo VA87M / VA104M | Proprietary ISPtool (Chinese-language only) |

---

## Resources

### Where VIA / Vial layout JSON files come from

The graphical layout in Vial/VIA is driven by a keyboard-definition JSON. These are
generated from [Keyboard Layout Editor (KLE)](http://www.keyboard-layout-editor.com)
output plus matrix mapping, then stored in one of these places:

| Source | What it contains | URL |
|---|---|---|
| VIA keyboard definitions | Official VIA JSONs for all VIA-enabled boards | https://github.com/the-via/keyboards |
| VIA app source | VIA desktop/web configurator | https://github.com/the-via/app |
| VIA QMK userspace | Keymaps/VIA configs paired with definitions | https://github.com/the-via/qmk_userspace_via |
| VIA specification | JSON schema, KLE usage docs | https://caniusevia.com/docs/specification |
| Vial porting guide | How to create/convert Vial JSON from KLE | https://get.vial.today/docs/porting-to-via.html |
| CannonKeys VIA JSONs | Good real-world VIA JSON examples | https://docs.cannonkeys.com/via-json-loading/ |
| Keeb.io VIA docs | Vendor JSON examples and loading instructions | https://docs.keeb.io/via |

> For Vial boards, the JSON usually lives in the board's firmware repo alongside `keymap.c`.
> For VIA boards, check `the-via/keyboards` first — that's the canonical store.

### Tools for working with layout JSON

| Tool | Purpose | URL |
|---|---|---|
| Keyboard Layout Editor (KLE) | Design key positions visually, export JSON | http://www.keyboard-layout-editor.com |
| qmk2via | Convert QMK `info.json` → VIA JSON | https://github.com/misterkeebs/qmk2via |
| QMK Configurator | Browse QMK keyboards, build firmware online | https://config.qmk.fm |
| QMK Toolbox | Flash firmware (Windows/macOS GUI) | https://github.com/qmk/qmk_toolbox/releases |

### Open hardware collections

| Resource | URL |
|---|---|
| Awesome Mechanical Keyboard (open PCBs, layouts) | https://github.com/Keycapsss/awesome-mechanical-keyboard |
| Awesome Keebs (keeb projects with layout/PCB info) | https://github.com/EanNewton/Awesome-Keebs |
| ai03 Keyboard PCB Design Guide | https://wiki.ai03.com/books/pcb-design |

---

## MCU quick reference

| MCU | Flash | Common use | Flashing method |
|---|---|---|---|
| ATmega32U4 | 32KB ⚠ | Classic DIY, Pro Micro, Elite-C | avrdude / QMK Toolbox |
| STM32F303 | 256KB | GMMK Pro, Planck rev6 | dfu-util / QMK Toolbox |
| STM32L432 | 128KB | Keychron Q series | dfu-util / QMK Toolbox |
| STM32 (generic) | 128–512KB | Drop V2, modern custom | dfu-util / QMK Toolbox |
| ATSAMD51 | 512KB–1MB | Drop CTRL/ALT original | dfu-util / QMK Toolbox |
| RP2040 | 2MB (ext) | Modern DIY, silakka54 | Drag .uf2 onto RPI-RP2 |
| nRF52840 | 1MB | nice!nano, wireless splits | ZMK — not supported |

---

## Contributing

Tested a keyboard not on the confirmed list? Open a PR at
https://github.com/larspage/KeyboardFirmwareEditor with:
- QMK identifier
- MCU type
- Hardware / layout repo URL if known
- Any board-specific notes (size warnings, split behaviour, etc.)
