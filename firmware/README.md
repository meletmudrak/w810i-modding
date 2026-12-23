# Firmware files

The complete W810i R4EA031 firmware, CID49 RED, region EUROPE_2. Generic files, not a backup of a particular phone.

| File | Size (bytes) | SHA-256 |
|---|---|---|
| `W810_R4EA031_MAIN_GENERIC_HN_RED49.raw` | 22497668 | `c15fc139267fc4efcd402facd37c2bdcfe1b20f1768df5bf61703cf367dbde42` |
| `W810_R4EA031_MAIN_GENERIC_HN_RED49.mbn` | 22507488 | `2daf54865193a07033a2db2c896d76a5a2b1df78939c0dbc95592ff37611003a` |
| `W810_R4EA031_FS_EUROPE_2_RED49.raw` | 10486272 | `d079d75dd611fdc621cb33a8b299da9efa5ef82d511caf7642d469dc0f86cc17` |
| `W810_R4EA031_FS_EUROPE_2_RED49.fbn` | 10488617 | `52c1d121f2e112116afec1c8c393995cc546e99093283fc536e3951b917eeb88` |

`.mbn` and `.fbn` are the original flash packages; `.raw` is their directly readable form. For the phone, use the `.mbn` / `.fbn`. For looking inside, use the `.raw`.

`extracted/` holds the SWFs and theme files taken out of the FS; see [FS dump](../docs/06-fs-dump.md).

The offset difference between `.mbn` and `.raw` is not constant (two points measured: `0x8d8` and `0xd68`). An offset found in the `.raw` can't be used on the `.mbn`.
