# 1 Ocak 2027 (cuma) — YARATICILIK + RENK SERİSİ: Gökkuşağı Renkleri (docs/RENK_SERISI.md "1 Ocak"). En az 10 dk, en çok 4.500 kredi.
# Renksiz gökkuşağı; yedi renk yedi küçük buluşla sırayla geri gelir (@gokkusagi0 → 1 … 6 → @gokkusagi: önceki exit, yenisi aynı yerde enter, tam renk adında).
# Her buluştan sonra baştan sayılır (birikmeli). Mor, Ada'nın beresidir (mevsim.py kış kıyafeti: Ada'nın beresi mor). Mavi = @kutu_mavi (balon DEĞİL: 5 Ocak'ın konusu).
# Sıra: 0 URAS, 1 ADA, 2 BABA, 3-10 gökkuşağı hâlleri (0 renk … 7 renk), 11 güneş, 12+ bölüme özgü.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_2027-01-01.json")))
EP = dict(
  date="2027-01-01", kadro="aile", yaratici=True,
  title="Gökkuşağı Renkleri 🌈 Renkler Nereye Kayboldu? | Pitişler", arama="gökkuşağı renkleri",
  intro_title="Gökkuşağı Renkleri",
  thumbnail=dict(_KAPAK, bg="winter"),
  playlists=["yaratici", "renkler"],
  description=dict(greeting_emoji="🌈",
    hook="Yağmurdan sonra gökkuşağı çıktı ama bembeyaz! Uras ile Ada yedi rengi tek tek buluyor: kırmızı domates, turuncu havuç, sarı civciv... Peki mor nerede saklanmış?",
    intro="Anne anlatıyor; Uras ile Ada gökkuşağının yedi rengini sırayla buluyor. Her yeni renkte baştan sayıyoruz, sen de Anne'yle birlikte say! Sonunda evde kendi gökkuşağını yap.",
    bullets=["🍅 Kırmızı domates yuvarlanıp kaçıyor", "🥕 Kardan adamın turuncu havucu", "🐥 Sarı civciv saklanmış", "🐸 Yeşil kurbağa zıplıyor",
             "📦 Mavi kutudan kim çıktı?", "🌙 Gece gökyüzü lacivert", "💜 Mor nerede saklanmış?", "✂️ Sen de yap: kâğıt şeritler ve pamukla gökkuşağı",
             ],
    question="❓ Gökkuşağının en sevdiğin rengi hangisi?",
    method="Her renk küçük bir olayla bulunur ve tam adı söylendiği anda gökkuşağına döner. Her buluştan sonra renkler baştan sayılır; çocuk sırayı tekrar ederek öğrenir. Sonda evdeki güvenli malzemeyle adım adım etkinlik var.",
    parent_note="Video 2-5 yaş için hazırlandı. Yağmurdan sonra güneş çıkınca birlikte gökyüzüne bakın; evde renkli kâğıt şeritlerle gökkuşağı yapın (makası büyükler kullanır). Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "gökkuşağı", "renkler", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["gökkuşağı renkleri", "gökkuşağının renkleri", "gökkuşağı", "renkleri öğreniyorum", "renkler", "çocuklar için renkler",
        "gökkuşağı yapımı", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
GX, GY, GS, GZ = .56, .62, 1150, -3.6
def sahne(n, *ekstra, **ek):
    A = [dict(e="@uras3", x=.20, y=.82, size=520, face="right"), dict(e="@ada3", x=.38, y=.82, size=433, face="right"), dict(e="@baba3", x=1.2, y=.82, size=780, face="left", hidden=True)]
    A += [dict(e=f"@gokkusagi{i}" if i < 7 else "@gokkusagi", x=GX, y=GY, size=GS, z=GZ, hidden=(i != n)) for i in range(8)]
    A += [dict(e="@gunes", x=.12, y=.08, size=230, z=-5.5, hidden=(n < 0))]
    A += list(ekstra)
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
def renk(n, b=0.0): return {3 + n: dict(exit=1, bekle=b), 4 + n: dict(enter=1, bekle=b)}   # n renkten n+1 renge
SEV = lambda b=0: {0: dict(act="happy", hop=1, bekle=b), 1: dict(act="happy", hop=1, bekle=b + .2)}

CH.append(dict(title="Renksiz Gökkuşağı", emoji="🌈", ara="Gökkuşağı renkleri nelerdir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(-1, _3=dict(hidden=True))), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün gökkuşağının *renklerini* bulacağız!", {"cam": "genis", "gorsel_yok": "giriş; gökkuşağı birazdan yağmurdan sonra çıkacak", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[softly] Karlı bir kış sabahı, Uras ile Ada bahçede oynuyordu.", {"cam": "genis", "do": {0: dict(act="run", to=.28, dur=1.6), 1: dict(act="run", to=.48, dur=1.6, bekle=.3)}}),
    ("anne", "[gasps] Birden gökyüzü karardı ve yağmur *yağmaya* başladı!", {"cam": "genis", "yagmur": True, "do": {0: dict(act="sad"), 1: dict(act="sad")}}),
    ("anne", "[happy] Sonra yağmur dindi ve *güneş* çıktı.", {"cam": "genis", "yagmur": False, "do": {11: dict(enter=1, bekle=1.0), 0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[curious] Gökyüzünde kocaman bir *gökkuşağı* belirdi. [whispers] Ama bu ne?", {"cam": "genis", "do": {3: dict(enter=1, bekle=1.2), 0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[gasps] Gökkuşağı *bembeyazdı!* Hiç rengi yoktu.", {"cam": "genis", "do": {0: dict(act="shake"), 1: dict(act="shake")}}),
    ("ada", "[sad] Renkler nereye *gitti?*", {"cam": "yakin", "do": {1: dict(act="sad", say="Renkler nerede?")}}),
    ("uras", "[excited] Hadi, renkleri *bulalım!*", {"cam": "yakin", "do": {0: dict(act="happy", hop=1, say="Bulalım!")}}),
    ("anne", "[warmly] Gökkuşağının *yedi* rengi var. Bir rengi bulunca, o renk gökkuşağına geri döner.", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
  ]),
]))
# 12 domates
CH.append(dict(title="Kırmızı Domates", emoji="🍅", ara="Gökkuşağının ilk rengi hangisidir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(0, dict(e="@domates", x=1.15, y=.86, size=110))), lines=[
    ("anne", "[curious] İlk renk, en üstteki renk. [whispers] Sence hangi renk?", {"cam": "genis", "pause": 2.0, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[playful] O da ne? Karların üstünde bir şey *yuvarlanıyor*...", {"cam": "genis", "do": {12: dict(act="spin", to=.70, dur=2.4, bekle=.4)}}),
    ("anne", "[excited] *Kırmızı* bir domates! Yuvarlana yuvarlana kaçıyor!", {"cam": "genis", "do": {12: dict(act="spin", to=.86, dur=2.0, bekle=.6)}}),
    ("uras", "[playful] Dur domates, *dur!*", {"cam": "genis", "do": {0: dict(act="run", to=.78, dur=1.5, say="Dur domates!"), 12: dict(act="spin", to=.90, dur=1.2)}}),
    ("anne", "[happy] Uras domatesi yakaladı ve havaya *kaldırdı.*", {"cam": "genis", "do": {12: dict(tut=0, bekle=.5), 0: dict(act="cheer", bekle=.8)}}),
    ("anne", "[excited] Hop! *Kırmızı* renk gökkuşağına döndü!", {"cam": "genis", "pause": 5.0, "do": {**renk(0, 1.0), **SEV(1.1)}}),
  ]),
]))
# 12 kardan adam, 13 havuç
CH.append(dict(title="Turuncu Havuç", emoji="🥕", ara="Kırmızıdan sonra hangi renk gelir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(1, dict(e="@kardan_adam", x=.76, y=.82, size=640), dict(e="@havuc", x=.64, y=.88, size=90), _0=dict(x=.22), _1=dict(x=.34))), lines=[
    ("anne", "[curious] Sırada hangi renk var?", {"cam": "genis", "pause": 2.0, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[playful] Bahçede kocaman bir kardan adam vardı. Burnu *turuncu* bir havuçtu.", {"cam": "genis", "do": {1: dict(act="walk", to=.52, dur=1.4)}}),
    ("anne", "[happy] Kardan adamın yanında da yedek bir *havuç* duruyordu.", {"cam": "genis", "do": {13: dict(act="idle")}}),
    ("ada", "[softly] Havucunu *ödünç* verir misin?", {"cam": "yakin", "do": {1: dict(act="talk", say="Ödünç verir misin?")}}),
    ("anne", "[warmly] Kardan adam gülümsedi. Al! dedi kardan adam.", {"cam": "genis", "do": {1: dict(act="walk", to=.58, dur=.8), 13: dict(tut=1, bekle=1.0)}}),
    ("anne", "[excited] Hop! *Turuncu* renk de gökkuşağına döndü!", {"cam": "genis", "pause": 5.0, "do": {**renk(1, 1.0), **SEV(1.1)}}),
    ("anne", "[slowly] Kırmızı... *turuncu!*", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
  ]),
]))
# 12 çam ağacı, 13 civciv (ağacın arkasında)
CH.append(dict(title="Sarı Civciv Saklanmış", emoji="🐥", ara="Turuncudan sonra hangi renk gelir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(2, dict(e="@cam_agaci", x=.76, y=.80, size=560), dict(e="@civciv", x=.76, y=.76, size=120, face="left", hidden=True))), lines=[
    ("anne", "[curious] Sırada hangi renk var?", {"cam": "genis", "pause": 2.0, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[whispers] Ağacın arkasından bir ses geliyor. [playful] Cik cik!", {"cam": "genis", "gorsel_yok": "civciv ağacın arkasında saklı", "do": {12: dict(act="shake", bekle=1.6), 0: dict(act="idle", face="right")}}),
    ("uras", "[curious] Kim var orada?", {"cam": "genis", "do": {0: dict(act="walk", to=.50, dur=1.2, say="Kim var orada?")}}),
    ("anne", "[excited] *Sarı* bir civciv! Saklambaç oynuyormuş!", {"cam": "genis", "do": {13: dict(enter=1, act="walk", to=.64, toy=.86, dur=1.0, bekle=.3)}}),
    ("anne", "[excited] Hop! *Sarı* renk de döndü!", {"cam": "genis", "pause": 5.0, "do": {13: dict(act="happy", hop=1, to=.46, dur=1.2), **renk(2, .6), **SEV(.7)}}),
    ("anne", "[slowly] Kırmızı, turuncu, *sarı!*", {"cam": "genis", "do": {13: dict(act="happy", hop=1)}}),
  ]),
]))
# 12 kurbağa
CH.append(dict(title="Yeşil Kurbağa", emoji="🐸", ara="Sarıdan sonra hangi renk gelir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(3, dict(e="@kurbaga", x=1.15, y=.86, size=150, face="left"))), lines=[
    ("anne", "[curious] Sırada hangi renk var?", {"cam": "genis", "pause": 2.0, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[playful] Vrak vrak! Biri *zıplıyor.*", {"cam": "genis", "do": {12: dict(act="jump", hop=1, to=.88, dur=1.6, bekle=.5)}}),
    ("anne", "[excited] *Yeşil* bir kurbağa! Zıplaya zıplaya geliyor!", {"cam": "genis", "do": {12: dict(act="jump", hop=1, to=.70, dur=1.8, bekle=.5)}}),
    ("ada", "[happy] Merhaba *kurbağa!*", {"cam": "yakin", "do": {1: dict(act="talk", say="Merhaba kurbağa!")}}),
    ("anne", "[excited] Hop! *Yeşil* renk döndü!", {"cam": "genis", "pause": 5.0, "do": {12: dict(act="jump", hop=1, to=.56, dur=1.4), **renk(3, .6), **SEV(.7)}}),
    ("anne", "[slowly] Kırmızı, turuncu, sarı, *yeşil!*", {"cam": "genis", "do": {12: dict(act="happy")}}),
  ]),
]))
# 12 mavi kutu, 13 kedi
CH.append(dict(title="Mavi Kutu", emoji="📦", ara="Yeşilden sonra hangi renk gelir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(4, dict(e="@kutu_mavi", x=.70, y=.84, size=200), dict(e="@kedi", x=.74, y=.79, size=200, face="left", hidden=True))), lines=[
    ("anne", "[curious] Sırada hangi renk var?", {"cam": "genis", "pause": 2.0, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[whispers] Bahçede *mavi* bir kutu var. İçinden tık tık diye ses geliyor.", {"cam": "genis", "do": {12: dict(act="shake", bekle=2.2)}}),
    ("uras", "[curious] Tık tık... *Kim* var?", {"cam": "genis", "do": {0: dict(act="walk", to=.52, dur=1.2, say="Kim var?")}}),
    ("anne", "[gasps] Kutunun arkasından bir *kedi* çıktı! Miyav!", {"cam": "genis", "do": {13: dict(enter=1, act="walk", to=.84, toy=.86, dur=1.0, bekle=1.0)}}),
    ("anne", "[excited] Hop! *Mavi* renk de döndü!", {"cam": "genis", "pause": 5.0, "do": {13: dict(act="happy"), **renk(4, .6), **SEV(.7)}}),
    ("anne", "[slowly] Kırmızı, turuncu, sarı, yeşil, *mavi!*", {"cam": "genis", "do": {13: dict(act="happy")}}),
  ]),
]))
CH.append(dict(title="Lacivert Gece", emoji="🌙", ara="Gece gökyüzü ne renk olur?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(5)), lines=[
    ("anne", "[curious] Sırada zor bir renk var: *lacivert*, yani koyu mavi.", {"cam": "genis", "do": {2: dict(enter=1, act="walk", to=.74, dur=2.2), 0: dict(act="idle"), 1: dict(act="idle")}}),
    ("baba", "[warmly] Gökyüzü gece ne renk olur, *biliyor* musunuz?", {"cam": "genis", "pause": 1.5, "do": {2: dict(act="talk", say="Gece ne renk?")}}),
  ]),
  dict(bg="winter@gece", show=dict(type="story", actors=sahne(5, _2=dict(x=.74, hidden=False), _8=dict(hidden=True), _11=dict(hidden=True))), lines=[
    ("anne", "[whispers] Gece oldu. Gökyüzü koyu mavi, yani *lacivert!*", {"cam": "genis", "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("ada", "[excited] Gökyüzü *lacivert* oldu!", {"cam": "yakin", "do": {1: dict(act="happy", hop=1, say="Lacivert!")}}),
  ]),
  dict(bg="winter", show=dict(type="story", actors=sahne(5, _2=dict(x=.74, hidden=False))), lines=[
    ("anne", "[excited] Hop! *Lacivert* renk de döndü!", {"cam": "genis", "pause": 5.0, "do": {**renk(5, .6), **SEV(.7), 2: dict(act="happy", bekle=.7)}}),
    ("anne", "[happy] Sabah oldu. [slowly] Kırmızı, turuncu, sarı, yeşil, mavi, *lacivert!*", {"cam": "genis", "do": {2: dict(act="walk", to=1.25, dur=2.6, bekle=.8)}}),
  ]),
]))
# 12 kutu, 13 çam
CH.append(dict(title="Mor Nerede?", emoji="💜", ara="Gökkuşağının son rengi hangisidir?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(6, dict(e="@kutu_mavi", x=.84, y=.84, size=200), dict(e="@cam_agaci", x=.70, y=.78, size=560), _0=dict(x=.24), _1=dict(x=.42))), lines=[
    ("anne", "[curious] Bir renk kaldı: *mor*. [whispers] Mor nerede?", {"cam": "genis", "pause": 1.5, "do": {0: dict(act="idle"), 1: dict(act="idle")}}),
    ("anne", "[playful] Ağacın altına baktılar... [sad] *yok!*", {"cam": "genis", "do": {0: dict(act="walk", to=.60, dur=1.4), 1: dict(act="walk", to=.52, dur=1.4), 13: dict(act="shake", bekle=1.5)}}),
    ("anne", "[playful] Kutunun içine baktılar... [sad] *yok!*", {"cam": "genis", "do": {0: dict(act="walk", to=.76, dur=1.2), 1: dict(act="walk", to=.64, dur=1.2), 12: dict(act="shake", bekle=1.3)}}),
    ("ada", "[sad] Mor hiçbir yerde *yok!*", {"cam": "genis", "do": {1: dict(act="sad", say="Mor yok!")}}),
    ("uras", "[laughs] Ada! Mor senin *başında!*", {"cam": "genis", "do": {0: dict(act="happy", face="left", say="Başında!")}}),
    ("anne", "[gasps] Ada'nın beresi *mordu!* [laughs] Herkes güldü.", {"cam": "yakin", "do": {1: dict(act="happy", hop=1, bekle=1.2), 0: dict(act="happy", bekle=1.4)}}),
    ("anne", "[excited] Hop! *Mor* renk de döndü!", {"cam": "genis", "pause": 5.0, "do": {1: dict(act="wave"), **renk(6, .6), 0: dict(act="happy", hop=1, bekle=.8)}}),
  ]),
]))
CH.append(dict(title="Yedi Renk Tamam!", emoji="✨", ara="Gökkuşağı ne zaman çıkar?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=sahne(7, _0=dict(x=.28), _1=dict(x=.46), _2=dict(x=.68, hidden=False))), lines=[
    ("anne", "[excited] Gökkuşağı *rengârenk* oldu!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy")}}),
    ("anne", "[slowly] Kırmızı... turuncu... sarı... yeşil... mavi... lacivert... *mor!*", {"cam": "genis", "pause": 1.0, "do": {0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle")}}),
    ("anne", "[warmly] Gökkuşağı, güneş ışığı yağmur damlalarından geçince *görünür*.", {"cam": "genis", "do": {11: dict(act="spin")}}),
    ("anne", "[excited] Herkes *zıpladı!*", {"cam": "genis", "pause": 5.0, "do": {i: dict(act="jump", hop=1, bekle=.3 * i) for i in range(3)}}),
  ]),
]))
def gecit():   # renk avı: bulunan her şey sırayla sahneden geçer; izleyen evde aynı renkte bir şey arar
    return sahne(7, dict(e="@domates", x=1.15, y=.88, size=110), dict(e="@havuc", x=1.15, y=.88, size=90), dict(e="@civciv", x=1.15, y=.86, size=120, face="left"),
                 dict(e="@kurbaga", x=1.15, y=.86, size=150, face="left"), dict(e="@kutu_mavi", x=1.2, y=.86, size=180), dict(e="@kedi", x=1.2, y=.86, size=200, face="left"), _0=dict(x=.20), _1=dict(x=.31))
