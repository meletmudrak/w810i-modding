# Eski arşivlerden çıkanlar

W810i için yazılanların çoğu 2006–2010 arasında forumlarda kaldı. O forumların bir kısmı kapandı, bağlantıların çoğu öldü. Bu sayfa kazıdan elimde kalanların ne işe yaradığını anlatıyor. Dosyaların kendisi başkalarının emeği olduğu için burada yok; adlarını ve yapanlarını yazdım ki arayan ne aradığını bilsin.

## Nasıl aradım

- Silinmiş arşivlerin izini sürmek
- Ölü bağlantıları Wayback Machine'de açmak
- Adresleri elle değiştirip kaybolmuş sayfaları denemek

## SE-NSE derlemesi

se-nse.net forumundan kalma bir paket. İçindeki belgeler Şubat 2014 tarihli, asıl yazılar daha eski.

| | |
|---|---|
| Ad | `SE-NSE.rar` |
| Boyut | 133.654.951 bayt |
| SHA-256 | `945c21c28d2dbf0697c97cf9d4f06842af2e9041e248fc3ddff82c2a266aefb1` |

Çoğu daha yeni telefonlar için. W810i'nin platformu DB2010'u ilgilendirenler:

| Dosya | Yapan | Ne işe yarar |
|---|---|---|
| `Tutorial How To Extract Your Phones Filesystem` | Willyy1991 | FS dökümünü klasöre açmak; örneği doğrudan W810 |
| `Introduction To Camdriver Modding` | Raiderski, SPU'nun belgesinden | Kamera sürücüsünün dili |
| `Tutorial Elfpack installation` | ElfPack: Rst7, BoBa, Kren | Telefonda `.elf` çalıştırmak |
| `[Tut] Changing Camera Led's Colour! (W810i)` | Marco (Globox360) | Kamera ışığının rengini değiştirmek |
| `SUPER FUNCTION v6.2 FINAL` | strong | W810 için kamera sürücüsü |
| `Ultra Acoustics for W810 W810i` | SmellULater | W810 için ses profili |
| `-=uLtRa BaSs V3.0=-` | SANAL47 | `.apf` kullanan telefonlar için ses profili |

Bu paketlerin hiçbirini bu repoda sınanmış saymayın; aşağıdakiler belgelerin söyledikleridir.

### FS dökümünü açmak

1. `main2raw.exe` üzerine FS `.fbn` dosyasını bırakın, `.raw` çıkar.
2. `sefstool4.exe <dosya>.raw` komutunu komut satırından çalıştırın. Sürükleyip bırakmak yalnızca `.FS` dosyası verebiliyor, klasör vermiyor.

Bu repodaki `tools/firmware/carve_fs.py` aynı `.raw` içinden dosyaları kendi başına kazır; bkz. [FS dökümü](06-fs-dokumu.md).

### Kamera ve ses dosyalarının yeri

| Yol | İçerik |
|---|---|
| `/ifs/settings/camera/camdriver0.dat` | Kamera sürücüsü. Düz metin, Not Defteri'yle açılır |
| `/ifs/settings/acoustic/*.apf` | Ses profilleri. Dosya adı çıkışı ve durumu söyler: `PHF_play`, `farfield_ring`, `handset_0_call` |

Kamera sürücüsü yorumlanan küçük bir dildir: 32 bitlik 16 yazmaç (`r0`–`rF`), `//` ile yorum, `AD = ...;` biçiminde bloklar, `#AD(...)` ile çağrılan ve parametreleri `!0`, `!1` diye okuyan makrolar. Makro kullanılmadan önce tanımlanmış olmalıdır. Kod önceden denetlenmez; hata, yorumlayıcı o satıra gelince ortaya çıkar. Belge, kamera açma/kapama bloğuna kesinlikle dokunulmamasını söyler.

### Kamera ışığının rengi

Yazılım değil, donanım işi: pil kapağının altındaki iki vida ve ikinci kapak sökülür, LED'lerin üstüne bir iki kat renkli saydam malzeme konur.

### Çıkmaz sokak: SE Image Tool

Belgesi DB2020, DB3150, DB3210 ve DB3350'yi sayar, **DB2010'u saymaz**. Yeni modellerde sürükle bırak olan grafik değiştirme işinin hazır yolu W810i için bu araçta görünmüyor. Bitmap arşivini elle çözmeye çalışmam bundan; bkz. [Bitmap arşivi](09-bitmap-arsivi.md).
