# 3x4 menünün iç yapısı

`menu/surumler/menu_v*.swf` için geçerlidir.

## Yerleşim

`i` 0–11 arası odak indeksidir.

- `x = (i mod 3) * 43 + 46` → 46, 89, 132
- `y = int(i / 3) * 37 + 88` → 88, 125, 162, 199
- `i = 1` bilerek boştur

| i | Uygulama | `app` değeri | Başlık kimliği | Bitmap (normal / odaklı) |
|---|---|---|---|---|
| 0 | Müzik | `MediaPlayer` | `MENU_WALKMAN_MEDIAPLAYER_TXT` | 100 / 101 |
| 1 | boş | | | |
| 2 | Mesajlar | `Messaging` | `MENU_MESSAGES_TXT` | 102 / 103 |
| 3 | FM radyo | `FMRadio` | `MENU_FM_RADIO_TXT` | 104 / 105 |
| 4 | Rehber | `Phonebook` | `MENU_PHONEBOOK_TXT` | 106 / 107 |
| 5 | İnternet | `InternetServices` | `OLP_TITLE_TXT` | 108 / 109 |
| 6 | Kamera | `Camera` | `MENU_CAMI_TXT` | 110 / 111 |
| 7 | Aramalar | `Calls` | `MENU_CALLS_TXT` | 112 / 113 |
| 8 | Ajanda | `Organizer` | `MENU_ORGANIZER_TXT` | 114 / 115 |
| 9 | Dosyalar | `FileManager` | `DB_DATABROWSER_TXT` | 116 / 117 |
| 10 | Eğlence | `Entertainment` | `MENU_ENTERTAINMENT_TXT` | 118 / 119 |
| 11 | Ayarlar | `Settings` | `MENU_SETTINGS_TXT` | 120 / 121 |

Uygulama `application://<app>` adresiyle açılır.

## Başlıklar

`title0`–`title11` adlı 12 klip vardır. Odaktaki `_y = 32` konumuna, diğerleri ekran dışına (`_y = 300`) taşınır. Metin kimliği hem `EditText` içinde hem `lbl{i}` değişkeninde geçer; değiştirirken **ikisi de** güncellenmelidir.

Şu kimlikler R4EA031 FS dökümünde hiç geçmez ve boş başlık verir (`menu_v1`–`menu_v3` bunları içerir):

| Olmayan | Yerine |
|---|---|
| `MENU_INTERNET_TXT` | `OLP_TITLE_TXT` |
| `MENU_CAMERA_TXT` | `MENU_CAMI_TXT` |
| `MENU_FILEMANAGER_TXT` | `DB_DATABROWSER_TXT` |

## İkonlar

- Sprite 500–510 ikonları, bitmap 90 (58x52) odak parlamasını taşır.
- İkonlar 32x30 pikseldir; `menu_v4` ve sonrasında sahnede 1,2 kat büyütülür. Izgara aralığı yüzünden daha fazlası ikonları üst üste bindirir.
- Büyütmek için şekil kayıtlarını değil, sahnedeki `PlaceObject2` ölçeğini değiştirin.

## Odaktan çıkınca küçülen ikon

`menu_v4`'te odak kaybolunca ölçek 120 yerine 100'e dönüyor, gezilen ikonlar küçük kalıyordu. `rebuild_swf.py`, `DefineButton2` içindeki sekiz adet `100.0` değerini `120.0` yapar. Uzunluk değişmediği için başka hiçbir etiket kaymaz. `menu_v5` bu düzeltmeyi içerir.

## Sürümler

| Sürüm | Fark |
|---|---|
| `menu_v1` | İlk 3x4 düzen; telefonda çalıştı |
| `menu_v2` | İkon pikselleri yenilendi |
| `menu_v3` | İkon pikselleri yeniden işlendi |
| `menu_v4` | İkonlar 1,2 kat büyütüldü, başlık kimlikleri düzeltildi, ikon seti yenilendi |
| `menu_v5` | Renkli ikonlar, ölçek düzeltmesi, "Mesajlar" odaktayken ünlem ikonu |

Telefonda çekilen [videodaki](video/w810i_modlu.mp4) menünün ikonları `menu_v5` ile aynıdır. Repodaki `menu_v5.swf` sonradan yeniden üretildi; telefondaki dosyanın bayt bayt aynısı olduğu doğrulanmadı.

Videoda görülen iki kusur: uzun başlık kırpılıyor ("File manag") ve sol alttaki "Select" yazısı son satırın ilk ikonunun üstüne biniyor.

`gotik_equalizer.swf` ayrı bir koldur: telefonun `equalizer` dosyasında yalnızca 24 ikon değiştirilmiştir.
