# Walkman player: reverse engineering

The goal was to turn the orange of the "Now Playing" screen dark red. **It failed.** This document collects the results so the same paths don't get tried again.

## Structure

The player is a "page" application inside MAIN; there is no interface file that can be swapped from outside. The page table is at `0x4525750c`:

| Address | Value | Meaning |
|---|---|---|
| `0x4525750c` | `0x4493daaa` | `"MediaPlayer_NowPlaying"` |
| `0x45257510` | `0x45256da1` | Init |
| `0x45257514` | `0x45256e91` | Cleanup |
| `0x45257518` | `0x45256ec5` | Draw |
| `0x4525751c` | `0x45257281` | Close |

Addresses ending in an odd number indicate Thumb code.

## Tried on the phone

| Trial | Result |
|---|---|
| Replacing the five `bl 0x4530803c` calls with a fixed color | No visible change |
| Writing raw colors into palette entries | The phone crashed and rebooted |
| Pointing the draw pointer at an empty function (`mp_skipdraw`) | Screen went black, sound kept playing: the pointer is right |
| Drawing a rectangle after the original draw (`mp_repaint_test`) | Not visible |
| Drawing only a full-screen red (`mp_isolation`) | Red for about 1 second, then covered by content |
| Drawing a rectangle before the original draw (`mp_gothic_pre`) | Stayed orange |
| Changing the orange and green palette colors of 5 bitmap records | No change, no crash |
| Installing a color theme | The player stayed orange |

## Static analysis

- The init function sets the page's 12 fill colors to `0xffff`. When the draw function sees that value, it skips the fill.
- The active work seen in the page's draw function is text drawing: title, artist, time, counter.
- `0x454397ac` and `0x454396b0` are text formatting functions. The `0xe953` family is therefore most likely text IDs, not images.
- The table at `0x44575cac` contains font names (`D_7R`, `E_14BI`, `E_16BI`, ..., `ICON_16BIT_V2`). It had been mistaken for a color palette. For the same reason, the five values fixed in the first trial were most likely font handles, not colors.
- The code that reads the `/tpa/system/icons` path deals with WSP/HTTP header fields; it has nothing to do with the player.

## Most likely explanation

The orange frame belongs to the window around the page, not to the page itself, and is regularly redrawn by other code. That would explain why added drawings disappear and why no orange can be found in the page. Since the code that draws it was not found, this is **not verified**.

## If anyone continues

1. Find the window manager code that refreshes the screen about once a second
2. Trace where the frame color comes from
3. Verify both points statically before trying a new patch

Searching blindly for orange doesn't work: `0xfc00` occurs 20746 times in MAIN.
