# Temalar (.thm)

`.thm`, kök dizininde `Theme.xml` ve görseller bulunan sıkıştırılmamış bir tar arşividir. Eksik görsellerde firmware varsayılanı kullanılır; yalnızca renklerden oluşan tema geçerlidir.

```xml
<Sony_Ericsson_theme version="4.1">
  <Desktop_style Type="File" Source="menu.swf"/>
  <Background Color="0x000000"/>
</Sony_Ericsson_theme>
```

`Desktop_style` yalnızca SWF'nin adını tutar. Dosya arşive girmez; telefonda `/tpa/preset/system/desktop/flash/` altında ayrıca bulunmalıdır.

## Temayı bir SWF'ye bağlama

```
python tools/theme/thm_flash_joiner.py
```

Pencereden `.thm` ve `.swf` seçilir. Araç yalnızca `Desktop_style` satırını değiştirir ve sonucu `build/tema/` altına yazar.

## Repodaki dosyalar

| Dosya | İçerik |
|---|---|
| `tema/GOTIK_player.thm` | Siyah, gümüş ve kırmızı renk teması |
| `tema/GOTIK_player_Theme.xml` | Aynı temanın okunabilir XML'i |
| `tema/gothic_skin/` | Başlık ve vurgu görselleri |
| `tema/duvar-kagidi/` | 176x220 iki GIF |

## Sınır

Tema, Walkman "Now Playing" ekranının turuncusunu değiştirmez. Başlık görselleri ve ilerleme çubuğu renkleri zaten koyu kırmızı olan bir tema etkinken de oynatıcı turuncu kaldı.
