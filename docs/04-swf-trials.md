# SWF trial log

The files are under `menu/trials/`. "No record" means the file survives but its result on the phone was not noted. Exact duplicates were removed.

| Stage | File | What changed | Result |
|---|---|---|---|
| 1 | `00_original_untouched` | v6 menu of unknown origin, JPEG, Flash 5 code | Red screen |
| 1 | `00v4_original_v4`, `00b_single_icon`, `00bv4_single_icon_v4` | Only the version byte or a single icon | No record |
| 1 | `01`–`04`, `menu_TEST*`, `wallpaper_menu_*` | Icon, size and focus trials on top of v6 | Trials on this base gave a red screen |
| 2 | `00f4_original_flash4` | Code converted to Flash 4 | Navigation and titles worked, no bitmaps |
| 3 | `GOTHIC_HOVER_flash4` | Gothic icons, JPEG | Navigation worked, no bitmaps |
| 3 | `GOTHIC_HOVER_nojfif`, `GOTHIC_HOVER_flashjpeg` | JFIF header removed / JPEG encoding changed | The one without JFIF gave the same result; no record for the other |
| 4 | `GOTHIC_HOVER_lossless2`, `GOTHIC_SILVER_lossless2` | Tag 36, format 5 | `HOVER` didn't load; no record for `SILVER` |
| 4 | `GOTHIC_HOVER_fmt3` | Tag 36, format 3 | Didn't load |
| 4 | `TEST_silver_p_nowall` | Small 24 KB version | Didn't load; file size is not the cause |
| 5 | `GOTHIC_HOVER_tag20`, `TEST_silver_tag20` | Tag 20, format 3 | No record |
| 6 | `../releases/gothic_equalizer` | 24 icons in the phone's `equalizer` file | **Worked** |
| 7 | `../releases/menu_v1` | 3x4 layout, single frame, tag 36/f5 | **Worked** |

## Takeaways

- Two problems were stacked on top of each other: Flash 5 code broke navigation, and the bitmap path broke the images. Fixing the code separated the symptoms.
- The turning point was to stop repairing an unknown base and start from the phone's own file.
- Why the stage 4 files didn't load is still open; see [tag 36 correction](02-swf-format.md#tag-36-correction).
- Change only one thing per trial. Otherwise you can't tell what caused the result.
