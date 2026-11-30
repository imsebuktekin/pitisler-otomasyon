# Pitişler otomasyonu

Bu depo, Pitişler YouTube kanalı (çocuklar için Türkçe eğitici çizgi film) için günlük video üretim hattıdır.

- Günlük bölüm görevi: **docs/GUNLUK_GOREV.md** dosyasını oku ve adım adım uygula.
- Bölüm biçimi örneği: `episodes/2026-12-01/source.py`.
- Video motoru: `engine/` (Node + Playwright, SVG kareler → ffmpeg). Ses ve zamanlama: `tools/build.py`.
- Yayın: `.github/workflows/publish.yml` (`episodes/<tarih>/READY` gönderildiğinde çalışır) ve `tools/publish.py`.
- Kimlik bilgileri depoya ASLA yazılmaz; GitHub Actions gizli değerlerindedir (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN).
- Tüm metinler ve iletişim Türkçe.
