# Walkman oynatıcısı: tersine mühendislik

Amaç "Now Playing" ekranındaki turuncuyu koyu kırmızıya çevirmekti. **Başarılamadı.** Bu belge, aynı yolların yeniden denenmemesi için sonuçları toplar.

## Yapı

Oynatıcı MAIN içinde bir "sayfa" uygulamasıdır; dışarıdan değiştirilebilen bir arayüz dosyası yoktur. Sayfa tablosu `0x4525750c`:

| Adres | Değer | Anlam |
|---|---|---|
| `0x4525750c` | `0x4493daaa` | `"MediaPlayer_NowPlaying"` |
| `0x45257510` | `0x45256da1` | Başlatma |
| `0x45257514` | `0x45256e91` | Temizleme |
| `0x45257518` | `0x45256ec5` | Çizim |
| `0x4525751c` | `0x45257281` | Kapatma |

Tek sayı ile biten adresler Thumb kodunu gösterir.

## Telefonda denenenler

| Deneme | Sonuç |
|---|---|
| Beş `bl 0x4530803c` çağrısını sabit renkle değiştirmek | Görünür değişiklik yok |
| Palet girdilerine ham renk yazmak | Telefon çöktü, yeniden başladı |
| Çizim işaretçisini boş işleve yönlendirmek (`mp_skipdraw`) | Ekran siyah, ses devam etti: işaretçi doğru |
| Özgün çizimden sonra dikdörtgen çizmek (`mp_repaint_test`) | Görünmedi |
| Yalnızca tam ekran kırmızı çizmek (`mp_isolation`) | Yaklaşık 1 saniye kırmızı, sonra içerik üstünü kapattı |
| Özgün çizimden önce dikdörtgen çizmek (`mp_gothic_pre`) | Turuncu kaldı |
| 5 bitmap kaydının turuncu ve yeşil palet renklerini değiştirmek | Değişiklik yok, çökme yok |
| Renk teması yüklemek | Oynatıcı turuncu kaldı |

## Statik inceleme

- Başlatma işlevi sayfadaki 12 dolgu rengini `0xffff` yapar. Çizim işlevi bu değeri görünce dolguyu atlar.
- Sayfanın çizim işlevinde görülen etkin işler metin çizimidir: başlık, sanatçı, süre, sayaç.
- `0x454397ac` ve `0x454396b0` metin biçimlendirme işlevleridir. `0xe953` ailesi bu yüzden büyük olasılıkla görsel değil metin kimliğidir.
- `0x44575cac` tablosu yazı tipi adları içerir (`D_7R`, `E_14BI`, `E_16BI`, ..., `ICON_16BIT_V2`). Renk paleti sanılmıştı. İlk denemede sabitlenen beş değer de bu nedenle büyük olasılıkla renk değil yazı tipi tanıtıcısıydı.
- `/tpa/system/icons` yolunu okuyan kod WSP/HTTP başlık alanlarıyla ilgilidir; oynatıcıyla ilgisi yoktur.

## En olası açıklama

Turuncu çerçeve sayfaya değil, onu saran pencereye ait ve başka bir kod tarafından düzenli olarak yeniden çiziliyor. Bu, eklenen çizimlerin kaybolmasını ve sayfada turuncu bulunamamasını açıklar. Çizen kod bulunmadığı için **doğrulanmış değildir**.

## Devam edilecekse

1. Ekranı yaklaşık saniyede bir yenileyen pencere yöneticisi kodunu bulmak
2. Çerçeve renginin nereden geldiğini izlemek
3. Yeni yama denemeden önce bu iki noktayı statik olarak doğrulamak

Kör turuncu araması işe yaramıyor: `0xfc00` MAIN içinde 20746 kez geçiyor.
