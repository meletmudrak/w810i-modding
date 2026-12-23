# Themes (.thm)

A `.thm` is an uncompressed tar archive with `Theme.xml` and images in its root. Missing images fall back to the firmware defaults; a theme made only of colors is valid.

```xml
<Sony_Ericsson_theme version="4.1">
  <Desktop_style Type="File" Source="menu.swf"/>
  <Background Color="0x000000"/>
</Sony_Ericsson_theme>
```

`Desktop_style` only holds the name of the SWF. The file doesn't go into the archive; it must be on the phone separately, under `/tpa/preset/system/desktop/flash/`.

## Linking a theme to an SWF

1. Open the `.thm` as a tar archive, for example with 7-Zip, and extract it.
2. In `Theme.xml`, put the name of your SWF in the `Source` value of the `Desktop_style` line. If the line is missing, add it right after the `<Sony_Ericsson_theme ...>` tag.
3. Pack the files again as an uncompressed tar, with `Theme.xml` in the root, and give it the `.thm` extension.

`programs/Theme+Flashmenu Connection` contains two ready-made tools for the same job; I haven't tested them.

## Files in this repo

| File | Contents |
|---|---|
| `theme/GOTHIC_player.thm` | Black, silver and red color theme |
| `theme/GOTHIC_player_Theme.xml` | Readable XML of the same theme |
| `theme/gothic_skin/` | Title and highlight images |
| `theme/wallpapers/` | Two 176x220 GIFs |
| `theme/third-party/` | Themes and flash menus made by others |

## Limitation

A theme doesn't change the orange of the Walkman "Now Playing" screen. The player stayed orange even with a theme active whose title images and progress bar colors were already dark red.
