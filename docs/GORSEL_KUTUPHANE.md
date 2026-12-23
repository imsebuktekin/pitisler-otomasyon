# Görsel kütüphanesi (2026-12-22 akşamı yenilendi)
Kullanıcı kararları: "artık 3d ve 2d her şeyi bu kaynağı oluşturarak kullan", "yarından itibaren tüm görselleri ve videoları ve hareketleri buradan
öğrendiğin yeteneklerle yap", "bir kez oluşturduktan sonra depoya kaydet ve oradan kullan".

- **Hayvan, araç, eşya:** `assets/sprites3d/` (hareket şeritleri, büyük kapak kareleri, `katalog.json`). Üreten: `motor3d/uret.py`. Kredi harcamaz.
- **Mekânlar:** `assets/arka/<ad>.webp` ve `<ad>_dik.webp` (gökyüzü saydam; gökyüzü `engine/arka.js`'te hareketli).
- **3B aile (2026-12-23):** `motor3d/insan.hpp`; adları anne3, baba3, ada3, uras3. Gözler küçük kalır (kullanıcı: "çok abartılı, küçült").
- **2B aile (düz ekranlar):** kullanıcının onayladığı 2B çizimler. Kaynak `assets/sprites/kaynak/`, hareketler `tools/aile_canlandir.py` ile üretildi (kredisiz).
  Tarifler: Anne (dalgalı kestane saç, turkuaz elbise), Baba İbrahim (sakalsız, gözlüksüz, beyaz polo, kot), Ada (iki yandan toplu saç, pembe kalpli elbise),
  Uras (sarı dikenli saç, mavi yıldızlı tişört, lacivert şort).
- **Bir kez üret kuralı:** katalogda olan yeniden üretilmez; eksik olan modele eklenir ve commit edilir.
- **Kesim kalite kuralı (kullanıcı, 2026-12-22):** kol altı gibi boşluklarda beyazlık, kenarda beyaz hale ya da yenmiş kıyafet olamaz. Her kesim koyu ve turuncu
  zeminde büyütülerek kontrol edilir.
- **Kapakta karakterler 2-3 px beyaz dış kontürlüdür** (`kontur()`), kendiliğinden.
- **Ücretli üretim:** gerekmiyor. 4 Ocak 2027 vidIQ planı hayvan/araç/arka plan için İPTAL (3B motor karşılıyor). Ailenin yürüme, oturma
  pozları da artık 3B modelden gelir.

Kullanım, sahne ve kapak kuralları: `.claude/skills/pitisler-gorsel/SKILL.md`.
