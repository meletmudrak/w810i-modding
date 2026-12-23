# Firmware dosyaları

Dökümler telif nedeniyle repoda yok. Kendi dosyalarınızı bu klasöre koyun; `.gitignore` bunları dışarıda bırakır.

| Dosya | Boyut | SHA-256 |
|---|---|---|
| `W810_R4EA031_MAIN_GENERIC_HN_RED49.raw` | 22497668 | `c15fc139267fc4efcd402facd37c2bdcfe1b20f1768df5bf61703cf367dbde42` |
| `W810_R4EA031_MAIN_GENERIC_HN_RED49.mbn` | 22507488 | `2daf54865193a07033a2db2c896d76a5a2b1df78939c0dbc95592ff37611003a` |
| `W810_R4EA031_FS_EUROPE_2_RED49.raw` | 10486272 | `d079d75dd611fdc621cb33a8b299da9efa5ef82d511caf7642d469dc0f86cc17` |
| `W810_R4EA031_FS_EUROPE_2_RED49.fbn` | 10488617 | `52c1d121f2e112116afec1c8c393995cc546e99093283fc536e3951b917eeb88` |

`.mbn` ve `.fbn` flash paketleridir, `.raw` bunların doğrudan okunabilen hâlidir. Araçlar `.raw` ister. MAIN başka yerdeyse:

```powershell
$env:W810_MAIN_RAW = 'D:\firmware\W810_R4EA031_MAIN_GENERIC_HN_RED49.raw'
```

`.mbn` ile `.raw` arasındaki offset farkı sabit değildir (ölçülen iki nokta: `0x8d8` ve `0xd68`). `.raw` için bulunan offset `.mbn` üzerinde kullanılamaz.
