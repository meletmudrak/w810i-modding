# Desktop SWF format

Slot: `/tpa/preset/system/desktop/flash/`

## Safe target

- Uncompressed `FWS`, version 4
- 176x220 stage
- Flash 4 AVM1 opcodes
- Bitmaps: `DefineBitsLossless` (tag 20) format 3 or `DefineBitsLossless2` (tag 36) format 5
- Keep the skeleton of a working file and change only what you need

The single-frame `menu_v1` and the 15-frame `equalizer` both worked, so multiple frames are not required.

## Bitmap types

| Type | Observation |
|---|---|
| Tag 20, format 3 | Works (`equalizer`, `gothic_equalizer`) |
| Tag 36, format 5 | Works (23 of them in `menu_v1`). Some trials, however, didn't load at all |
| Tag 36, format 3 | `GOTHIC_HOVER_fmt3` didn't load; it is present in the phone's own `fw_swf_0` |
| JPEG (tag 21/35) | In our trials navigation worked but images weren't drawn. Used in other people's working themes |

### Tag 36 correction

The first conclusion was "tag 36 doesn't load in this slot". That generalization is wrong: the working `menu_v1` contains 23 tag 36 format 5 bitmaps, and the phone's own `equalizer` contains 1. Why `GOTHIC_HOVER_lossless2` and similar files didn't load is **unknown**; the cause may be something other than the bitmap type.

There is a similar uncertainty about JPEG. Removing the JFIF header (starting with `FFD8 FFDB`) didn't solve the problem.

## Tag 20, format 3

- Palette: 3 bytes of RGB per color, 256 colors at most, no alpha
- Rows are aligned to 4 bytes: `((width + 3) // 4) * 4`
- Since there is no alpha, icons must be composited onto a dark background beforehand

## Tag 36, format 5

- 4 bytes per pixel: A, R, G, B
- RGB values are premultiplied by alpha

## Opcodes

Use the Flash 4 opcodes instead of their Flash 5 counterparts:

| Don't use | Use instead |
|---|---|
| `Add2` (0x47) | `Add` (0x0a), or `StringAdd` (0x21) for text |
| `Modulo` (0x3f) | `x - int(x/N)*N` |
| `Equals2` (0x49) | `Equals` (0x0e) |
| Push type 7 (integer) | Push type 1 (float) |

Once `00_original` was converted this way, navigation and titles started working (`00f4_original_flash4.swf`).

`FSCommand2` (0x2d) is specific to Flash Lite; it appears in `fw_swf_1`, `fw_swf_3` and all of the themes examined.

## SWFs inside the firmware

Already extracted from the FS dump, in `firmware/extracted/swf/`.

| File | Offset | Size | Frames | Bitmaps |
|---|---|---|---|---|
| `fw_swf_0` | `0x577800` | 42232 | 1 | 4 tag 36/f3, 2 JPEG |
| `fw_swf_1` | `0x88f800` | 166825 | 121 | 18 tag 36/f5, 36 tag 20/f3 |
| `fw_swf_2` (`equalizer`) | `0x8b8800` | 78918 | 15 | 24 tag 20/f3, 1 tag 36/f5 |
| `fw_swf_3` | `0x8cc000` | 67962 | 73 | 25 tag 36/f5 |

### `equalizer` icons

24 bitmaps of 46x40. Each application has a normal and a focused state:

| Normal / focused | Application | Normal / focused | Application |
|---|---|---|---|
| 1 / 26 | MediaPlayer | 13 / 38 | File manager |
| 3 / 28 | Internet | 15 / 40 | Phonebook |
| 5 / 30 | Games | 17 / 42 | Radio |
| 7 / 32 | Camera | 19 / 44 | Calls |
| 9 / 34 | Messages | 21 / 46 | Organizer |
| 11 / 36 | Walkman | 23 / 48 | Settings |

![Original icons](img/equalizer_original_icons.png)

## Third-party themes examined

Files known to work on the phone; they are in `theme/third-party/swf/`. Some of them may have worked in a different slot.

| File | Frames | Bitmaps |
|---|---|---|
| `Aperture.swf` | 2 | 14 tag 36/f5, 1 tag 36/f3, 2 JPEG |
| `HIM.swf` | 15 | 74 tag 36/f5, 1 JPEG |
| `Passion_desktop.swf` | 91 | 2 tag 36/f5, 1 JPEG |
| `Simplee_176x220.swf` | 15 | 13 tag 36/f5, 24 JPEG |
| `Thekingoffighters.swf` | 15 | 74 tag 36/f5, 2 JPEG |
| `crayon_176x220.swf` | 10 | 12 JPEG |
| `deathnote 176x220.swf` | 15 | 3 tag 36/f5, 12 JPEG |
