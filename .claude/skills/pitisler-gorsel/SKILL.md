---
name: pitisler-gorsel
description: Pitişler videoları, Shorts'ları ve kapakları için görsel, arka plan, karakter ve hareket üretme yeteneği (kredisiz 3B motor, sahne ve gökyüzü kitaplığı, aile animasyonu, kapak kuralları). Bölümde yeni hayvan, araç, eşya ya da arka plan gerektiğinde, kapak hazırlarken, sahne yazarken ve render öncesi kontrol yaparken kullan.
---
# Pitişler görsel yeteneği

Kullanıcı kararı (2026-12-22): 23 Aralık 2026'dan itibaren tüm görseller, arka planlar ve hareketler bu yetenekle yapılır; ücretli görsel üretimi yapılmaz.
Aile (Anne, Baba İbrahim, Ada, Uras) film sahnelerinde 3B'dir (kullanıcı, 2026-12-23): `@anne3 @baba3 @ada3 @uras3` (`motor3d/insan.hpp`). Soru kartı gibi düz ekranlarda onaylı 2B çizimleri kalır.
**Metinde geçen her nesne sahnede görünür**; elde tutulan nesne `tut=<oyuncu no>` ile bağlanır (docs/GUNLUK_GOREV.md).

**ÖNCE OKU: `kurallar/sinema.md`.** Olay ve masal sahneleri artık gerçek 3B film olarak çekilir (akan kamera, ışık, lens, oyunculuk, canlı doğa); video çizgi film gibi akmalı (kullanıcı, 2026-12-22).

## Ne nerede
| İhtiyaç | Yer | Bölümde kullanım |
|---|---|---|
| Hayvan, araç, eşya | `assets/sprites3d/` (liste: `katalog.json`) | `e="@esek"` ya da emojisi `e="🐶"` |
| Arka plan | `assets/arka/` + `engine/arka.js` | `bg="farm"`, gökyüzü seçerek `bg="farm@gunbatimi"` |
| 3B aile (film) | `assets/sprites3d/` | `e="@anne3"` (`@baba3 @ada3 @uras3`) |
| 2B aile (düz ekran) | `assets/sprites/<ad>_<hareket>.webp` | kendiliğinden (idle, talk, joy) |
| Efekt | `engine/efekt.js` | kendiliğinden (yaylı giriş, patlama, ışıltı, sabit hızlı yürüyüş, yumuşak kamera) |
| 3B motor ve modeller | `motor3d/` | yeni model eklemek için |

Arka planlar: `park farm road sehir orman winter night sea space home mutfak insaat`, soyut `sunburst@tema` (gunes seker nane gok mor seftali).
Gökyüzleri: `gunduz sabah gunbatimi gece masal kis deniz uzay`. **Senaryonun saatine ve duygusuna göre seç** (akşam yolculuğu `@gunbatimi`, hayal `@masal`).
Hareketler (hayvan): `idle talk walk run joy(happy/cheer) sad sleep`; konuşan hayvanda `talk` kendiliğinden gelir. Araç: `idle drive joy`, `dig` (kepçe, ekskavatör), `collect_*` (çöp kamyonu).
Araç `act="drive"` ile yerinde durursa yolun çizgileri akar.

## Sahne yazma
1. Baş karakter büyük olsun: yatayda ana hayvan `size` 380-460, yan karakterler 240-320, araç 280-430. Küçük figür dizisi yapma.
2. Ayaklar zemine bassın: hayvan `y` ≈ .78-.84, yolda araç `y` ≈ .84-.86.
3. Her replikte biri bir şey yapsın; aynı anda en çok iki kişi zıplasın, diğerleri dinlesin (`idle`).
4. Yürüyen karakter `act="walk"` + `to`; kaçan `act="run"`. Varınca `idle` ya da tek sevinç.
5. Yeni gelen `hidden=True` + `enter=1` ile gelir (yıldız patlaması kendiliğinden).

## Kapak
- **YENİ KURALLAR (kullanıcı, 2026-12-24, aşağıdakilerden önce gelir):** Onaylı örnek: `ornekler/kapak_kalibi_onayli.jpg`. sağ üst köşede Uras ve Ada'nın kafaları (maskot; her mevsim aynı, şapkasız) sabit (x > .72, y < .38 boş kalsın), yazı en çok 3 kelimelik arama sorgusu, etiket başlıktan küçük ve yalnız süre, konu sayısı yok ( `badge_yer="sol"`, sol alt köşede genişliğin %28'i × yüksekliğin %18'i boş kalsın), renk canlı. En iyi arka plan gerçek olay anı: `kare=dict(replik="c2s0l3", ek=.6, zoom=1.2, x=.4, y=.5)` (önce `tools/build.py`). Kapakta kahramanın yüzü kadrajın en az üçte biri olsun. Mevsim kıyafeti: `tools/mevsim.py`.
`thumbnail=dict(style="masal", title="BREMEN|MIZIKACILARI", bg="farm@gunbatimi", badge="{DK} DAKİKA • MASAL", badge_yer="sol", glow_x=.72, scene=[...])`
- Bu düzen (`style="masal"`) öğretici ve yaratıcılık günlerinde de kullanılır (örnek: `ornekler/araba_guvenligi.json`); kabartma başlık yalnız bu düzendedir.
- `scene` öğesi: `dict(e="@esek", x=.71, y=.70, size=640, act="happy", z=4, flip=False, rot=0)`; `z` öndekini belirler. Ayak hizası `y*1080 + .45*size`.
- Tek baskın kahraman/küme sağda, başlık solda. Masalın **en ikonik anı** seçilir (Bremen: üst üste dört hayvan). Hiçbir yüz kapanmaz, etiket yüz ya da ana nesne üstüne gelmez.
- Başlık **zeminsizdir** (kahverengi tabela kalktı, kullanıcı 2026-12-22): iki satır tek blok, kabartma renkli harfler. Başlık alanı x < .59, y < .37; oraya yüz koyma. Karakterlerde beyaz 2-3 px kontur kendiliğindendir. Örnek: `ornekler/bremen.json`.

