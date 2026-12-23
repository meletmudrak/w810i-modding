# Sony Ericsson W810i modlama notları

W810i (DB2010, firmware R4EA031, CID49 RED) için menü SWF'leri, tema dosyaları, VKP yamaları, bunları üreten Python araçları ve tersine mühendislik notları.

*English: notes, tools and patches for modding the Sony Ericsson W810i (firmware R4EA031): Flash Lite desktop menus, themes, and reverse engineering of the Walkman player. Documentation is in Turkish.*

| Menü v4 | Menü v5 | v5, "Mesajlar" odakta |
|---|---|---|
| <img src="docs/img/menu_v4.png" width="176"> | <img src="docs/img/menu_v5.png" width="176"> | <img src="docs/img/menu_v5_odak_mesajlar.png" width="176"> |

Görüntüler bilgisayarda üretilmiş önizlemelerdir, telefon ekranı değildir.

## Durum

| Konu | Durum |
|---|---|
| Gotik ikonlu `equalizer` menüsü | Telefonda çalıştı; düzen ve başlıklar özgün dosyanınki |
| 3x4 gotik menü (`menu_v1`) | Telefonda çalıştı |
| `menu_v2` – `menu_v5` | Yapısal kontrolden geçti; sürüm bazında telefon sonucu kayıtlı değil |
| Walkman oynatıcısının turuncusunu değiştirmek | **Başarısız.** Denenen yollar ve sonuçları belgeli |
| MAIN içindeki bitmap arşivi | Kısmen anlaşıldı, güvenilir çözücü yok |

## Belgeler

1. [Cihaz, araçlar ve yükleme](docs/01-cihaz-ve-araclar.md)
2. [Masaüstü SWF biçimi](docs/02-swf-bicimi.md)
3. [3x4 menünün iç yapısı](docs/03-menu-yapisi.md)
4. [SWF deneme günlüğü](docs/04-swf-denemeleri.md)
5. [Temalar (.thm)](docs/05-temalar.md)
6. [FS dökümü](docs/06-fs-dokumu.md)
7. [VKP yamaları](docs/07-vkp.md)
8. [Walkman oynatıcısı: tersine mühendislik](docs/08-mediaplayer.md)
9. [Bitmap arşivi](docs/09-bitmap-arsivi.md)
10. [Adres tablosu](docs/10-adresler.md)
11. [MP3 uyumluluğu](docs/11-mp3.md)

## Klasörler

| Klasör | İçerik |
|---|---|
| `menu/surumler` | Menü sürümleri |
| `menu/denemeler` | Biçimi bulana kadar yapılan denemeler |
| `ikonlar` | İkon kaynakları |
| `tema` | Renk teması, tema görselleri, duvar kâğıtları |
| `yamalar` | MediaPlayer deney yamaları ve geri alma dosyaları |
| `tools` | SWF, VKP, firmware ve tema araçları |
| `firmware` | Beklenen dökümlerin adları ve SHA-256 değerleri |

## Hızlı başlangıç

```
pip install -r requirements.txt
python tools/swf/swf_check.py menu/surumler/menu_v5.swf
python tools/swf/rebuild_swf.py menu/surumler/menu_v4.swf yeni_menu.swf
python tools/swf/render_preview.py yeni_menu.swf onizleme
```

VKP araçları MAIN dökümünü ister; bkz. [firmware/README.md](firmware/README.md).

## Uyarılar

- `yamalar/` altındakiler deney yamalarıdır ve hiçbiri oynatıcıyı istenen renge çevirmedi. Bir kısmı telefonu çökertir. Önce [yamalar/README.md](yamalar/README.md) okunmalı.
- Her şey yalnızca R4EA031 içindir. Başka sürümde adresler tutmaz.
- Flash işlemi veri kaybettirebilir. GDFS yedeği alın ve paylaşmayın; IMEI içerir.

## Telif

Firmware dökümleri, flash programları ve başkalarının hazırladığı temalar repoda yoktur. İkonların bir kısmı Steam ifadelerinden, menü SWF'lerinin iskeleti telefonun kendi dosyalarından türetilmiştir; hakları sahiplerine aittir. Sony Ericsson ve Walkman ilgili sahiplerinin markalarıdır.
