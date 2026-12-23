# VKP patches

VKP is a text format for changing bytes in the firmware:

```
; comment
+44140000
01117518: C56E2545 81E05444
```

- Line: `ADDRESS: OLD NEW`
- With `+44140000`, addresses are MAIN file offsets; without it, they are memory addresses
- Memory address = file offset + `0x44140000`
- Don't use a `0x` prefix on addresses or spaces between bytes; that form gave an error in the flashing tool
- Multi-byte values are little-endian

The tool rejected addresses outside `0x44000000–0x46000000` with `PATCH ADDRESS MISMATCH`.

## Checking and reverting

- Before applying a patch, compare its old bytes with your own MAIN; if they differ, don't apply it. Matching old bytes don't show that a patch is safe.
- To make a revert patch, swap the old and new values on every line. The patches in this repo already come with their `REVERT` files.

## Adding code

There are 1394 bytes of free `FF` space at file offset `0x40e080` (`0x4454e080`). Code was run by pointing the player's draw pointer there.

Note: other patches may use this space too. Check before stacking patches.
