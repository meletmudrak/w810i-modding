# Adres tablosu

R4EA031 MAIN, taban `0x44140000`. Dosya offset'i = adres − taban.

## İşlevler

| Adres | İşlev | Kaynak |
|---|---|---|
| `0x45256da0` | NowPlaying başlatma | İnceleme |
| `0x45256e90` | NowPlaying temizleme | İnceleme |
| `0x45256ec4` | NowPlaying çizim | Telefonda doğrulandı |
| `0x45257280` | NowPlaying kapatma | İnceleme |
| `0x45306940` | `DrawRect(x1, y1, x2, y2, kalem, fırça)` | ElfPack kitaplığı, inceleme |
| `0x45306d48` | `DrawString` | ElfPack kitaplığı |
| `0x45532a30` | `GetThemeColor` | ElfPack kitaplığı |
| `0x45191a98` | Geçerli çizim bağlamını alır | ElfPack kitaplığı, inceleme |
| `0x45306b64` | Dikdörtgen doldurma; `0xffff` ise atlanır | İnceleme |
| `0x454396b0` | Süreyi metne çevirir | İnceleme |
| `0x45193674` | `/tpa/system/icons` yükleyicisi, WSP başlıkları | İnceleme |

`DrawRect` ilk dört değeri `r0`–`r3`, kalemi `[sp]`, fırçayı `[sp+4]` üzerinden alır. Renkler RGB565'tir.

## Veri

| Adres | İçerik |
|---|---|
| `0x4454e080` | 1394 bayt boş `FF` alanı |
| `0x4525750c` | NowPlaying sayfa tablosu |
| `0x44309490` | Kimlik/öznitelik tablosu |
| `0x44575cac` | Yazı tipi adları (UTF-16LE) |
| `0x44672312` | `"/tpa/system/icons"` (UTF-16LE) |
| `0x4493da9b` | `MediaPlayer_*` sayfa adları |
| `0x4490b050` | Örnek bitmap kaydı |

## RAM

| Adres | İçerik |
|---|---|
| `0x4c2df7b8` | 67 girişli tablo, çalışma sırasında dolar. **Ham renk yazmak telefonu çökertir** |
| `0x4c0492c4` | Geçerli indeks |
| `0x4c2dfba0` | Geçerli çizim bağlamı işaretçisi |

ElfPack işlev adları Hussein ve IronMaster'ın W810 R4EA031 kitaplık yamasından alınmıştır.
