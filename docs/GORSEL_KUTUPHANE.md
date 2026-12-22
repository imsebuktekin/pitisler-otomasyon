# Görsel kütüphanesi (kullanıcı kararı, 2026-12-22)

Kullanıcı Eymen ile Öğreniyorum kanalının görsellerini Pitişler'den kaliteli buldu ("paintte yapılmış gibi duruyor").
Neden: o kanal karakter, araç, bina ve arka planları **yapay zekâ ile çizilmiş ayrıntılı 2B resimler** olarak kullanıyor;
Pitişler her şeyi kodla basit şekillerden (daire, dikdörtgen) çiziyordu.
Kullanıcı örnek görseli onayladı: **"Bu tarz olsun"** ve **"yarından itibaren bu tarzda üret, görsel hareketleri de aynı kalitede olsun"**.

## Tarz (referans: `assets/manual/ornek_karakterler_ai.jpg`)
Üretim istemi (aynı tarzı korumak için her yeni görselde bu kalıp kullanılır):
> Kids cartoon character sheet on plain white background, polished 2D vector illustration, modern kids app style,
> clean outlines, soft shading and highlights, big shiny friendly eyes, rosy cheeks, bright colors, high detail, no text.
> … full-body … side by side facing viewer, not overlapping: …

Aile tarifleri: Anne (uzun dalgalı koyu kestane saç, turkuaz elbise, sarı çiçek broş), Baba İbrahim (sakalsız, gözlüksüz,
koyu kabarık saç, beyaz polo, kot, beyaz spor ayakkabı), Ada (kahverengi iki yandan toplu saç, sarı tokalar, pembe kalpli elbise),
Uras (sarı dikenli saç, mavi yıldızlı tişört, lacivert şort). Yeni karakter sayfalarında aile görseli referans olarak verilir.

## Şu an kullanılanlar (2026-12-23'ten itibaren)
- `assets/sprites/anne.png, baba.png, ada.png, uras.png`: videoda ve kapaklarda vektör ailenin yerine geçer (`engine/characters.js`).
  Hareket: nefes, konuşurken hece ritminde esneme ve sallanma, sevinçte zıplama, dansta eğilme, ayak altında gölge.
- `domuz.png, kurt.png`: kesildi ama KULLANILMIYOR (kurt oturur pozda; koşan/yürüyen sahnelerde garip durur).
- **Kapaklarda karakterler 2-3 px beyaz dış kontürlüdür** (kullanıcı, 2026-12-22; `engine/thumb.js` `kontur()`, `engine/cover.js`).
- **Kesim kalite kuralı (kullanıcı, 2026-12-22: "kolların altında arka plan beyazlığı var, böyle acemilikler yapma"):**
  kol-gövde arası gibi kapalı boşluklar da silinir (araç bunu `rembg` isnet-anime modeliyle ayırt eder; beyaz kıyafet, göz akı korunur),
  kenarlardaki beyaz hale temizlenir. Her yeni kesim kullanmadan önce KOYU ve TURUNCU zemin üstünde büyütülerek kontrol edilir:
  kapalı boşluk, beyaz hale, kesik kıyafet olmamalı. (`pip install "rembg[cpu]"` gerekir.)
- Kesme aracı: `python3 tools/sprite_kes.py <beyaz_zeminli_sayfa.jpg> assets/sprites ad1,ad2,...` (soldan sağa).

## KALICI KURAL: bir kez üret, depoya kaydet, hep oradan kullan (kullanıcı, 2026-12-22)
- Karakter, hayvan, araç, eşya, arka plan görselleri **bir kez** üretilir; kesilip `assets/sprites/` altına kaydedilir,
  `assets/sprites/katalog.json`'a yazılır ve commit edilir. Motor (`engine/sprites.js`) hepsini buradan okur.
- Katalogda olan bir görsel **asla yeniden üretilmez**. Yeni üretim yalnızca yeni hikâye/araç/hayvan/eşya gerektiğinde yapılır
  ve o da hemen depoya kaydedilir.
- Günlük bölümde sahnede katalogda olmayan bir hayvan/araç/eşya varsa: vidIQ `vidiq_image_generate` ile (görsel başına 12 kredi,
  kullanıcı izni 2026-12-22) eksikleri TEK sayfada toplu üret (beyaz zemin, 4-6 nesne yan yana, yan görünüm, sağa bakan),
  kes, koyu ve turuncu zeminde kontrol et, kataloğa yaz, commit et. vidIQ bakiyesi yetmezse mevcut vektör çizim kullanılır
  (ElevenLabs görseli yalnız kullanıcı onayıyla).
