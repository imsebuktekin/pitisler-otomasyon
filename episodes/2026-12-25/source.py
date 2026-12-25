# 25 Aralık 2026 (cuma) — YARATICILIK: renk karıştırma (KONU_HAVUZU cuma #1; kullanıcı 2026-12-24: SADE kur, anlatım ile görüntü çakışmasın, boy oranları doğru)
# Tek olay, tek mekân (karlı bahçe), üç karışım; her karışım dört adımda: iki dolu kova -> devrilir -> "Sence?" (sonuç görünmez) -> sonuç rengi adı söylenirken gelir.
# Kova boyu: Uras size 520 (120 cm) iken @boya_ 230, @dokuk_ 290. Devrilme: @boya_ exit + aynı x/y'de @dokuk_ enter, aynı replikte; sağdaki kova flip.
# Kredi: tasarruf modu (kalan ~8.100, yenilemeye 5 iş günü). Yeni öykü kısa; 10 dakikayı arkadaki eski öyküler tamamlar.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_karistirma.json")))
EP = dict(
  date="2026-12-25", kadro="aile", yaratici=True,
  title="Renk Karıştırma 🎨 Sarı ile Mavi Karışınca Ne Olur? | Pitişler", arama="renk karıştırma",
  intro_title="Renkleri Karıştırıyoruz",
  thumbnail=_KAPAK,
  playlists=["yaratici", "renkler"],
  description=dict(greeting_emoji="🎨",
    hook="Ada'nın en sevdiği renk yeşil, ama yeşil boya yok! Uras ile Ada karların üstünde boya kovalarını devirip yeni renkler buluyor.",
    intro="Anne anlatıyor; Uras ile Ada üç ana rengi ikişer ikişer karıştırıyor: sarı ile mavi, kırmızı ile sarı, kırmızı ile mavi. Her seferinde önce sen tahmin et!",
    bullets=["💛💙 Sarı ile mavi karışınca yeşil olur", "❤️💛 Kırmızı ile sarı karışınca turuncu olur", "❤️💙 Kırmızı ile mavi karışınca mor olur",
             "🖐️ Sen de yap: iki parmak boyasını kâğıtta karıştır", "🧹 Boyadan sonra birlikte toplarız"],
    question="❓ Sen olsan hangi iki rengi karıştırırdın?",
    method="Her karışım aynı dört adımla gösterilir: iki kova, devrilme, tahmin sorusu, yeni renk. Çocuk sonucu görmeden önce tahmin eder; Anne rengi yavaş ve tek vurguyla söyler.",
    parent_note="Video 2-5 yaş için hazırlandı. Evde yıkanabilir parmak boyası ve bir kâğıtla aynı karışımları birlikte deneyin; boyayı ağza ve yüze sürmemeyi hatırlatın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "renkkarıştırma", "renkler", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["renk karıştırma", "renkler karışınca hangi renk olur", "sarı ile mavi karışınca", "renkleri öğreniyorum", "ana renkler",
        "çocuklar için renkler", "boya karıştırma", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
# Sıra: 0 URAS, 1 ADA, sonra kovalar
def oyuncu():
    return [dict(e="@uras3", x=.235, y=.80, size=520, face="right"), dict(e="@ada3", x=.765, y=.80, size=433, face="left")]
def karisim(sol, sag, son):   # 2-3 dolu kovalar, 4-5 dökük kovalar, 6 sonuç göleti (gizli)
    return oyuncu() + [dict(e=f"@boya_{sol}", x=.39, y=.80, size=230), dict(e=f"@boya_{sag}", x=.61, y=.80, size=230, flip=True),
        dict(e=f"@dokuk_{sol}", x=.39, y=.80, size=290, hidden=True), dict(e=f"@dokuk_{sag}", x=.61, y=.80, size=290, flip=True, hidden=True),
        dict(e=f"@golet_{son}", x=.50, y=.87, size=330, hidden=True)]
DEVIR_SOL = {2: dict(exit=1), 4: dict(enter=1), 0: dict(act="happy")}
DEVIR_SAG = {3: dict(exit=1), 5: dict(enter=1), 1: dict(act="happy")}

CH.append(dict(title="Yeşil Boya Yok!", emoji="🎨", ara="Ana renkler hangileridir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=oyuncu() + [dict(e="@boya_kirmizi", x=.38, y=.80, size=230), dict(e="@boya_sari", x=.50, y=.80, size=230),
       dict(e="@boya_mavi", x=.62, y=.80, size=230)]), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün renkleri *karıştırıp* yeni renkler yapacağız!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Uras ile Ada, karların üstüne *renkli* bir resim yapmak istedi.", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[curious] Bakalım hangi boyalar var? [slowly] *Kırmızı*, sarı ve mavi.", {"cam": "yakin", "zoom": 1.4}),
    ("anne", "[sad] Yeşil boya yok! [warmly] dedi Ada. [softly] Onun en sevdiği renk yeşildi.", {"cam": "genis", "gorsel_yok": "yeşil boya yok; birazdan karıştırılıp bulunacak", "do": {1: dict(act="sad", say="Yeşil yok!")}}),
    ("anne", "[warmly] Hiç üzülme Ada! [excited] İki rengi karıştırırsak, yeni bir renk *buluruz*!", {"cam": "genis", "do": {1: dict(act="happy"), 0: dict(act="happy", hop=1)}}),
  ]),
]))
CH.append(dict(title="Sarı ile Mavi", emoji="💚", ara="Sarı ile mavi karışınca hangi renk olur?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=karisim("sari", "mavi", "yesil")), lines=[
    ("anne", "[curious] İşte bir *sarı* kova, bir de *mavi* kova.", {"cam": "genis"}),
    ("anne", "[playful] Uras sarı kovayı yavaşça devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": DEVIR_SOL}),
    ("anne", "[playful] Ada da mavi kovayı devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": DEVIR_SAG}),
    ("anne", "[whispers] Sarı ile mavi birbirine akıyor... [curious] Sence hangi renk olacak?", {"cam": "yakin", "zoom": 1.4, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[excited] *Yeşil!* [slowly] Sarı ile mavi karışınca yeşil olur!", {"cam": "genis", "do": {6: dict(enter=1), 0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
    ("ada", "[happy] Yaşasın! Yeşil boyam oldu!", {"cam": "yakin", "do": {1: dict(act="happy", say="Yeşil!")}}),
  ]),
]))
CH.append(dict(title="Kırmızı ile Sarı", emoji="🧡", ara="Kırmızı ile sarı karışınca hangi renk olur?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=karisim("kirmizi", "sari", "turuncu")), lines=[
    ("anne", "[happy] Şimdi iki yeni kova var: *kırmızı* ve sarı.", {"cam": "genis"}),
    ("anne", "[playful] Uras kırmızı kovayı devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": DEVIR_SOL}),
    ("anne", "[playful] Ada sarı kovayı devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": DEVIR_SAG}),
    ("anne", "[whispers] Kırmızı ile sarı karışıyor... [curious] Sence hangi renk olacak?", {"cam": "yakin", "zoom": 1.4, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[excited] *Turuncu!* [slowly] Kırmızı ile sarı karışınca turuncu olur!", {"cam": "genis", "do": {6: dict(enter=1), 0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
    ("uras", "[playful] Turuncu, benim rengim!", {"cam": "yakin", "do": {0: dict(act="happy", say="Turuncu!")}}),
  ]),
]))
CH.append(dict(title="Kırmızı ile Mavi", emoji="💜", ara="Kırmızı ile mavi karışınca hangi renk olur?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=karisim("kirmizi", "mavi", "mor")), lines=[
    ("ada", "[curious] Kırmızı ile maviyi karıştırsak ne olur?", {"cam": "genis", "do": {1: dict(act="talk", say="Ne olur?")}}),
    ("anne", "[playful] Uras kırmızı kovayı devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": {**DEVIR_SOL, 1: dict(act="idle")}}),
    ("anne", "[playful] Ada mavi kovayı devirdi. [excited] Şırıl şırıl!", {"cam": "genis", "do": DEVIR_SAG}),
    ("anne", "[whispers] Kırmızı ile mavi karışıyor... [curious] Sence hangi renk olacak?", {"cam": "yakin", "zoom": 1.4, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[excited] *Mor!* [slowly] Kırmızı ile mavi karışınca mor olur!", {"cam": "genis", "do": {6: dict(enter=1), 0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
  ]),
]))
def sergi(**ek):   # arka sırada üç ana renk kovası, önde üç yeni renk
    return oyuncu() + [dict(e="@boya_kirmizi", x=.40, y=.64, size=170), dict(e="@boya_sari", x=.50, y=.64, size=170), dict(e="@boya_mavi", x=.60, y=.64, size=170),
        dict(e="@golet_yesil", x=.35, y=.97, size=250), dict(e="@golet_turuncu", x=.50, y=.97, size=250), dict(e="@golet_mor", x=.65, y=.97, size=250)]