# 12 domates, 13 havuç, 14 civciv, 15 kurbağa, 16 mavi kutu, 17 kedi
ARA = {"pause": 5.0}
# Sen de Yap (evde): 0 URAS şerit demetiyle, 1 ADA pamukla, 2 BABA yardım eder; 12-18 kâğıt gökkuşağı (serit_gok1..7, bulutsuz), 19 şerit demeti (Uras'ın elinde), 20 pamuk (Ada'nın elinde), 21-22 iki uçtaki pamuk bulut
def yap():
    A = [dict(e="@uras3", x=.26, y=.84, size=520, face="right"), dict(e="@ada3", x=.72, y=.84, size=433, face="left"), dict(e="@baba3", x=.88, y=.82, size=780, face="left")]
    A += [dict(e="@gokkusagi", x=.5, y=.5, size=10, hidden=True) for _ in range(9)]   # 3-11: yer tutucu (numaralar bölümler arasında aynı kalsın)
    A += [dict(e=f"@serit_gok{i}", x=.50, y=.88, size=330, hidden=True) for i in range(1, 8)]   # 12-18
    A += [dict(e="@seritler", size=110, tut=0, tut_yuk=.28), dict(e="@pamuk", size=70, tut=1, tut_yuk=.30)]   # 19-20
    A += [dict(e="@pamuk", x=.405, y=.92, size=130, hidden=True), dict(e="@pamuk", x=.595, y=.92, size=130, hidden=True)]   # 21-22
    return A