- Tarz birliği: her üretimde aile sayfası (`assets/manual/ornek_karakterler_ai.jpg`, kopyası vidIQ'da) referans görsel olarak verilir
  ve aşağıdaki istem kalıbı kullanılır. Hayvanlar için bir türün yan görünümü gelmeden önden görünümlü dosyası `kullan: false` kalır.
- Motor hareketleri (`engine/sprites.js`): nefes, yürüme sekmesi, koşuda öne eğilme, sevinçte zıplama ve inişte basılma,
  konuşmada hece ritmi, uyku, üzüntü, uçuş, araçta motor titreşimi. Aile: `engine/characters.js`.

### İstem kalıbı (hayvan/araç sayfası)
> Kids cartoon sticker sheet on plain pure white background, polished 2D vector illustration, modern kids app style, same art style as the
> reference image (clean outlines, soft shading and highlights, big shiny friendly eyes, rosy cheeks, bright colors, high detail), no text,
> no ground, no shadows on the background. N full-body items in one row, evenly spaced with wide white gaps, NOT touching or overlapping,
> each in SIDE VIEW facing RIGHT, standing/walking pose: …

## 4 Ocak 2027 vidIQ üretimi (kullanıcı onayı 2026-12-22: "4 Ocak'ta kalan görselleri vidIQ ile üret")
vidIQ 4 Ocak 23:39'da (TR) 150 krediye yenilenir; +14 ek kredi = 164 kredi = 13 görsel. Sıra (önemliden önemsize):
1. Aile, konuşma için ağzı KAPALI aynı poz (referans: aile sayfası) — konuşurken ağız açık/kapalı dönüşümlü.
2. Aile, yürüme + el sallama pozları.
3-7. Hayvanlar (yan görünüm, sağa bakan, 5'er): masal ve öğretici sırasındakiler önce —
   (eşek, köpek, kedi, horoz, domuz) (kurt, tilki, tavşan, kaplumbağa, kuzu) (inek, at, tavuk, civciv, ördek)
   (aslan, fil, ayı, maymun, zürafa) (karınca, arı, kurbağa, balık, baykuş).
8-9. Araçlar (yan görünüm, sağa bakan): (araba, itfaiye, ambulans, polis arabası, okul otobüsü) (kepçe, vinç, damperli kamyon, traktör, tren).
10-13. Arka planlar (16:9, karaktersiz): çiftlik, orman, şehir (bayraklı silüet, cami), ev içi (salon).
Kalanlar (diğer arka planlar, eşyalar, ek pozlar) sonraki aylara ya da kullanıcı onayıyla ElevenLabs'e kalır.

## Sırada: tam kütüphane (ElevenLabs kredisi 2026-12-30'da yenilenince, maliyet kullanıcıya sunulup onay alınır)
Her görsel bir "sayfa"dır (beyaz zemin, 4-6 nesne yan yana), sonra `sprite_kes.py` ile ayrılır. Görsel başına ~165 kredi
(bytedance-seedream-5.5) ya da vidIQ'da 12 kredi. Tahmini toplam 4.000-5.000 ElevenLabs kredisi (bir kez).
1. Aile pozları: konuşma (ağız açık/kapalı), yürüme, el sallama, sevinç, oturma, arabada oturma (Anne, Baba, Ada, Uras).
2. Hayvanlar (yürüyen yan görünüm + ön görünüm): masal sırasındakiler önce (eşek, köpek, kedi, horoz, domuz, kurt, tilki,
   tavşan, kaplumbağa, karınca, güvercin, fil, fare, kurbağa, tavuk, inek, koyun, at, ördek, aslan, ayı, baykuş, turna).
3. Araçlar (yan görünüm, tekerlekler ayrı katman): araba, itfaiye, ambulans, polis, kepçe, vinç, damperli kamyon, otobüs, tren, roket.
4. Arka planlar (16:9, karakter yokken): çiftlik, orman, şehir (bayraklı silüet), park, ev içi, mutfak, banyo, okul, deniz, uzay, kar.
5. Eşyalar: ev türleri (saman, tahta, tuğla), ağaç, çiçek, meyve-sebze, oyuncak.
Kütüphane geldikçe motor, kahraman (`engine/heroes.js`) ve araç (`engine/vehicles.js`) çizimlerinin yerine bu görselleri koyar.
