# What I dug up from old archives while modding the W810i

I tried to mod a 2006 Sony Ericsson W810i from top to bottom. It took six months. The hard part wasn't the code, it was finding the information: forums had shut down, links were dead, files had been deleted. I dug through deleted archives, went through the Wayback Machine page by page, and edited URLs by hand looking for lost pages. What I couldn't find, I worked out myself by taking the firmware apart.

However much I searched, I couldn't find most of this in any ready-made form. I'm putting it all here, in order, so it doesn't get lost again. What didn't work is written down as well as what did.

| Startup | Menu | Camera light |
|---|---|---|
| <img src="docs/img/phone_startup.jpg" width="230"> | <img src="docs/img/phone_menu.jpg" width="230"> | <img src="docs/img/phone_red_light.jpg" width="230"> |

All three are from the real phone. **[Watch the video](docs/video/w810i_modded.mp4)** (1 min 54 s, no sound)

## Highlights

- **A menu SWF structure that works on the phone.** An incompatible file gives no error, just a solid red screen. What passes and what doesn't was tested case by case. → [SWF format](docs/02-swf-format.md), [trial log](docs/04-swf-trials.md)
- **Why menu titles come up blank.** Obvious IDs such as `MENU_CAMERA_TXT` don't exist in this firmware; the right one is `MENU_CAMI_TXT`. → [Menu structure](docs/03-menu-structure.md)
- **Carving files out of the FS dump.** Files can be pulled out one by one using the tar headers inside the raw dump. → [FS dump](docs/06-fs-dump.md)
- **Inside the Walkman player.** The orange screen comes from the firmware, not from a theme file. Addresses and failed attempts are written down. → [Player](docs/08-mediaplayer.md)
- **A package left over from a forum.** The camera driver language, sound profiles, how to unpack the FS. → [Old archives](docs/12-old-archives.md)

## Status

| Topic | Status |
|---|---|
| 3x4 gothic menu | Works on the phone. The icons in the video match `menu_v5` |
| `equalizer` menu with gothic icons | Worked on the phone |
| Red camera light | Works on the phone |
| Long menu titles | Cut off: "File manag" instead of "File manager" |
| Changing the Walkman player's orange | **Failed.** Still orange in the video |
| Bitmap archive inside MAIN | Partly understood, no reliable decoder |

## Documentation

1. [Device, tools and uploading](docs/01-device-and-tools.md)
2. [Desktop SWF format](docs/02-swf-format.md)
3. [Inside the 3x4 menu](docs/03-menu-structure.md)
4. [SWF trial log](docs/04-swf-trials.md)
5. [Themes (.thm)](docs/05-themes.md)
6. [FS dump](docs/06-fs-dump.md)
7. [VKP patches](docs/07-vkp-patches.md)
8. [Walkman player: reverse engineering](docs/08-mediaplayer.md)
9. [Bitmap archive](docs/09-bitmap-archive.md)
10. [Address table](docs/10-addresses.md)
11. [MP3 compatibility](docs/11-mp3-compatibility.md)
12. [What came out of the old archives](docs/12-old-archives.md)

## Folders

Everything is a plain file. Click it and download it; there is nothing to build or extract.

| Folder | Contents |
|---|---|
| `menu/releases` | Finished menu SWFs |
| `menu/trials` | Attempts made while working out the format |
| `icons` | Icon sources |
| `theme` | My color theme, theme images and wallpapers; [themes made by others](theme/third-party/README.md) |
| `patches` | Experimental MediaPlayer patches, their revert files, ElfPack revert files |
| `firmware` | Full R4EA031 MAIN and FS, plus SWFs and images already extracted from the FS |
| `programs` | [XS++, Far Manager with the phone plugins, USB driver and others](programs/README.md) |
| `drivers` | [Camera, display and sound drivers](drivers/README.md) |
| `tutorials` | Original forum tutorials |

## Quick start

To put the menu on the phone:

1. Download [menu_v5.swf](menu/releases/menu_v5.swf).
2. Upload it to `/tpa/preset/system/desktop/flash/` with [XS++](programs/XS++/XS++.exe); the steps are in [Device, tools and uploading](docs/01-device-and-tools.md).
3. Give it the same name as the menu file it replaces, and keep a copy of the old one.

## Warnings

- Everything under `patches/` is experimental, and none of it turned the player the color I wanted. Some of it crashes the phone. Read [patches/README.md](patches/README.md) first.
- Everything here is for R4EA031 only. The addresses won't match on other versions.
- Flashing can cause data loss. Make a GDFS backup and don't share it; it contains your IMEI.

## Copyright

Only the menus, the gothic theme, the notes and the experimental patches come from this project. The firmware, programs, drivers, tutorials and the themes in `theme/third-party` were made by others and are kept here so they don't disappear; the rights belong to their owners. Some of the icons are derived from Steam emoticons, and the skeleton of the menu SWFs comes from the phone's own files. If something here is yours and you want it removed, open an issue. Sony Ericsson and Walkman are trademarks of their respective owners.
