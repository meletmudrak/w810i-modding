# SWF deneme günlüğü

Dosyalar `menu/denemeler/` altındadır. "Kayıt yok", dosyanın durduğu ama telefon sonucunun not edilmediği anlamına gelir. Birebir aynı olan kopyalar elendi.

| Aşama | Dosya | Değişen | Sonuç |
|---|---|---|---|
| 1 | `00_orijinal_dokunulmamis` | Kaynağı belirsiz v6 menü, JPEG, Flash 5 kodu | Kırmızı ekran |
| 1 | `00v4_orijinal_v4`, `00b_tek_ikon`, `00bv4_tek_ikon_v4` | Yalnızca sürüm baytı ya da tek ikon | Kayıt yok |
| 1 | `01`–`04`, `menu_TEST*`, `wallpaper_menu_*` | v6 üzerinde ikon, boyut ve odak denemeleri | Bu taban üzerindeki denemeler kırmızı ekran verdi |
| 2 | `00f4_orijinal_flash4` | Kod Flash 4'e çevrildi | Gezinme ve başlık çalıştı, bitmap yok |
| 3 | `GOTIK_HOVER_flash4` | Gotik ikonlar, JPEG | Gezinme çalıştı, bitmap yok |
| 3 | `GOTIK_HOVER_nojfif`, `GOTIK_HOVER_flashjpeg` | JFIF başlığı kaldırıldı / JPEG kodlaması değişti | JFIF'siz deneme aynı sonucu verdi; diğeri için kayıt yok |
| 4 | `GOTIK_HOVER_lossless2`, `GOTIK_SILVER_lossless2` | Tag 36, format 5 | `HOVER` yüklenmedi; `SILVER` için kayıt yok |
| 4 | `GOTIK_HOVER_fmt3` | Tag 36, format 3 | Yüklenmedi |
| 4 | `TEST_silver_p_nowall` | 24 KB'lik küçük sürüm | Yüklenmedi; neden dosya boyutu değil |
| 5 | `GOTIK_HOVER_tag20`, `TEST_silver_tag20` | Tag 20, format 3 | Kayıt yok |
| 6 | `../surumler/gotik_equalizer` | Telefonun `equalizer` dosyasında 24 ikon | **Çalıştı** |
| 7 | `../surumler/menu_v1` | 3x4 düzen, tek kare, tag 36/f5 | **Çalıştı** |

## Çıkarımlar

- İki sorun üst üste binmişti: Flash 5 kodu gezinmeyi, bitmap yolu görüntüyü bozuyordu. Kod düzeltilince belirtiler ayrıldı.
- Dönüm noktası, bilinmeyen bir tabanı onarmayı bırakıp telefonun kendi dosyasından başlamak oldu.
- 4. aşamadaki yüklenmeme sorununun nedeni hâlâ açık; bkz. [tag 36 düzeltmesi](02-swf-bicimi.md#tag-36-düzeltmesi).
- Her denemede tek şey değiştirilmeli. Aksi hâlde sonucun nedeni ayırt edilemiyor.
