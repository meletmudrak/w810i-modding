# FS dökümü

`W810_R4EA031_FS_EUROPE_2_RED49.raw`, 10486272 bayt.

## Dosya çıkarma

```
python tools/firmware/carve_fs.py firmware/W810_R4EA031_FS_EUROPE_2_RED49.raw build/fs
```

Yöntem FAT zincirini izlemez:

- SWF: `FWS` imzası ve başlıktaki uzunluk alanı
- Tar girdileri: `ustar` imzasından 257 bayt geride 512 baytlık başlık; ad `+0`, sekizli boyut `+124`, veri `+512`

Dökümde 4 SWF ve 91 `ustar` başlığı var. Ayrıca 100 GIF ve 226 PNG imzası sayıldı.

## FAT yapısı

Altı önyükleme sektörü bulundu: `0x1e00`, `0x12600`, `0xc4600`, `0xd5e00`, `0x9dee00`, `0x9eae00`.

Birinci bölümün (`PHONE`) kök dizini okunuyor: `SYSTEM`, `USER`, `SYNCMLDS`, `PRESET`, `MESSAGES`, `DRM`.

Hesaplanan veri başlangıcı `0xd800` tutmuyor. `.` ve `..` kayıtlarından geriye hesaplanınca bölümün büyük kısmı için `0xc8000` çıktı; 48 dizin başlığı bu değerde uyuştu. `SYSTEM` ve `USER` gibi düşük numaralı kümeler bu değerle de anlamsız veri veriyor. Olası neden NAND blok yeniden eşlemesidir, doğrulanmadı.

## Bulunan görseller

| Dosya | Not |
|---|---|
| `standby_image.gif` | Turuncu bekleme ekranı, 176x220 |
| `orbit_45.gif` | Siyah-kırmızı duvar kâğıdı, 176x220 |
| `MediaPlayer.png` | Telefon görseli; oynatıcı arayüzü değil |

Oynatıcı çubuğuna ya da düğmelerine ait bir görsel dosyası bulunamadı.
