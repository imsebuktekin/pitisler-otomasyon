# Pitişler Otomasyon

Pitişler YouTube kanalı için her gün 7-8 dakikalık eğitici bir çizgi film ve bir Shorts, cuma günleri 10 dakikayı aşan bir yaratıcılık videosu, cumartesi (haftanın iki masalı: salı + çarşamba) ve pazar (pazartesi-cuma 5 bölüm) günleri ise derleme videolarını üretir ve yayınlar.

## Akış
1. **Her sabah (Türkiye saatiyle ~05:40)** Claude zamanlanmış görevi trendleri tarar, `episodes/<tarih>/source.py` senaryosunu yazar,
   ElevenLabs ile Baba, Anne, Ada ve Uras'ı seslendirir, şarkıyı üretir ve `READY` dosyasıyla depoya gönderir.
2. **GitHub Actions** (`Bölümü üret ve yayınla`) zaman çizelgesini ve ses miksajını kurar, videoyu, Shorts'u ve kapağı oluşturur,
   YouTube'a yükler: uzun video **11:00**'de, Shorts **18:00**'de yayına girer. Açıklamalara bölümler ve kanaldaki diğer videoların
   bağlantıları otomatik eklenir; eski videoların bağlantı listeleri güncellenir.

## Elle çalıştırma
```bash
python3 tools/make_episode.py episodes/2026-12-01
python3 tools/build.py episodes/2026-12-01
node engine/render.js episodes/2026-12-01/build/timeline_long.json long.mp4
node engine/thumb.js episodes/2026-12-01/episode.json kapak.jpg
```
GitHub → Actions → "Bölümü üret ve yayınla" → **Run workflow** ile belirli bir tarihi yeniden yayınlayabilirsin.

## Gizli değerler (GitHub → Settings → Secrets and variables → Actions)
`YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`
