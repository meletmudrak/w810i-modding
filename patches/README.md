# Experimental MediaPlayer patches

**None of them turned the player the color I wanted.** They are kept as examples of the method and as a record. For R4EA031 MAIN only. The `REVERT` file undoes a patch.

| Folder | What it does | On the phone |
|---|---|---|
| `1-fixed-color` | Replaces five calls with a fixed value | No effect |
| `2-diagnostics` | `skipdraw`: skips drawing; `passthrough`: hands over to the original draw; `initcolor`: changes the default color | `skipdraw` turned the screen black. No record for the others |
| `3-draw-wrapper` | Hooks extra code into drawing | No lasting effect |
| `4-bitmap-palette` | Changes the colors of five bitmap records | No effect, no crash |

## Before using them

- **`mp_playeronly_*` can crash the phone.** It writes raw colors into the palette table; that method rebooted the phone.
- `mp_isolation` and `mp_skipdraw` make the player screen unusable.
- Most of the patches in folders 2 and 3 change the same address (`0x45257518`). Don't apply one without reverting the other.
- The `fileoff` and `memaddr` versions of a patch differ only in address form.
- Old files with a `0x` prefix and spaces between bytes may give an error in the flashing tool.
- The files in `4-bitmap-palette` have no `+44140000` line; their addresses are file offsets. Depending on the tool, you may need to add that line.
- `mp_gothic_pre_0xC800` draws two rectangles; `mp_gothic_pre_0x07E0` draws one larger one.

Files for removing ElfPack are in [elfpack-revert](elfpack-revert/README.md).