CH.append(dict(title="Sen de Yap!", emoji="🖐️", ara="Evde renk karıştırma nasıl yapılır?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sergi()), lines=[
    ("anne", "[excited] Şimdi sıra *sende!* Evde de renkleri karıştırabilirsin.", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[warmly] Bir büyüğünden iki parmak boyası iste: *sarı* ile mavi.", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[slowly] Bir kâğıda biraz sarı koy... yanına da biraz mavi koy.", {"cam": "yakin", "zoom": 1.3, "pause": 6.0, "do": {0: dict(act="happy"), 1: dict(act="happy")}, "gorsel_yok": "kâğıt izleyicinin evinde; ekranda kovalar"}),
    ("anne", "[playful] Şimdi parmağınla karıştır. Karıştır, karıştır, karıştır!", {"cam": "genis", "pause": 12.0, "do": {0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),   # konuşmasız: izleyen çocuk karıştırır, çocuklar zıplar
    ("anne", "[curious] Hangi renk oldu? [excited] *Yeşil!* Aferin sana!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy", say="Yeşil!")}}),
    ("anne", "[excited] Şimdi de *kırmızı* ile sarıyı dene! Karıştır, karıştır!", {"cam": "genis", "pause": 12.0, "do": {0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
    ("anne", "[curious] Bu sefer ne oldu? [excited] *Turuncu!* Harika!", {"cam": "genis", "do": {0: dict(act="happy", say="Turuncu!"), 1: dict(act="happy")}}),
    ("anne", "[softly] Boyayı ağzımıza, yüzümüze sürmeyiz. [warmly] Sadece kâğıda boyarız.", {"cam": "genis", "gorsel_yok": "kâğıt izleyicinin evinde", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[curious] Sen olsan hangi iki rengi karıştırırdın?", {"cam": "yakin", "zoom": 1.3, "pause": 6.0, "do": {0: dict(act="happy", hop=1), 1: dict(act="happy", hop=1)}}),
  ]),
]))
CH.append(dict(title="Hangi Renkler Ne Olur?", emoji="🌈", ara="Hangi renkler karışınca ne olur?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sergi()), lines=[
    ("anne", "[slowly] Sarı ile mavi *yeşil*, kırmızı ile sarı *turuncu*, kırmızı ile mavi *mor* olur!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Resim bitti! Uras ile Ada, kovaları *birlikte* topladı. Aferin size!", {"cam": "genis", "do": {0: dict(act="walk", to=.34, dur=1.4), 1: dict(act="walk", to=.66, dur=1.4),
        2: dict(exit=1, bekle=1.6), 3: dict(exit=1, bekle=2.0), 4: dict(exit=1, bekle=2.4)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=1, scenes=[0], hook="SENCE|HANGİ RENK?", cover=dict(who="ada", word="YEŞİL!", color="#2EAD4B", hero="@golet_yesil"),
  title="Sarı ile Mavi Karışınca Ne Olur? 🎨 #shorts",
  description=dict(greeting_emoji="🎨", hook="Sarı ile mavi karışınca hangi renk olur? Önce sen tahmin et!", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "renkkarıştırma"])
