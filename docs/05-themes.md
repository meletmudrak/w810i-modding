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

```
python tools/theme/thm_flash_joiner.py
```

Pick a `.thm` and a `.swf` in the window. The tool changes only the `Desktop_style` line and writes the result to `build/theme/`.

## Files in this repo

| File | Contents |
|---|---|
| `theme/GOTHIC_player.thm` | Black, silver and red color theme |
| `theme/GOTHIC_player_Theme.xml` | Readable XML of the same theme |
| `theme/gothic_skin/` | Title and highlight images |
| `theme/wallpapers/` | Two 176x220 GIFs |

## Limitation

A theme doesn't change the orange of the Walkman "Now Playing" screen. The player stayed orange even with a theme active whose title images and progress bar colors were already dark red.
