"""Başlık için aranan cümleyi bulur (ücretsiz). python3 tools/arama.py "yürüyen merdiven" "yürüyen merdiven çocuk"

1) YouTube arama önerileri: velilerin gerçekten yazdığı cümleler, üstteki daha çok aranır. 2) İlk sonuçların izlenmesi: konuya ilgi var mı?
Öneri sitesi ağ izninde yoksa yalnız 2. kısım çalışır; o zaman sonuç başlıklarında ortak geçen sözleri kullan.
"""
import json, subprocess, sys, urllib.parse, urllib.request


def oneri(q):
    u = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(dict(client="firefox", ds="yt", hl="tr", gl="tr", q=q))
    try:
        r = urllib.request.urlopen(u, timeout=15); return json.loads(r.read().decode(r.headers.get_content_charset() or "utf-8"))[1]
    except Exception as e:
        return [f"(öneri alınamadı: {e})"]


def sonuc(q, n=8):
    try:
        o = subprocess.run(["yt-dlp", "--flat-playlist", "-J", f"ytsearch{n}:{q}"], capture_output=True, text=True, timeout=60)
        return [(e.get("view_count") or 0, e["title"], e.get("channel")) for e in (json.loads(o.stdout) or {}).get("entries", [])]
    except Exception as e:
        return [(0, f"(arama yapılamadı: {e})", "")]


for q in sys.argv[1:]:
    print(f"\n# {q}\nÖneriler:", *[f"  {i + 1}. {x}" for i, x in enumerate(oneri(q))], sep="\n")
    print("İlk sonuçlar:", *[f"  {v / 1000:8.0f}B  {t[:80]} · {k}" for v, t, k in sonuc(q)], sep="\n")
