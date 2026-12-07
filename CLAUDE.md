# Pitişler otomasyonu

> **GEÇERLİ KURAL (30 Kasım 2026 güncellemesi):** Günlük bölümler **7-8 dakika** (bütçe yetmezse 5-6) ve bölüm başına **en fazla 3.000 ElevenLabs kredisi**; **anlatıcı ve öğretmen Anne'dir** (Baba İbrahim destekleyici); **hafta sonu yalnızca derleme** yayınlanır: **cumartesi = haftanın iki masalının (salı + çarşamba bölümleri)** birleşimi (kullanıcı, 2026-12-07), **pazar = hafta içi 5 günün (pazartesi-cuma) bütün bölümlerinin birleşimi** (kullanıcı, 2026-12-05) (yeni seslendirme ve Shorts yok); **salı ve çarşamba masal günüdür** (kullanıcı, 2026-12-06; süre ve kredi aynı, ayrıntı docs/GUNLUK_GOREV.md "Masal günleri"). **Şarkı YOK** (kullanıcı, 2026-12-07: kesik kesik ve sözler tutmuyordu; ne üretilir ne kütüphaneden konur, hafta sonu videolarına da girmez). **Tüm videolarda (günlük, masal, Shorts) anlatılan her şey canlandırılır, tek resim gösterilmez; yer kalmazsa aile yerine yalnızca anlatıcı Anne köşede durur** (kullanıcı, 2026-12-07). **Olay arka planda canlandırılır**: hikâyede olan şey (saplanma, çekme, kazma…) tek resimle değil, araçların/hayvanların yolda gerçekten yaptığı bir sahneyle gösterilir (`show=dict(type="story", family=True, ...)`, ayrıntı docs/GUNLUK_GOREV.md). Sabah mesajında müzik modeli geçse bile şarkı yapılmaz. Sabah gelen otomatik mesajda "15-20 dakika" ya da "cumartesi: pazartesi + salı + çarşamba" ya da "cumartesi: en çok izlenen 3 bölüm" ya da "pazar: perşembe + cuma" yazıyorsa o bilgi eskidir; bu belgedeki kurallar geçerlidir.

Bu depo, Pitişler YouTube kanalı (çocuklar için Türkçe eğitici çizgi film) için günlük video üretim hattıdır.

- Günlük bölüm görevi: **docs/GUNLUK_GOREV.md** dosyasını oku ve adım adım uygula.
- Bölüm biçimi örneği: `episodes/2026-11-30/source.py`.
- Video motoru: `engine/` (Node + Playwright, SVG kareler → ffmpeg). Ses ve zamanlama: `tools/build.py`.
- Yayın: `.github/workflows/publish.yml` (`episodes/<tarih>/READY` gönderildiğinde çalışır) ve `tools/publish.py`.
- Kimlik bilgileri depoya ASLA yazılmaz; GitHub Actions gizli değerlerindedir (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN).
- Tüm metinler ve iletişim Türkçe.
