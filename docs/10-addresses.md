# Address table

R4EA031 MAIN, base `0x44140000`. File offset = address − base.

## Functions

| Address | Function | Source |
|---|---|---|
| `0x45256da0` | NowPlaying init | Analysis |
| `0x45256e90` | NowPlaying cleanup | Analysis |
| `0x45256ec4` | NowPlaying draw | Verified on the phone |
| `0x45257280` | NowPlaying close | Analysis |
| `0x45306940` | `DrawRect(x1, y1, x2, y2, pen, brush)` | ElfPack library, analysis |
| `0x45306d48` | `DrawString` | ElfPack library |
| `0x45532a30` | `GetThemeColor` | ElfPack library |
| `0x45191a98` | Gets the current drawing context | ElfPack library, analysis |
| `0x45306b64` | Rectangle fill; skipped if `0xffff` | Analysis |
| `0x454396b0` | Converts a duration to text | Analysis |
| `0x45193674` | `/tpa/system/icons` loader, WSP headers | Analysis |

`DrawRect` takes its first four values in `r0`–`r3`, the pen at `[sp]` and the brush at `[sp+4]`. Colors are RGB565.

## Data

| Address | Contents |
|---|---|
| `0x4454e080` | 1394 bytes of free `FF` space |
| `0x4525750c` | NowPlaying page table |
| `0x44309490` | ID/attribute table |
| `0x44575cac` | Font names (UTF-16LE) |
| `0x44672312` | `"/tpa/system/icons"` (UTF-16LE) |
| `0x4493da9b` | `MediaPlayer_*` page names |
| `0x4490b050` | Example bitmap record |

## RAM

| Address | Contents |
|---|---|
| `0x4c2df7b8` | Table with 67 entries, filled at run time. **Writing raw colors here crashes the phone** |
| `0x4c0492c4` | Current index |
| `0x4c2dfba0` | Pointer to the current drawing context |

ElfPack function names are taken from the W810 R4EA031 library patch by Hussein and IronMaster.
