# Pitişler otomasyonu

> **GEÇERLİ KURAL (30 Kasım 2026 güncellemesi):** Günlük bölümler **7-8 dakika** (bütçe yetmezse 5-6) ve bölüm başına **en fazla 3.000 ElevenLabs kredisi** (cuma yaratıcılık videosu: en fazla 4.500, kullanıcı 2026-12-18); **anlatıcı ve öğretmen Anne'dir** (Baba İbrahim destekleyici); **hafta sonu yalnızca derleme** yayınlanır: **cumartesi = haftanın iki masalının (salı + çarşamba bölümleri)** birleşimi (kullanıcı, 2026-12-18), **pazar = hafta boyunca yayınlanan TÜM videoların (pazartesi-cuma) uzun derlemesi** (kullanıcı, 2026-12-05 ve 2026-12-10) (yeni seslendirme ve Shorts yok); **salı ve çarşamba masal günüdür** (kullanıcı, 2026-12-18; süre ve kredi aynı, ayrıntı docs/GUNLUK_GOREV.md "Masal günleri"). **HAFTALIK PROGRAM (kullanıcı, 2026-12-18): pazartesi ve perşembe öğretici video + sonunda pekiştirme soruları (soru sayısı kapaktaki süre etiketinde: "{DK} DAKİKA • 4 SORU"); salı ve çarşamba masal; cuma YARATICILIK GÜNÜ: 10 dakikayı geçen uzun yaratıcılık videosu (kredi en fazla 4.500, "Yaratıcı Videolar" listesi; ayrıntı docs/GUNLUK_GOREV.md "Cuma: Yaratıcılık günü").** **Şarkı YOK** (kullanıcı, 2026-12-07: kesik kesik ve sözler tutmuyordu; cuma şarkı günü planı da iptal, 2026-12-10). **Tüm videolarda (günlük, masal, Shorts) anlatılan her şey canlandırılır, tek resim gösterilmez; yer kalmazsa aile yerine yalnızca anlatıcı Anne köşede durur** (kullanıcı, 2026-12-07). **Olay arka planda canlandırılır**: hikâyede olan şey (saplanma, çekme, kazma…) tek resimle değil, araçların/hayvanların yolda gerçekten yaptığı bir sahneyle gösterilir (`show=dict(type="story", family=True, ...)`, ayrıntı docs/GUNLUK_GOREV.md). Sabah mesajında "cuma masal", "cumartesi: salı + çarşamba + cuma" ya da "Pazartesi-Cuma: 7-8 dakikalık bölüm" yazsa da cuma 10+ dakikalık yaratıcılık günüdür ve cumartesi derlemesine yalnızca salı + çarşamba masalları girer. Sabah gelen otomatik mesajda "15-20 dakika" ya da "cumartesi: pazartesi + salı + çarşamba" ya da "cumartesi: en çok izlenen 3 bölüm" ya da "pazar: perşembe + cuma" yazıyorsa o bilgi eskidir; bu belgedeki kurallar geçerlidir.

> **KONUŞMA HIZI (kullanıcı, 2026-12-23: "anlatım çok yavaş, can sıkıyor"):** Konuşmalar **1,4 kat** hızlı ve olay sahnelerinde cümle arası bekleme en çok 1,5 sn (`tools/build.py` `SPEECH_TEMPO`, `STORY_PAUSE`; kendiliğinden). Bölümler 4-6 dakika olabilir (cuma yaratıcılık yine 10+ dk). Süreyi beklemeyle DEĞİL, olay ve anlatımla doldur.

> **"DEDİ / DEMİŞ" KURALI (kullanıcı, 2026-12-23):** Anlatıcı bir kahramanın sözünü aktarınca cümleyi "demiş" ya da "dedi" ile bağlar: "Üst üste dizilelim! demiş eşek." Masalda "demiş", öğretici videoda "dedi". Sözü iki noktayla bırakma ("Eşek bir fikir bulmuş: Üst üste çıkalım!" YANLIŞ).

> **GÖRSEL YETENEK (kullanıcı, 2026-12-22; 23 Aralık 2026'dan itibaren TÜM video, Shorts ve kapaklar):** Görsel, arka plan ve hareketler **`.claude/skills/pitisler-gorsel/SKILL.md`** yeteneğiyle yapılır; bölüm yazmadan ÖNCE oku. Hayvan, araç, eşya ve mekânlar depodaki kredisiz 3B motordan gelir (`assets/sprites3d/katalog.json`, `assets/arka/`); aile onaylı 2B çizimlerdir ve `assets/sprites/` altındaki canlandırılmış karelerle oynar. **Ücretli görsel üretimi YOK**: katalogda olmayan hayvan/araç/mekân `motor3d/`'ye model olarak eklenir. Her şey bir kez üretilir, depodan kullanılır. Ayrıntı: docs/GORSEL_KUTUPHANE.md.

> **SİNEMA (kullanıcı, 2026-12-22; 23 Aralık 2026'dan itibaren):** Videolar çizgi film gibi akıcı ve sinematik olmalı. `show type="story"` sahneleri gerçek 3B film olarak çekilir; bölüm yazmadan önce **`.claude/skills/pitisler-gorsel/kurallar/sinema.md`** oku, ışığı duyguya göre seç (`bg="park@gunbatimi"`), göndermeden önce `tools/film_onizle.js` şeridine bak. Yayın makinesinde çizim 1-1,5 saat sürer: READY en geç 08:00 TR.

> **KAPAK BAŞLIĞI VE ANNE SESİ (kullanıcı, 2026-12-22):** Kapaktaki kahverengi tabela KALKTI; başlık zeminsiz, büyük, kabartma renkli harflerle sol üstte durur (`engine/thumb.js`, kendiliğinden). Anne'nin sesi ElevenLabs'te yenilendi; ses kimliği aynı (`dUbpJ5qw9ZFmjWPvD77r`, "Demet"), yeni üretilen tüm Anne replikleri yeni sesle çıkar. Eski bölümlerin hazır kayıtları (derlemelerde) eski sesle kalır.

> **VİDEO GİRİŞİ (kullanıcı, 2026-12-19):** "Merhaba, ben İbrahim/Ada/Uras" gibi tanıtma replikleri YOK; Anne açar: "Merhaba çocuklar! Bugün … öğreneceğiz / yapacağız." (masal: "… masalını dinleyeceğiz").

> **AÇIKLAMA ZAMAN DAMGALARI (kullanıcı, 2026-12-19):** "⏱️ Bölümler" satırları Google aramasına benzer soru cümleleridir (ör. "Çocuklar için en faydalı besinler nelerdir?"); her bölüme `ara="..."` yaz (ayrıntı docs/GUNLUK_GOREV.md).

Bu depo, Pitişler YouTube kanalı (çocuklar için Türkçe eğitici çizgi film) için günlük video üretim hattıdır.

- Günlük bölüm görevi: **docs/GUNLUK_GOREV.md** dosyasını oku ve adım adım uygula.
- Bölüm biçimi örneği: `episodes/2026-11-30/source.py`.
- Görsel yetenek: `.claude/skills/pitisler-gorsel/`; 3B model motoru: `motor3d/`.
- Video motoru: `engine/` (Node + Playwright, SVG kareler → ffmpeg). Ses ve zamanlama: `tools/build.py`.
- Yayın: `.github/workflows/publish.yml` (`episodes/<tarih>/READY` gönderildiğinde çalışır) ve `tools/publish.py`.
- Kimlik bilgileri depoya ASLA yazılmaz; GitHub Actions gizli değerlerindedir (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN).
- Tüm metinler ve iletişim Türkçe.
