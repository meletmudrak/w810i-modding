# MediaPlayer deney yamaları

**Hiçbiri oynatıcıyı istenen renge çevirmedi.** Yöntem örneği ve kayıt olarak duruyorlar. Yalnızca R4EA031 MAIN içindir. `REVERT` dosyası yamayı geri alır.

| Klasör | Ne yapar | Telefonda |
|---|---|---|
| `1-renk-sabitleme` | Beş çağrıyı sabit değerle değiştirir | Etkisiz |
| `2-teshis` | `skipdraw`: çizimi atlar; `passthrough`: özgün çizime geçer; `initcolor`: varsayılan rengi değiştirir | `skipdraw` ekranı siyah yaptı. Diğerleri için kayıt yok |
| `3-cizim-sarmalayici` | Çizime ek kod bağlar | Kalıcı etki yok |
| `4-bitmap-paleti` | Beş bitmap kaydının renklerini değiştirir | Etkisiz, çökme yok |

## Kullanmadan önce

- **`mp_playeronly_*` çökertebilir.** Palet tablosuna ham renk yazar; bu yöntem telefonu yeniden başlattı.
- `mp_isolation` ve `mp_skipdraw` oynatıcı ekranını kullanılmaz hâle getirir.
- 2 ve 3 numaralı klasörlerdeki yamaların çoğu aynı adresi (`0x45257518`) değiştirir. Birini geri almadan diğerini uygulamayın.
- Aynı yamanın `fileoff` ve `memaddr` sürümleri yalnızca adres biçiminde ayrılır.
- `0x` önekli ve bayt arası boşluklu eski dosyalar flash aracında hata verebilir.
- `4-bitmap-paleti` dosyalarında `+44140000` satırı yoktur, adresler dosya offset'idir. Araca göre bu satırı eklemek gerekebilir.
- `mp_gothic_pre_0xC800`, `build_gothic_pre_vkp.py`'nin iki dikdörtgenli eski sürümüyle üretildi; araç bugün farklı çıktı verir.

Eski baytları denetlemek için:

```
python tools/vkp/check_vkp.py yamalar/mediaplayer/4-bitmap-paleti/mp_bitmap_orange2red.vkp
```