def kucuk(a, b, t=0.0): return {11 + a: dict(exit=1, bekle=t), 11 + b: dict(enter=1, bekle=t)} if a else {11 + b: dict(enter=1, bekle=t)}
GIT_U = lambda t=0: dict(act="walk", to=.40, dur=.9, bekle=t)
GIT_A = lambda t=0: dict(act="walk", to=.60, dur=.9, bekle=t)
CH.append(dict(title="Sen de Yap!", emoji="✂️", ara="Evde gökkuşağı nasıl yapılır?", scenes=[
  dict(bg="home", show=dict(type="story", actors=yap()), lines=[
    ("anne", "[excited] Şimdi sıra *sende!* Kendi gökkuşağını yap.", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[warmly] Renkli kâğıt şeritler ve biraz pamuk hazırla. Bir büyüğün de sana yardım etsin.", {"cam": "genis", "do": {0: dict(act="cheer", bekle=.6), 1: dict(act="cheer", bekle=2.0), 2: dict(act="wave", bekle=3.4)}}),
    ("anne", "[slowly] Önce *kırmızı* şeridi yapıştır.", {"cam": "genis", "pause": 5.0, "do": {0: GIT_U(.3), **kucuk(0, 1, 1.4), 1: dict(act="happy", hop=1, bekle=2.6)}}),
    ("anne", "[slowly] Altına *turuncu* şeridi.", {"cam": "genis", "pause": 5.0, "do": {0: dict(act="walk", to=.30, dur=.8, bekle=1.6), **kucuk(1, 2, .8), 1: dict(act="happy", hop=1, bekle=2.4)}}),
    ("anne", "[slowly] Sonra *sarı*, sonra *yeşil.*", {"cam": "genis", "pause": 5.0, "do": {1: GIT_A(.1), 19: dict(tut=1, bekle=.1), 20: dict(tut=0, bekle=.1), **kucuk(2, 3, 1.0), **kucuk(3, 4, 2.0), 0: dict(act="happy", hop=1, bekle=2.8)}}),
    ("anne", "[slowly] Sonra mavi, lacivert ve *mor*.", {"cam": "genis", "pause": 5.0, "do": {1: dict(act="walk", to=.70, dur=.8, bekle=3.2), 19: dict(tut=0, bekle=3.0), 20: dict(tut=1, bekle=3.0), 0: GIT_U(.2), **kucuk(4, 5, 1.0), **kucuk(5, 6, 1.8), **kucuk(6, 7, 2.6)}}),
    ("anne", "[playful] İki uca *pamuk* yapıştır. Bulut oldu!", {"cam": "genis", "pause": 4.0, "do": {1: dict(act="walk", to=.64, dur=.8), 20: dict(exit=1, bekle=1.1), 21: dict(enter=1, bekle=1.2), 22: dict(enter=1, bekle=1.9), 0: dict(act="walk", to=.30, dur=.8), 2: dict(act="happy", bekle=2.4)}}),
    ("anne", "[excited] İşte gökkuşağın! *Aferin!*", {"cam": "genis", "do": {0: dict(act="jump", hop=1), 1: dict(act="jump", hop=1, bekle=.3), 2: dict(act="happy", bekle=.5)}}),
    ("anne", "[warmly] Senin üstünde bu renklerden biri var mı? *Göster!*", {"cam": "genis", "pause": 3.0, "do": {0: dict(act="wave"), 1: dict(act="wave", bekle=.4)}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6})
def kart(opts, ans, lines, konu=None):   # soru kartı: karlı arka plan (kar yağışı kartı canlı tutar)
    return dict(bg="winter", cast=[], show=dict(type="choice", options=opts, answer=ans, **({"konu": konu} if konu else {})), lines=lines)
def bahce(lines): return dict(bg="winter", show=dict(type="story", actors=sahne(7, _0=dict(x=.30), _1=dict(x=.50))), lines=lines)
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Gökkuşağının yedi rengi nelerdir?", scenes=[
  bahce([
    ("anne", "[warmly] Yedi renk: kırmızı, turuncu, sarı, yeşil, mavi, lacivert, *mor!*", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Hoşça kalın *çocuklar!*", {"cam": "genis", "do": {0: dict(act="wave"), 1: dict(act="wave", bekle=.3)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=7, scenes=[0], hook="MOR|NEREDE?", title="Mor Renk Nerede Saklandı? 🌈 Gökkuşağı Renkleri #shorts",
  description=dict(greeting_emoji="🌈", hook="Gökkuşağının son rengi mor kayıp! Peki mor nerede saklanmış?", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "gökkuşağı", "renkler"])
