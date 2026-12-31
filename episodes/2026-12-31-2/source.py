# 31 Aralık 2026 (perşembe 13:00) — YILBAŞI HAZIRLIĞI (kullanıcı isteği; KONU_HAVUZU "31 ARALIK"; RENK SERİSİ: süslerin renk sırası). Noel Baba ve dinî içerik yok.
# Ağaç adım adım süslenir: @cam_agaci → @yilbasi_agaci1 → @yilbasi_agaci2 → @yilbasi_agaci (önceki exit, yenisi aynı yerde enter). Fişi yalnız büyükler takar. Sonda 4 soru.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_2026-12-31-2.json")))
EP = dict(
  date="2026-12-31", saat=13, kadro="aile",
  title="Yılbaşı Ağacı Süsleme 🎄 Sırada Hangi Renk Var? | Pitişler", arama="yılbaşı ağacı süsleme",
  intro_title="Yılbaşı Ağacı Süsleme",
  thumbnail=_KAPAK,
  playlists=["renkler", "aliskanliklar"],
  description=dict(greeting_emoji="🎄",
    hook="Yılbaşı ağacımızı süslüyoruz! Kırmızı, sarı, mavi... Sırada hangi renk var? Peki sarı yıldız nerede saklanmış?",
    intro="Anne anlatıyor; Uras, Ada ve Baba süs kutusunu açıyor, süsleri renk sırasıyla takıyor, sarı yıldızı arıyor ve hep birlikte geri sayıyor.",
    bullets=["🔴🟡🔵 Süsleri renk sırasıyla takıyoruz", "🙋 Yüksek dallara büyükler uzanır", "🔌 Işıkların fişini yalnız büyükler takar",
             "⭐ Sarı yıldız en tepeye", "🔟 10'dan geriye sayıyoruz: Mutlu yıllar!", "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!"],
    question="❓ Senin ağacında en çok hangi renk süs var?",
    method="Öykü bir sorunla başlar (süslerin renkleri karışmış); renk sırası tekrar edilir, izleyen çocuk sıradaki rengi söyler. Güvenlik kuralı (fiş) olayın içinde gösterilir.",
    parent_note="Video 2-5 yaş için hazırlandı. Evde süsleri birlikte renk sırasıyla dizin ve 'sırada hangi renk var?' diye sorun; prize ve ışıklara yalnız büyükler dokunsun. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "yılbaşı", "yılbaşıağacı", "renkler", "eğiticivideo", "çocukvideoları"],
  tags=["yılbaşı ağacı süsleme", "yılbaşı hazırlığı", "yeni yıl çocuk videosu", "renk sırası", "renkleri öğreniyorum",
        "geri sayım", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
AGX = .62
# Sıra: 0 URAS, 1 ADA, 2 BABA, 3 çam, 4 ağaç (kırmızı), 5 (+sarı), 6 (+mavi), 7 (+yanan ışıklar), 8 (+yıldız), 9 süs kutusu (Baba'nın elinde), 10-12 yerde kırmızı/sarı/mavi süs,
# 13 yıldız, 14 ışık dizisi (yerde, sönük), 15 saat, 16 priz, 17 fişli priz, 18 fiş, 19 süs kutusu (yerde)
def salon(agac=3, **ek):
    A = [dict(e="@uras3", x=.16, y=.80, size=520, face="right"), dict(e="@ada3", x=.33, y=.80, size=433, face="right"), dict(e="@baba3", x=.90, y=.80, size=780, face="left")]
    A += [dict(e=f"@{m}", x=AGX, y=.74, size=640, z=-1.2, hidden=(i + 3 != agac)) for i, m in enumerate(["cam_agaci", "yilbasi_agaci1", "yilbasi_agaci2", "yilbasi_agaci3", "yilbasi_agaci4", "yilbasi_agaci"])]
    A += [dict(e="@sus_kutusu", size=170, hidden=True, tut=2), dict(e="@sus_kirmizi", x=.33, y=.91, size=85, hidden=True), dict(e="@sus_sari", x=.385, y=.92, size=85, hidden=True),
          dict(e="@sus_mavi", x=.44, y=.91, size=85, hidden=True), dict(e="@yildiz", x=.455, y=.855, size=115, hidden=True), dict(e="@isik_dizisi", x=.36, y=.91, size=220, hidden=True),
          dict(e="@saat", x=.50, y=.64, size=240, z=-1.4, yuk=1.6, hidden=True), dict(e="@priz", x=.85, y=.64, size=110, z=-1.4, yuk=1.5, hidden=True), dict(e="@priz_fisli", x=.85, y=.64, size=110, z=-1.4, yuk=1.5, hidden=True),
          dict(e="@fis", x=.47, y=.92, size=85, hidden=True), dict(e="@sus_kutusu", x=.51, y=.88, size=170, hidden=True)]
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
def degis(eski, yeni, b=0.0): return {eski: dict(exit=1, bekle=b), yeni: dict(enter=1, bekle=b)}
YER = dict(_10=dict(hidden=False), _11=dict(hidden=False), _12=dict(hidden=False), _19=dict(hidden=False))
CH.append(dict(title="Süs Kutusu", emoji="📦", ara="Yılbaşı ağacı nasıl süslenir?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon()), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün yılbaşı ağacımızı *süsleyeceğiz!*", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[curious] Salonda yeşil bir çam ağacı var. Ama hiç *süsü* yok.", {"cam": "genis", "gorsel_yok": "süs henüz yok", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[happy] Baba süs kutusunu getirdi. [whispers] Bakalım içinde ne var?", {"cam": "genis", "do": {9: dict(enter=1), 2: dict(act="walk", to=.64, dur=1.6), **degis(9, 19, 1.9)}}),
    ("anne", "[excited] *Kırmızı* süs! *Sarı* süs! *Mavi* süs!", {"cam": "yakin", "do": {10: dict(enter=1, bekle=.3), 11: dict(enter=1, bekle=1.1), 12: dict(enter=1, bekle=1.9)}}),
    ("ada", "[curious] Ama renkler *karışmış!*", {"cam": "genis", "do": {1: dict(act="talk", say="Karışmış!")}}),
    ("anne", "[warmly] Hadi sırayla takalım: kırmızı, sarı, *mavi*.", {"cam": "genis", "do": {2: dict(act="walk", to=.90, dur=1.2), 0: dict(act="happy"), 1: dict(act="happy")}}),
  ]),
]))
CH.append(dict(title="Sırada Hangi Renk?", emoji="🔴", ara="Yılbaşı süsleri hangi sırayla takılır?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon(_0=dict(x=.30), _1=dict(x=.20), _2=dict(x=.94), **YER)), lines=[
    ("anne", "[playful] Uras *kırmızı* süsü ağaca taktı.", {"cam": "genis", "do": {0: dict(act="walk", to=.52, dur=1.3), 1: dict(act="walk", to=.38, dur=.8, bekle=1.5), 10: dict(exit=1, bekle=.5), **degis(3, 4, 1.6)}}),
    ("anne", "[happy] Ada da *sarı* süsü taktı.", {"cam": "genis", "do": {0: dict(act="walk", to=.78, dur=.9), 1: dict(act="walk", to=.52, dur=.9, bekle=.15), 11: dict(exit=1, bekle=.3), **degis(4, 5, 1.05)}}),
    ("anne", "[curious] Kırmızı, sarı... [whispers] Sırada hangi *renk* var?", {"cam": "genis", "pause": 1.5, "do": {0: dict(act="idle", face="left"), 1: dict(act="idle")}}),
    ("uras", "[excited] *Mavi!*", {"cam": "genis", "do": {0: dict(act="happy", hop=1, say="Mavi!")}}),
    ("anne", "[excited] Evet! Uras *mavi* süsü de taktı.", {"cam": "genis", "do": {1: dict(act="walk", to=.30, dur=1.0), 0: dict(act="walk", to=.48, dur=1.3, bekle=.2), 12: dict(exit=1, bekle=1.2), **degis(5, 6, 1.7)}}),
  ]),
]))
CH.append(dict(title="Fişi Büyükler Takar", emoji="🔌", ara="Yılbaşı ışıklarının fişini kim takar?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon(agac=6, _0=dict(x=.48), _1=dict(x=.24), _2=dict(x=.74), _16=dict(hidden=False), _19=dict(hidden=False))), lines=[
    ("anne", "[curious] En üst dala Uras *yetişemedi*. [warmly] Yüksek yerlere büyükler uzanır.", {"cam": "genis", "do": {0: dict(act="sad"), 2: dict(act="cheer", bekle=1.6)}}),
    ("anne", "[playful] Sonra Uras ışıkları gördü. Fişini takmak istedi.", {"cam": "genis", "do": {14: dict(enter=1), 18: dict(enter=1), 0: dict(act="walk", to=.40, dur=1.2, bekle=1.0)}}),
    ("anne", "[gasps] Dur Uras! [deep voice] Fişi yalnız *büyükler* takar! dedi Baba.", {"cam": "genis", "do": {2: dict(act="walk", to=.52, dur=1.1, say="Fişi büyükler takar!"), 18: dict(tut=2, bekle=1.2), 0: dict(act="idle")}}),
    ("anne", "[happy] Baba fişi taktı ve ışıklar *yandı!*", {"cam": "genis", "do": {18: dict(exit=1, bekle=1.3), 2: dict(act="walk", to=.72, dur=1.1, face="right"), 14: dict(exit=1, bekle=.2), 16: dict(exit=1, bekle=1.3), 17: dict(enter=1, bekle=1.3), **degis(6, 7, 1.3), 0: dict(act="happy", hop=1, bekle=1.4), 1: dict(act="happy", hop=1, bekle=1.5)}}),
  ]),
]))
CH.append(dict(title="Sarı Yıldız Nerede?", emoji="⭐", ara="Yılbaşı ağacının tepesine ne takılır?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon(agac=7, _0=dict(x=.16), _1=dict(x=.32), _2=dict(x=.80), _17=dict(hidden=False), _19=dict(hidden=False))), lines=[
    ("anne", "[curious] Ama ağacın *tepesi* boş kaldı. [whispers] Yıldız nerede?", {"cam": "genis", "gorsel_yok": "yıldız henüz bulunmadı", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[gasps] Kutunun arkasından *sarı* bir ışık parlıyor!", {"cam": "yakin", "do": {13: dict(enter=1, bekle=1.0)}}),
    ("ada", "[excited] Buldum! Sarı *yıldız!*", {"cam": "genis", "do": {1: dict(act="walk", to=.40, dur=.8), 13: dict(tut=1, bekle=.8)}}),
    ("anne", "[warmly] Ada yıldızı Baba'ya verdi. Baba onu en *tepeye* taktı.", {"cam": "genis", "do": {1: dict(act="walk", to=.52, dur=1.0), 2: dict(act="walk", to=.70, dur=1.0), 13: dict(tut=2, bekle=1.2, exit=1, exit_bekle=2.1), **degis(7, 8, 2.6), 0: dict(act="happy", bekle=2.8)}}),
  ]),
]))
CH.append(dict(title="Mutlu Yıllar!", emoji="🎉", ara="Yılbaşında geri sayım nasıl yapılır?", scenes=[
  dict(bg="home", show=dict(type="story", actors=salon(agac=8, _0=dict(x=.30), _1=dict(x=.42), _2=dict(x=.84), _15=dict(hidden=False), _17=dict(hidden=False))), lines=[
    ("anne", "[excited] Ağaç ışıl ışıl! Şimdi hep birlikte *sayalım!*", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy")}}),
    ("anne", "[slowly] On... dokuz... sekiz... yedi... altı... beş... dört... üç... iki... bir...", {"cam": "genis", "gorsel_yok": "saat ekranda", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[excited] *Mutlu yıllar!*", {"cam": "genis", "do": {i: dict(act="happy", hop=1) for i in range(3)}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6})
def kart(opts, ans, lines, konu=None):   # soru kartı: karlı arka plan (kar yağışı kartı canlı tutar)
    return dict(bg="winter", cast=[], show=dict(type="choice", options=opts, answer=ans, **({"konu": konu} if konu else {})), lines=lines)
def evde(lines): return dict(bg="home", show=dict(type="story", actors=salon(agac=8, _0=dict(x=.30), _1=dict(x=.42), _2=dict(x=.84), _17=dict(hidden=False))), lines=lines)
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Yılbaşı ağacı süslemede nelere dikkat edilir?", scenes=[
  kart([dict(emoji="🟢", label="Yeşil"), dict(emoji="🔵", label="Mavi")], 1, [
    ("anne", "[excited] Şimdi sıra sende! Sana *dört* soru soracağım. Hazır mısın?", {"gorsel_yok": "soru kartı"}),
    ("anne", "[curious] Kırmızı, sarı... Sırada hangi renk var? Yeşil mi, mavi mi?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("uras", "[excited] *Mavi!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Mavi!")}}),
    ("anne", "[happy] Bravo! Sırada *mavi* var.", {"cam": "genis", "gorsel_yok": "mavi süs ağaçta", "do": {0: dict(act="happy", hop=1)}})]),
  kart([dict(emoji="🟣", label="Mor"), dict(emoji="🟡", label="Sarı")], 1, konu="@yildiz", lines=[
    ("anne", "[curious] Yıldızımız ne renkti? Mor mu, sarı mı?", {"pause": 3.0}),
    CD]),
  evde([
    ("ada", "[happy] *Sarı!*", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Sarı!")}}),
    ("anne", "[excited] Aferin! Yıldız *sarı*.", {"cam": "genis", "do": {1: dict(act="happy", hop=1)}})]),
  kart([dict(emoji="👨", label="Büyükler"), dict(emoji="🧒", label="Çocuklar")], 0, [
    ("anne", "[curious] Işığın fişini kim takar? Büyükler mi, çocuklar mı?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("uras", "[playful] *Büyükler!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Büyükler!")}}),
    ("anne", "[slowly] Doğru! Fişi *büyükler* takar.", {"cam": "genis", "do": {2: dict(act="happy")}})]),
  kart([dict(emoji="2️⃣", label="İki"), dict(emoji="5️⃣", label="Beş")], 0, [
    ("anne", "[curious] Birden önce hangi sayı var? İki mi, beş mi?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  evde([
    ("ada", "[excited] *İki!*", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="İki!")}}),
    ("anne", "[excited] *Dört* soruyu da bildin. Aferin sana!", {"cam": "genis", "do": {i: dict(act="happy", hop=1, bekle=.3 * i) for i in range(3)}})]),
]))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Yılbaşı ağacı süslerken neler öğrendik?", scenes=[
  evde([
    ("anne", "[warmly] Süsleri sırayla taktık: kırmızı, sarı, mavi. Fişi büyükler taktı, sarı yıldız en tepede!", {"cam": "genis", "gorsel_yok": "süsler ve yıldız ağaçta", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Mutlu yıllar çocuklar! [warmly] Hoşça kalın!", {"cam": "genis", "do": {i: dict(act="happy", hop=1, bekle=.3 * i) for i in range(3)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=1, scenes=[0], hook="SIRADA HANGİ|RENK VAR?", title="Sırada Hangi Renk Var? 🎄 Yılbaşı Ağacı #shorts",
  description=dict(greeting_emoji="🎄", hook="Kırmızı, sarı... Sırada hangi renk var?", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "yılbaşı", "renkler"])
