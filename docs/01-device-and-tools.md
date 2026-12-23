# Device, tools and uploading

| | |
|---|---|
| Model | Sony Ericsson W810i |
| Platform | DB2010 (Baseband ID 8040, protocol 3.1) |
| Firmware | R4EA031, region EUROPE_2 |
| Security | CID49, certificate color RED |
| Screen | 176x220, RGB565 |
| CPU code | ARM / Thumb |

## Paths on the phone

| Path | Contents |
|---|---|
| `/tpa/preset/system/desktop/flash/` | Desktop menu SWFs |
| `/tpa/user/theme/` | User themes (`.thm`) |
| `/tpa/preset/system/wap/opmenu` | WAP menu images |

## Tools

| Tool | Use |
|---|---|
| XS++ 3.1 | Browsing the FS, adding and deleting files, flashing MAIN. The version used could not download individual files from the FS |
| SETool2 | Flashing, applying VKPs, GDFS backup |
| Ghidra | Studying MAIN. The dump has no symbols; decompiler output for Thumb code should be checked with capstone |
| Far Manager + jdflasher, SEFP 2 | Reaching the phone and its file system from Far |

XS++, Far Manager and the USB driver are in [programs](../programs/README.md).

## Uploading a file with XS++

1. Turn the phone off.
2. Start the connection in XS++, then plug in the cable while holding `C`. You have 30 seconds.
3. The tool loads the CS-loader and lists the FS directory. This takes about a minute.
4. Delete the old file and upload the new one under the same name.
5. Exit with `Shutdown`, unplug the cable and turn the phone on.

The error `Cannot open phone communication port` appeared when the phone was not connected in time; trying again was enough.

## Broken menu file

An incompatible SWF gives a solid red screen. In one attempt the phone got stuck at the PIN screen and was recovered later. The fix is to upload a working SWF back to the same path.
