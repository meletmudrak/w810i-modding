# Cihaz, araçlar ve yükleme

| | |
|---|---|
| Model | Sony Ericsson W810i |
| Platform | DB2010 (Baseband ID 8040, protokol 3.1) |
| Firmware | R4EA031, bölge EUROPE_2 |
| Güvenlik | CID49, sertifika rengi RED |
| Ekran | 176x220, RGB565 |
| İşlemci kodu | ARM / Thumb |

## Telefon içi yollar

| Yol | İçerik |
|---|---|
| `/tpa/preset/system/desktop/flash/` | Masaüstü menü SWF'leri |
| `/tpa/user/theme/` | Kullanıcı temaları (`.thm`) |
| `/tpa/preset/system/wap/opmenu` | WAP menüsü görselleri |

## Araçlar

| Araç | Kullanım |
|---|---|
| XS++ 3.1 | FS'te gezme, dosya ekleme ve silme, MAIN flashlama. Kullanılan sürümde FS'ten tek dosya indirilemedi |
| SETool2 | Flash ve VKP uygulama, GDFS yedeği |
| Ghidra | MAIN incelemesi. Döküm sembolsüz; Thumb kodunda decompiler çıktısı capstone ile doğrulanmalı |
| Python, Pillow, capstone | Bu repodaki araçlar |

## XS++ ile dosya yükleme

1. Telefonu kapatın.
2. XS++'ta bağlantıyı başlatın, `C` tuşunu basılı tutarak kabloyu takın. Süre 30 saniyedir.
3. Araç CS-loader'ı yükler ve FS dizinini çıkarır. Bu yaklaşık bir dakika sürer.
4. Eski dosyayı silip yenisini aynı adla yükleyin.
5. `Shutdown` ile çıkın, kabloyu çıkarıp telefonu açın.

`Cannot open phone communication port` hatası, telefon süre içinde bağlanmadığında görüldü; yeniden denemek yeterli oldu.

## Bozuk menü dosyası

Uyumsuz bir SWF düz kırmızı ekran verir. Bir denemede telefon PIN ekranında takıldı ve sonradan kurtarıldı. Çözüm, çalışan bir SWF'yi aynı yola geri yüklemektir.
