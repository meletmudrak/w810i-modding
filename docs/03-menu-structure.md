# Inside the 3x4 menu

Applies to `menu/releases/menu_v*.swf`.

## Layout

`i` is the focus index, 0–11.

- `x = (i mod 3) * 43 + 46` → 46, 89, 132
- `y = int(i / 3) * 37 + 88` → 88, 125, 162, 199
- `i = 1` is deliberately empty

| i | Application | `app` value | Title ID | Bitmap (normal / focused) |
|---|---|---|---|---|
| 0 | Music | `MediaPlayer` | `MENU_WALKMAN_MEDIAPLAYER_TXT` | 100 / 101 |
| 1 | empty | | | |
| 2 | Messages | `Messaging` | `MENU_MESSAGES_TXT` | 102 / 103 |
| 3 | FM radio | `FMRadio` | `MENU_FM_RADIO_TXT` | 104 / 105 |
| 4 | Phonebook | `Phonebook` | `MENU_PHONEBOOK_TXT` | 106 / 107 |
| 5 | Internet | `InternetServices` | `OLP_TITLE_TXT` | 108 / 109 |
| 6 | Camera | `Camera` | `MENU_CAMI_TXT` | 110 / 111 |
| 7 | Calls | `Calls` | `MENU_CALLS_TXT` | 112 / 113 |
| 8 | Organizer | `Organizer` | `MENU_ORGANIZER_TXT` | 114 / 115 |
| 9 | Files | `FileManager` | `DB_DATABROWSER_TXT` | 116 / 117 |
| 10 | Entertainment | `Entertainment` | `MENU_ENTERTAINMENT_TXT` | 118 / 119 |
| 11 | Settings | `Settings` | `MENU_SETTINGS_TXT` | 120 / 121 |

Applications are opened through `application://<app>`.

## Titles

There are 12 clips named `title0`–`title11`. The focused one is moved to `_y = 32` and the others off screen (`_y = 300`). The text ID appears both in the `EditText` and in the `lbl{i}` variable; **both** must be updated when changing it.

The following IDs never occur in the R4EA031 FS dump and give a blank title (`menu_v1`–`menu_v3` contain them):

| Missing | Use instead |
|---|---|
| `MENU_INTERNET_TXT` | `OLP_TITLE_TXT` |
| `MENU_CAMERA_TXT` | `MENU_CAMI_TXT` |
| `MENU_FILEMANAGER_TXT` | `DB_DATABROWSER_TXT` |

## Icons

- Sprites 500–510 hold the icons, bitmap 90 (58x52) the focus glow.
- Icons are 32x30 pixels; from `menu_v4` on they are scaled 1.2x on the stage. Because of the grid spacing, anything larger makes the icons overlap.
- To enlarge them, change the scale in the stage-level `PlaceObject2`, not the shape records.

## Icons that shrink after losing focus

In `menu_v4` the scale went back to 100 instead of 120 when focus was lost, so every visited icon stayed small. `rebuild_swf.py` changes the eight `100.0` values in `DefineButton2` to `120.0`. The length doesn't change, so no other tag shifts. `menu_v5` includes this fix.

## Versions

| Version | Difference |
|---|---|
| `menu_v1` | First 3x4 layout; worked on the phone |
| `menu_v2` | Icon pixels replaced |
| `menu_v3` | Icon pixels reprocessed |
| `menu_v4` | Icons scaled 1.2x, title IDs fixed, new icon set |
| `menu_v5` | Color icons, scale fix, exclamation icon while "Messages" is focused |

The menu icons in the [video](video/w810i_modded.mp4) shot on the phone match `menu_v5`. The `menu_v5.swf` in this repo was regenerated later; it has not been verified to be byte-for-byte the same as the file on the phone.

Two flaws are visible in the video: the long title is cut off ("File manag"), and the "Select" label at the bottom left overlaps the first icon of the last row.

`gothic_equalizer.swf` is a separate branch: only the 24 icons in the phone's `equalizer` file were replaced.
