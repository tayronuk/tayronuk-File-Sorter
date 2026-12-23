# İndirilenler Klasörü Düzenleyici

[English](README.md)

Dağınık İndirilenler klasörünü toplar. Dosyaları türüne göre alt klasörlere taşır, istersen önce planı gösterir ve son işlemi geri alabilir. Tek Python dosyası, kurulacak bir şey yok.

![Önizleme, düzenleme ve geri alma](docs/demo.png)

## Kullanım

Python 3.9 ya da üstü gerekir.

```bash
git clone https://github.com/tayronuk/downloads-file-sorter.git
cd downloads-file-sorter
python main.py --dry-run
```

Bu komut yalnızca neyin taşınacağını yazar. Gerçekten düzenlemek için `--dry-run` kısmını kaldır.

| Komut | Ne yapar |
|---|---|
| `python main.py` | İndirilenler klasörünü düzenler |
| `python main.py D:\Stuff` | Başka bir klasörü düzenler |
| `python main.py --dry-run` | Planı gösterir, bir şey değiştirmez |
| `python main.py --undo` | Son çalıştırmada taşınanları geri koyar |

## Bilmekte fayda var

- Hiçbir dosyanın üzerine yazılmaz. `photo.jpg` zaten varsa yenisi `photo (1).jpg` olur.
- Klasörler, gizli dosyalar ve bitmemiş indirmeler yerinde kalır.
- Geri alma yalnızca son çalıştırmayı hatırlar. Liste klasörün içindeki `.file-sorter-log.json` dosyasındadır.
- Dosya türü eklemek için `main.py` başındaki `EXTENSIONS` bölümünü düzenle.

## Lisans

MIT
