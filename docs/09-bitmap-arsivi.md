# Bitmap arşivi

MAIN içinde sıkıştırılmış, paletli arayüz görselleri var. Biçim **tam çözülmedi**.

## Kayıt başlığı

Örnek: `0x4490b050` (24x20)

```
20 fd 00 4e | 18 00 14 00 00 00 18 00 14 00 | 14 0b 0a | ff ff ff 00 00 00 00 40 41 ...
             genişlik, yükseklik, 0, tekrar    3 bayt     RGB palet
```

- Genişlik ve yükseklik u16 olarak iki kez yazılır. Bu desen aramada tutamak olarak kullanılabilir.
- Palet 3 baytlık RGB girdileridir ve genellikle beyaz, siyah ile başlar.
- 4–240 x 4–320 aralığında 1498 aday başlık bulundu. Bir kısmı rastlantısal eşleşmedir.

## Sıkıştırma

PackBits benzeri bir düzen olası:

- `op >= 0x80`: sonraki baytı `0x101 - op` kez yinele
- `op < 0x80`: izleyen `op + 1` baytı kopyala

Bazı kayıtlar bu varsayımla tanınabilir ikonlar verdi, ama kural genellenemedi. 1498 aday üzerinde palet sayısını `+11` baytından alan denemede (8 ve 4 bit piksel) boyutu, palet sınırı ve kayıt sonu birlikte tutan yalnızca 1 kayıt çıktı. Örnek kayıtta da uzunluk tam oturmadı.

**Bu yüzden arşivdeki piksel verisine yama yapılmamalı.**

## Açık sorular

- `+10`, `+11`, `+12` baytlarının anlamı
- Kayıt öncesindeki tür baytının (`0x1e`, `0x4e`, `0x8e`...) etkisi
- Kimlikten kayda giden tablo

`0x44309490` adresinde artan sıralı 7943 adet `{kimlik: u16, öznitelik: u16}` kaydı var (`0x0005`–`0xfff5`). Öznitelik offset değildir; kayıtlarla ilişkisi kurulamadı.
