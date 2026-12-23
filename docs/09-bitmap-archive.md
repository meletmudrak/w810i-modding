# Bitmap archive

MAIN contains compressed, paletted interface images. The format is **not fully solved**.

## Record header

Example: `0x4490b050` (24x20)

```
20 fd 00 4e | 18 00 14 00 00 00 18 00 14 00 | 14 0b 0a | ff ff ff 00 00 00 00 40 41 ...
             width, height, 0, repeated       3 bytes    RGB palette
```

- Width and height are written twice as u16. This pattern can be used as a search handle.
- The palette is made of 3-byte RGB entries and usually starts with white and black.
- 1498 candidate headers were found in the range 4–240 x 4–320. Some of them are coincidental matches.

## Compression

A PackBits-like scheme is possible:

- `op >= 0x80`: repeat the next byte `0x101 - op` times
- `op < 0x80`: copy the following `op + 1` bytes

Under this assumption some records gave recognizable icons, but the rule couldn't be generalized. In a trial over the 1498 candidates that took the palette count from byte `+11` (8 and 4-bit pixels), only 1 record matched on size, palette limit and end of record together. The length didn't fit exactly in the example record either.

**So don't patch pixel data in this archive.**

## Open questions

- The meaning of bytes `+10`, `+11` and `+12`
- The effect of the type byte before the record (`0x1e`, `0x4e`, `0x8e`...)
- The table that maps IDs to records

At `0x44309490` there are 7943 `{id: u16, attribute: u16}` entries in ascending order (`0x0005`–`0xfff5`). The attribute is not an offset; no link to the records could be established.