- **Karakterler birbirine DEĞMEZ ve başlığın/etiketin arkasında KALMAZ (kullanıcı, 2026-12-23):** aralarında boşlukla yan yana dizilir. `thumb.js` çakışmada, taşmada ve başlık altında kalmada "UYARI kapak" yazar: uyarı bitene kadar x değerlerini aç ya da ölçüyü küçült. Yalnız masalın gereği üst üste duranlarda (Bremen kulesi) `ust=True` yaz.
- Ailede herkese aynı `ayak=.822` (ayak çizgisi) ver; boylar kendiliğinden gerçek orandadır. Dört kişilik hazır düzen: `ornekler/aile_kapak.json`.

**Shorts kapağı** (`EP["short"]["cover"]=dict(who="uras", word="HUUUU!", hero="@kurt")`): arka plan ilk sahneden gelir; başka mekân `bg=`, düz renkli desen için `bg="sunburst"` + `color`. Ana nesne büyük ve önde durur.

## CadQuery eşyaları
Hazır: `@masa @sandalye @sandik @kuyu @fener @tencere @kopru @degirmen`. Mobilya, makine, yapı gibi köşeli ve parçalı eşyayı `motor3d/cad/uret_cad.py` içine yeni fonksiyonla ekle (kutu, silindir, döndürme, kesme, en son pah), sonra `MODELLER`'e adını yazıp `kaydet` çalıştır. Hayvan ve yumuşak biçimler `hayvan.hpp`'de kalır.

Yılbaşı eşyaları (`motor3d/yilbasi.hpp`): `@yilbasi_agaci1 @yilbasi_agaci2 @yilbasi_agaci` (az süslü, süslü, ışıklı ve yıldızlı), `@sus_kirmizi @sus_sari @sus_mavi @yildiz @hediye @isik_dizisi @sus_kutusu @kurabiye @kardan_adam @saat`.

Masal kahramanları ve eşyaları (`motor3d/masal.hpp`): `@kurabiye_adam @agustos` (bütün hareketler), `@testi @havuc @uzum @ekmek @ag @gitar`. Kapakta şaşkın/korkmuş yüz: `act="korku"` (aile dışında bütün hayvanlarda var; yeni hayvanda `uret.py kapak <model> korku`).

## Yeni model ekleme (katalogda yoksa; kredisiz)
1. Hayvan → `motor3d/hayvan.hpp`, araç/eşya → `arac.hpp`, mekân → `sahne.hpp`. En yakın mevcut modeli örnek al; +Z ön, +Y yukarı, yüz SAĞA bakar.
2. Adını ve emojisini `motor3d/uret.py` `MODELLER`'e (mekânı `SAHNELER`'e) ekle.
3. `python3 motor3d/uret.py onizle <model> <hareket> <cikti.png>` ile bak, düzelt, sonra `python3 motor3d/uret.py kaydet <model>` (mekân: `sahne <ad>`).
4. Çıkan dosyaları commit et. Bir kez üretilir, hep depodan kullanılır. Gerekenler: C++20 derleyici, numpy, pillow.
Aile çizimi değişirse: kaynak `assets/sprites/kaynak/`, sonra `python3 tools/aile_canlandir.py` (opencv-python-headless gerekir).

## Göndermeden önce kontrol
- `node engine/render.js <timeline.json> x --frame 25 --png /tmp/k.jpg`: her sahneden en az bir kare; `--aralik 20-35` ile kısa klip.
- Bak: baş karakter 3 saniyede anlaşılıyor mu, kesik/beyaz hale var mı, ayak yere basıyor mu, yazı yüzü kapatıyor mu, `undefined` var mı.
- Kapağı 320×180 küçültüp tekrar bak. Kusur varsa düzelt, yeniden çiz, yeniden bak.

Ayrıntı: `kurallar/sinema.md`, `kurallar/tasarim.md`, `kurallar/hareket.md`, `kurallar/veri_ve_yerlesim.md` (d3). Kaynak ve lisanslar: `LISANSLAR.md`.
