# FS dump

`W810_R4EA031_FS_EUROPE_2_RED49.raw`, 10486272 bytes.

The full dump is in `firmware/`.

## Files already extracted

| Folder | Contents |
|---|---|
| `firmware/extracted/swf/` | The phone's own 4 SWFs |
| `firmware/extracted/theme-files/` | 88 images and XML/KCF files from the built-in themes and applications |

The number at the start of each name in `theme-files` is its offset in the dump. Three images (`standby_image.gif`, `standby_orange.gif`, `Desktop.png`) came out broken, probably because they are fragmented, and were left out. To get the complete file tree, use [SEFStool](../programs/SEFStool) on the `.raw`.

The files were found like this, without following the FAT chain:

- SWF: the `FWS` signature and the length field in the header
- Tar entries: a 512-byte header starting 257 bytes before the `ustar` signature; name at `+0`, octal size at `+124`, data at `+512`

The dump contains 4 SWFs and 91 `ustar` headers. 100 GIF and 226 PNG signatures were also counted.

## FAT structure

Six boot sectors were found: `0x1e00`, `0x12600`, `0xc4600`, `0xd5e00`, `0x9dee00`, `0x9eae00`.

The root directory of the first partition (`PHONE`) is readable: `SYSTEM`, `USER`, `SYNCMLDS`, `PRESET`, `MESSAGES`, `DRM`.

The calculated start of data, `0xd800`, doesn't fit. Working backwards from the `.` and `..` entries gave `0xc8000` for most of the partition; 48 directory headers agreed with that value. Low-numbered clusters such as `SYSTEM` and `USER` still give meaningless data with it. A possible cause is NAND block remapping, which has not been verified.

## Images found

| File | Note |
|---|---|
| `standby_image.gif` | Orange standby screen, 176x220 |
| `orbit_45.gif` | Black and red wallpaper, 176x220 |
| `MediaPlayer.png` | Picture of a phone; not the player interface |

No image file belonging to the player's bar or buttons was found.
