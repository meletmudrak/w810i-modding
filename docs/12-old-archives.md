# What came out of the old archives

Most of what was written about the W810i stayed on forums between 2006 and 2010. Some of those forums have closed, and most of the links are dead. This page describes what the things I still have from the digging are good for. The files are in this repo as they were. They are other people's work, so I list their authors.

## How I searched

- Tracking down deleted archives
- Opening dead links in the Wayback Machine
- Editing URLs by hand to try for lost pages

## The SE-NSE collection

The DB2010 parts are in [drivers](../drivers/README.md), [tutorials](../tutorials/README.md) and [programs](../programs/README.md).

A package left over from the se-nse.net forum. The documents inside are dated February 2014; the original posts are older.

| | |
|---|---|
| Name | `SE-NSE.rar` |
| Size | 133,654,951 bytes |
| SHA-256 | `945c21c28d2dbf0697c97cf9d4f06842af2e9041e248fc3ddff82c2a266aefb1` |

Most of it is for newer phones. The parts relevant to DB2010, the W810i's platform:

| File | Author | What it is for |
|---|---|---|
| `Tutorial How To Extract Your Phones Filesystem` | Willyy1991 | Unpacking an FS dump into a folder; its example is the W810 itself |
| `Introduction To Camdriver Modding` | Raiderski, based on SPU's document | The camera driver language |
| `Tutorial Elfpack installation` | ElfPack: Rst7, BoBa, Kren | Running `.elf` files on the phone |
| `[Tut] Changing Camera Led's Colour! (W810i)` | Marco (Globox360) | Changing the color of the camera light |
| `SUPER FUNCTION v6.2 FINAL` | strong | Camera driver for the W810 |
| `Ultra Acoustics for W810 W810i` | SmellULater | Sound profile for the W810 |
| `-=uLtRa BaSs V3.0=-` | SANAL47 | Sound profile for phones that use `.apf` |

What follows is what the documents say. The packages have not been tested one by one.

### Unpacking the FS dump

1. Drop the FS `.fbn` file onto `main2raw.exe`; it produces a `.raw`.
2. Run `sefstool4.exe <file>.raw` from the command line. Drag and drop may give you only an `.FS` file instead of a folder.

Both programs are in [programs](../programs/README.md). The SWFs and theme images are already extracted in `firmware/extracted/`; see [FS dump](06-fs-dump.md).

### Where the camera and sound files are

| Path | Contents |
|---|---|
| `/ifs/settings/camera/camdriver0.dat` | Camera driver. Plain text, opens in Notepad |
| `/ifs/settings/acoustic/*.apf` | Sound profiles. The file name gives the output and the situation: `PHF_play`, `farfield_ring`, `handset_0_call` |

The camera driver is a small interpreted language: sixteen 32-bit registers (`r0`–`rF`), comments with `//`, blocks in the form `NAME = ...;`, and macros that are called with `#NAME(...)` and read their parameters as `!0`, `!1`. A macro must be defined before it is used. The code isn't checked in advance; an error shows up only when the interpreter reaches that line. The document says never to touch the camera power on/off block.

### Color of the camera light

This is a hardware job, not software: remove the two screws under the battery cover and the second cover, then place one or two layers of colored transparent material over the LEDs.

### Dead end: SE Image Tool

Its document lists DB2020, DB3150, DB3210 and DB3350, but **not DB2010**. Replacing graphics is drag and drop on newer models, but this tool doesn't appear to offer that ready-made route for the W810i. That is why I tried to work out the bitmap archive by hand; see [Bitmap archive](09-bitmap-archive.md).
