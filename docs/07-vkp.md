# VKP yamaları

VKP, firmware üzerinde bayt değiştiren metin biçimidir:

```
; yorum
+44140000
01117518: C56E2545 81E05444
```

- Satır: `ADRES: ESKI YENI`
- `+44140000` varsa adresler MAIN dosya offset'idir, yoksa bellek adresi yazılır
- Bellek adresi = dosya offset'i + `0x44140000`
- Adreste `0x` öneki ve bayt aralarında boşluk kullanılmamalı; bu biçim flash aracında hata verdi
- Çok baytlı değerler little-endian

Araç `0x44000000–0x46000000` dışındaki adresleri `PATCH ADDRESS MISMATCH` ile reddetti.

## Araçlar

| Araç | İş |
|---|---|
| `check_vkp.py` | Eski baytları MAIN dökümüyle karşılaştırır |
| `revert_vkp.py` | Geri alma yaması üretir |
| `build_*.py`, `mediaplayer_vkp.py` | Oynatıcı deneylerini üretir, çıktı `build/vkp/` |

```
python tools/vkp/check_vkp.py yama.vkp
python tools/vkp/revert_vkp.py yama.vkp yama_REVERT.vkp
```

`check_vkp.py` yalnızca eski baytların uyduğunu söyler; yamanın güvenli olduğunu göstermez.

## Kod ekleme

Dosya offset'i `0x40e080` (`0x4454e080`) konumunda 1394 bayt boş `FF` alanı var. Oynatıcının çizim işaretçisi buraya yönlendirilerek kod çalıştırıldı.

Dikkat: başka yamalar da bu alanı kullanıyor olabilir. Üst üste yama uygulamadan önce kontrol edin.
