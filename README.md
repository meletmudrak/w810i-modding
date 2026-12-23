# W810i'yi modlarken eski arşivlerden keşfettiklerim

2006 model bir Sony Ericsson W810i'yi baştan aşağı gotik yapmaya çalıştım. Altı ay sürdü. İşin zor yanı kod değil, bilgiyi bulmaktı: forumlar kapanmış, bağlantılar ölmüş, dosyalar silinmişti. Silinmiş arşivleri kazdım, Wayback Machine'de sayfa sayfa gezdim, adresleri elle değiştirip kaybolmuş sayfaları aradım. Bulamadığımı da firmware'i söküp kendim çıkardım.

Çoğunu ne kadar aradıysam hazır halde bulamadım. Bir daha kaybolmasın diye hepsini buraya, düzenli halde koyuyorum. İşe yarayanlar kadar yaramayanlar da yazılı.

*English: what I dug up from dead forums and archives, and worked out from the firmware itself, over six months of modding a Sony Ericsson W810i (DB2010, firmware R4EA031): Flash Lite menus, themes, VKP patches and notes on the Walkman player. Documentation is in Turkish.*

| Açılış | Menü | Kamera ışığı |
|---|---|---|
| <img src="docs/img/telefonda_acilis.jpg" width="230"> | <img src="docs/img/telefonda_menu.jpg" width="230"> | <img src="docs/img/telefonda_kirmizi_isik.jpg" width="230"> |

Üçü de gerçek telefondan. **[Videoyu izle](docs/video/w810i_modlu.mp4)** (1 dk 54 sn, sessiz)

## Öne çıkan bulgular

- **Menü SWF'inin telefonda çalışan yapısı.** Uyumsuz dosya hata vermez, düz kırmızı ekran verir. Neyin geçip neyin geçmediği tek tek denendi. → [SWF biçimi](docs/02-swf-bicimi.md), [deneme günlüğü](docs/04-swf-denemeleri.md)
- **Boş çıkan menü başlıklarının nedeni.** `MENU_CAMERA_TXT` gibi akla gelen kimlikler bu firmware'de yok; doğrusu `MENU_CAMI_TXT`. → [Menü yapısı](docs/03-menu-yapisi.md)
- **FS dökümünden dosya kazıma.** Ham dökümün içindeki tar başlıklarından dosyalar tek tek çıkarılabiliyor. → [FS dökümü](docs/06-fs-dokumu.md)
- **Walkman oynatıcısının içi.** Turuncu ekran bir tema dosyasından değil firmware'den geliyor. Adresler ve başarısız denemeler yazılı. → [Oynatıcı](docs/08-mediaplayer.md)
- **Forumdan kalan paket.** Kamera sürücüsünün dili, ses profilleri, FS açma yolu. → [Eski arşivler](docs/12-eski-arsivler.md)

## Durum

| Konu | Durum |
|---|---|
| 3x4 gotik menü | Telefonda çalışıyor. Videodaki ikonlar `menu_v5` ile aynı |
| Gotik ikonlu `equalizer` menüsü | Telefonda çalıştı |
| Kırmızı kamera ışığı | Telefonda çalışıyor |
| Uzun menü başlıkları | Kırpılıyor: "File manager" yerine "File manag" |
| Walkman oynatıcısının turuncusunu değiştirmek | **Başarısız.** Videoda da hâlâ turuncu |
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
12. [Eski arşivlerden çıkanlar](docs/12-eski-arsivler.md)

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

Firmware dökümleri, flash programları, forum paketleri ve başkalarının hazırladığı temalar repoda yoktur. İkonların bir kısmı Steam ifadelerinden, menü SWF'lerinin iskeleti telefonun kendi dosyalarından türetilmiştir; hakları sahiplerine aittir. Sony Ericsson ve Walkman ilgili sahiplerinin markalarıdır.
