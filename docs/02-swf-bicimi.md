# Masaüstü SWF biçimi

Slot: `/tpa/preset/system/desktop/flash/`

## Güvenli hedef

- Sıkıştırılmamış `FWS`, sürüm 4
- 176x220 sahne
- Flash 4 AVM1 opcode'ları
- Bitmap: `DefineBitsLossless` (tag 20) format 3 ya da `DefineBitsLossless2` (tag 36) format 5
- Çalışan bir dosyanın iskeletini koruyup yalnızca gerekeni değiştirmek

Tek kareli `menu_v1` ve 15 kareli `equalizer` çalıştı; yani çok kareli olmak şart değil.

## Bitmap türleri

| Tür | Gözlem |
|---|---|
| Tag 20, format 3 | Çalışıyor (`equalizer`, `gotik_equalizer`) |
| Tag 36, format 5 | Çalışıyor (`menu_v1` içinde 23 adet). Bazı denemeler ise hiç yüklenmedi |
| Tag 36, format 3 | `GOTIK_HOVER_fmt3` yüklenmedi; telefonun kendi `fw_swf_0` dosyasında var |
| JPEG (tag 21/35) | Denemelerimizde gezinme çalıştı, görseller çizilmedi. Başkalarının çalışan temalarında kullanılıyor |

### Tag 36 düzeltmesi

İlk sonuç "tag 36 bu slotta yüklenmez" idi. Bu genelleme yanlış: çalışan `menu_v1` 23 adet, telefonun kendi `equalizer` dosyası 1 adet tag 36 format 5 içeriyor. `GOTIK_HOVER_lossless2` ve benzerlerinin neden yüklenmediği **bilinmiyor**; etken bitmap türü dışında bir şey olabilir.

JPEG için de benzer bir belirsizlik var. JFIF başlığını kaldırmak (`FFD8 FFDB` ile başlatmak) sorunu çözmedi.

## Tag 20, format 3

- Palet: renk başına 3 bayt RGB, en çok 256 renk, alfa yok
- Satırlar 4 bayta hizalı: `((genislik + 3) // 4) * 4`
- Alfa olmadığı için ikon önceden koyu zemine bindirilmelidir

## Tag 36, format 5

- Piksel başına 4 bayt: A, R, G, B
- RGB değerleri alfa ile önceden çarpılmıştır

## Opcode'lar

Flash 5 karşılıkları yerine Flash 4 olanları kullanın:

| Kullanmayın | Yerine |
|---|---|
| `Add2` (0x47) | `Add` (0x0a), metin için `StringAdd` (0x21) |
| `Modulo` (0x3f) | `x - int(x/N)*N` |
| `Equals2` (0x49) | `Equals` (0x0e) |
| Push tip 7 (integer) | Push tip 1 (float) |

`00_orijinal` dosyasında bu dönüşüm yapılınca gezinme ve başlıklar çalışmaya başladı (`00f4_orijinal_flash4.swf`).

`FSCommand2` (0x2d) Flash Lite'a özgüdür; `fw_swf_1`, `fw_swf_3` ve incelenen temaların hepsinde vardır.

## Firmware içindeki SWF'ler

`tools/firmware/carve_fs.py` ile FS dökümünden çıkarılır.

| Dosya | Offset | Boyut | Kare | Bitmap |
|---|---|---|---|---|
| `fw_swf_0` | `0x577800` | 42232 | 1 | 4 tag 36/f3, 2 JPEG |
| `fw_swf_1` | `0x88f800` | 166825 | 121 | 18 tag 36/f5, 36 tag 20/f3 |
| `fw_swf_2` (`equalizer`) | `0x8b8800` | 78918 | 15 | 24 tag 20/f3, 1 tag 36/f5 |
| `fw_swf_3` | `0x8cc000` | 67962 | 73 | 25 tag 36/f5 |

### `equalizer` ikonları

24 adet 46x40 bitmap. Her uygulamanın normal ve odaklı hâli var:

| Normal / odaklı | Uygulama | Normal / odaklı | Uygulama |
|---|---|---|---|
| 1 / 26 | MediaPlayer | 13 / 38 | Dosya yöneticisi |
| 3 / 28 | İnternet | 15 / 40 | Rehber |
| 5 / 30 | Oyun | 17 / 42 | Radyo |
| 7 / 32 | Kamera | 19 / 44 | Aramalar |
| 9 / 34 | Mesajlar | 21 / 46 | Ajanda |
| 11 / 36 | Walkman | 23 / 48 | Ayarlar |

![Özgün ikonlar](img/equalizer_orijinal_ikonlar.png)

## İncelenen üçüncü taraf temalar

Telefonda çalıştığı bilinen dosyalar; repoda yoklar. Bazılarının başka bir slotta çalışmış olması mümkün.

| Dosya | Kare | Bitmap |
|---|---|---|
| `Aperture.swf` | 2 | 14 tag 36/f5, 1 tag 36/f3, 2 JPEG |
| `HIM.swf` | 15 | 74 tag 36/f5, 1 JPEG |
| `Passion_desktop.swf` | 91 | 2 tag 36/f5, 1 JPEG |
| `Simplee_176x220.swf` | 15 | 13 tag 36/f5, 24 JPEG |
| `Thekingoffighters.swf` | 15 | 74 tag 36/f5, 2 JPEG |
| `crayon_176x220.swf` | 10 | 12 JPEG |
| `deathnote_176x220.swf` | 15 | 3 tag 36/f5, 12 JPEG |
