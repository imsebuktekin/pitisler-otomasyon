# 17 Aralık 2026 (perşembe) — ÖĞRETİCİ: Otobüs Duraktan Durağa: Kim Biniyor, Kim İniyor? (sayma + sırayla binme + 4 soru)
# Kaynak (konu havuzu): "Otobüsün Tekerleği" 463M, "Bak Otobüs Geliyor" 152M. Hikâye ve sözler özgün, şarkı yok.
# Canlandırma: yüzlü otobüs (engine/vehicles.js "@otobus") duraklara yanaşır; hayvan yolcular kapıya yürüyüp biner (exit),
# inenler kapıdan çıkar (enter). Kavramlar: otobüs taşır, biner/iner, sayma 1-4, sırayla bineriz.
EP = dict(
  date="2026-12-17",
  title="Otobüs Geldi! Kim Biniyor, Kim İniyor? 🚌 Sayıları Öğreniyoruz | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Otobüs Geldi!",
  thumbnail=dict(style="dev", title="KİM BİNİYOR?", hero="@otobus", props=["@kedi", "@tavsan"], bg="road",
                 badge="{DK} DAKİKA • 4 SORU"),
  playlists=["tasitlar", "sayilar"],
  description=dict(
    greeting_emoji="🚌🚏",
    hook="Otobüs durakta! Kedi, köpek ve tavşan sırayla biniyor, ayı ve fare de yetişiyor. Kim biniyor, kim iniyor? Birlikte sayıyoruz!",
    intro="Anne, Baba İbrahim, Ada ve Uras otobüs durağında. Sarı otobüs duraktan durağa gidiyor; yolcuları sayıyor, sırayla binmeyi öğreniyoruz!",
    bullets=[
      "🚌 Otobüs: yolcu taşır!",
      "🚏 Durak: otobüs durakta durur",
      "🐱🐶🐰 Sırayla biniyoruz: bir, iki, üç!",
      "🐻🐭 Kim iniyor, kim biniyor? Yolcuları sayıyoruz",
      "🏃 Koşarak binmeyiz, durağa erken geliriz",
      "🙏 Şoföre teşekkür ederiz",
      "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Otobüs önce ekranda görünür, sonra Anne adını ve ne yaptığını tek kelimeyle söyler (taşır). Yolcular tek tek biner ve iner; her seferinde birlikte sayılır, çocuğa saymak için zaman bırakılır. Sırayla binme kuralı hikâyede gösterilir, sonda pekiştirme sorularıyla tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra sandalyeleri dizip evde otobüs oyunu oynayın: oyuncaklar sırayla binsin, her durakta kaç yolcu olduğunu birlikte sayın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["otobüs", "sayılarıöğreniyorum", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["otobüs", "otobüs çizgi film", "otobüsün tekerleği", "bak otobüs geliyor", "sayıları öğreniyorum", "taşıtlar",
        "çocuklar için otobüs", "sırayla binmek", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
R, P = "road", "park"
ALL = ["baba", "anne", "ada", "uras"]
KIDS = ["anne", "ada", "uras"]
Y = .86
BX = .6          # otobüsün durakta durduğu yer (kapı ≈ BX)
WAIT = [.24, .31, .38]

def bus(x=BX, hidden=False):
    return dict(e="@otobus", x=x, y=Y, size=300, hidden=hidden)
def board(i):           # yolcu kapıya yürür ve biner
    return {i: dict(act="walk", to=BX, exit=1)}
def alight(i, to):      # yolcu kapıdan iner
    return {i: dict(enter=1, x=BX, act="walk", to=to)}

CH = []

CH.append(dict(title="Günaydın! Otobüs Durağı", emoji="🚏", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[dict(e="🚏", x=.4, y=.78, size=170), bus(-.3, True)]), lines=[
    ("anne", "[warm] Günaydın minik dostum! Bugün otobüs durağındayız.", {"pause": 1.2}),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Dinleyin, bir korna sesi!", {"sfx": "horn", "pause": 1.0}),
    ("uras", "[excited] Otobüs geliyor!", {"pause": 1.5, "do": {1: dict(enter=1, to=BX, dur=3.5)}}),
    ("anne", "Bu bir otobüs. Otobüs taşır.", {"pause": 1.2, "do": {1: dict(act="happy", say="Düt düt!")}}),
    ("anne", "[to the viewer] Sen de söyle: otobüs!", {"pause": 2.2, "do": {1: dict(act="idle")}}),
    ("ada", "[curious] Otobüs neyi taşır, anneciğim?", {"pause": 0.8}),
    ("anne", "[warm] Yolcuları taşır. Hadi bakalım, bugün kimler binecek?", {"pause": 1.2}),
  ]),
]))

CH.append(dict(title="İlk Durak: Kim Biniyor?", emoji="🐱", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[bus(), dict(e="🚏", x=.4, y=.78, size=170),
       dict(e="@kedi", x=WAIT[0], y=Y + .02, size=130), dict(e="@kopek", x=WAIT[1], y=Y + .02, size=140), dict(e="@tavsan", x=WAIT[2], y=Y + .02, size=130)]), lines=[
    ("anne", "Durakta kimler bekliyor? Kedi, köpek ve tavşan.", {"pause": 1.2, "do": {2: dict(act="wave"), 3: dict(act="wave"), 4: dict(act="wave")}}),
    ("anne", "Sırayla biniyorlar. Önce kedi.", {"pause": 1.5, "do": board(2)}),
    ("uras", "Bir!", {"pause": 0.8, "do": {0: dict(act="happy")}}),
    ("anne", "Sonra köpek.", {"pause": 1.5, "do": {0: dict(act="idle"), **board(3)}}),
    ("ada", "İki!", {"pause": 0.8, "do": {0: dict(act="happy")}}),
    ("anne", "En son tavşan.", {"pause": 1.5, "do": {0: dict(act="idle"), **board(4)}}),
    ("uras", "[excited] Üç!", {"pause": 0.8, "do": {0: dict(act="happy")}}),
    ("anne", "[proud] Üç yolcu bindi! Kimse itişmedi, sırayla bindiler.", {"pause": 1.5}),
    ("anne", "[to the viewer] Sen de söyle: sırayla bineriz!", {"pause": 2.2, "do": {0: dict(act="idle")}}),
    ("baba", "[cheerful] Kapılar kapanıyor. Hadi otobüs!", {"pause": 1.0, "do": {0: dict(to=1.4, dur=3.5)}}),
  ]),
]))

CH.append(dict(title="Hangisi Yolcu Taşır?", emoji="❓", scenes=[
  dict(bg=R, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="@kepce", label="Kepçe"), dict(emoji="@otobus", label="Otobüs"), dict(emoji="@vinc", label="Vinç")], answer=1), lines=[
    ("anne", "[curious] Hangisi yolcu taşır? Kepçe mi, otobüs mü, vinç mi?", {"pause": 2.5}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Otobüs!", {"answer": True}),
    ("anne", "[proud] Bravo! Otobüs yolcu taşır.", {"pause": 1.2}),
  ]),
]))

CH.append(dict(title="İkinci Durak: Kim İniyor?", emoji="🐶", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[bus(-.3, True), dict(e="🚏", x=.4, y=.78, size=170),
       dict(e="@kopek", x=BX, y=Y + .02, size=140, hidden=True), dict(e="@ayi", x=.3, y=Y + .01, size=160)]), lines=[
    ("anne", "Otobüs ikinci durağa geldi.", {"pause": 1.5, "do": {0: dict(enter=1, to=BX, dur=3.0)}}),
    ("anne", "Köpek burada iniyor. Hoşça kal köpek!", {"pause": 1.5, "do": alight(2, .2)}),
    ("uras", "[giggles] Hav hav! Hoşça kal!", {"pause": 0.8, "do": {2: dict(act="wave", say="Hav hav!")}}),
    ("anne", "[curious] Otobüste kaç yolcu kaldı? Kedi ve tavşan.", {"pause": 2.0}),
    ("ada", "İki!", {"pause": 0.8, "do": {0: dict(act="happy")}}),
    ("anne", "Durakta kocaman bir ayı bekliyor. Ayı da biniyor.", {"pause": 1.5, "do": {0: dict(act="idle"), **board(3)}}),
    ("anne", "[curious] Şimdi otobüste kaç yolcu var?", {"pause": 2.0}),
    ("uras", "[excited] Üç!", {"pause": 0.8, "do": {0: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Eyvah! Fare Koşuyor", emoji="🐭", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[bus(), dict(e="🚏", x=.4, y=.78, size=170),
       dict(e="@fare", x=-.05, y=Y + .03, size=100, hidden=True)]), lines=[
    ("baba", "[cheerful] Kapılar kapanıyor...", {"pause": 0.8, "do": {0: dict(act="idle", to=BX + .04)}}),
    ("ada", "[gasps] Dur otobüs! Bak, minik fare koşuyor!", {"pause": 1.0, "do": {2: dict(enter=1, act="run", to=.36, say="Bekle!")}}),
    ("anne", "Otobüs fareyi gördü ve bekledi.", {"pause": 1.2, "do": {0: dict(act="happy", say="Düt düt!")}}),
    ("anne", "[warm] Fare soluk soluğa bindi.", {"pause": 1.2, "do": {2: dict(act="walk", to=BX + .04, exit=1)}}),
    ("anne", "[warm] Otobüse koşarak binmeyiz. Durağa erken geliriz, otobüsü sırayla bekleriz.", {"pause": 1.5}),
    ("anne", "[to the viewer] Sen de söyle: durağa erken geliriz!", {"pause": 2.2}),
    ("uras", "[excited] Şimdi otobüste dört yolcu var!", {"pause": 1.0, "do": {0: dict(act="happy", to=1.4, dur=3.5)}}),
  ]),
]))

CH.append(dict(title="Son Durak: Park", emoji="🌳", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=[bus(-.3, True),
       dict(e="@kedi", x=BX, y=Y + .02, size=130, hidden=True), dict(e="@tavsan", x=BX, y=Y + .02, size=130, hidden=True),
       dict(e="@ayi", x=BX, y=Y + .01, size=160, hidden=True), dict(e="@fare", x=BX, y=Y + .03, size=100, hidden=True)]), lines=[
    ("anne", "[warm] Otobüs son durağa, parka geldi.", {"pause": 1.5, "do": {0: dict(enter=1, to=BX, dur=3.0)}}),
    ("anne", "Herkes sırayla iniyor. Bir, iki, üç, dört!", {"pause": 2.5, "do": {**alight(1, .22), **alight(2, .3), **alight(3, .38), **alight(4, .46)}}),
    ("ada", "[sweetly] Teşekkürler şoför amca!", {"pause": 1.0, "do": {1: dict(act="wave"), 2: dict(act="wave"), 3: dict(act="wave"), 4: dict(act="wave")}}),
    ("anne", "[proud] Bravo! Otobüsten inince teşekkür ederiz.", {"pause": 1.2, "do": {0: dict(act="happy", say="Rica ederim!")}}),
    ("baba", "[warm] Hadi şimdi hep birlikte parkta oynayalım!", {"pause": 1.0, "do": {1: dict(act="jump"), 2: dict(act="jump"), 3: dict(act="happy"), 4: dict(act="jump")}}),
  ]),
]))

# PEKİŞTİRME SORULARI (kullanıcı, 2026-12-10)
CD = ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6})
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", scenes=[
  dict(bg=R, cast=KIDS, show=dict(type="choice", options=[dict(emoji="@kepce", label="Kazar"), dict(emoji="@otobus", label="Taşır")], answer=1), lines=[
    ("anne", "[excited] Şimdi sıra sende! Sana dört soru soracağım. Hazır mısın?", {"pause": 1.5}),
    ("anne", "Otobüs ne yapar? Kazar mı, taşır mı?", {"pause": 3.0}),
    CD,
    ("uras", "[excited] Taşır!", {"answer": True}),
    ("anne", "[proud] Bravo! Otobüs taşır.", {"pause": 1.2}),
  ]),
  dict(bg=R, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="2️⃣", label="İki"), dict(emoji="3️⃣", label="Üç"), dict(emoji="4️⃣", label="Dört")], answer=1), lines=[
    ("anne", "[curious] İlk durakta kaç yolcu bindi?", {"pause": 3.0}),
    CD,
    ("ada", "Üç!", {"answer": True}),
    ("anne", "[proud] Bravo! Kedi, köpek ve tavşan. Üç yolcu.", {"pause": 1.2}),
  ]),
  dict(bg=R, cast=KIDS, show=dict(type="choice", options=[dict(emoji="😠", label="İtişerek"), dict(emoji="🙂", label="Sırayla")], answer=1), lines=[
    ("anne", "[curious] Otobüse nasıl bineriz? İtişerek mi, sırayla mı?", {"pause": 3.0}),
    CD,
    ("uras", "Sırayla!", {"answer": True}),
    ("anne", "[proud] Bravo! Sırayla bineriz.", {"pause": 1.2}),
  ]),
  dict(bg=R, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="@kopek", label="Köpek"), dict(emoji="@kedi", label="Kedi"), dict(emoji="@tavsan", label="Tavşan")], answer=0), lines=[
    ("anne", "[curious] İkinci durakta kim indi?", {"pause": 3.0}),
    CD,
    ("ada", "[excited] Köpek!", {"answer": True}),
    ("anne", "[proud] Bravo! Köpek indi.", {"pause": 1.2}),
    ("anne", "[proud] Dört soruyu da bildin. Aferin sana!", {"cheer": True, "pause": 1.5}),
  ]),
]))

FIN = [bus(.3), dict(e="@kedi", x=.55, y=Y + .02, size=120), dict(e="@kopek", x=.64, y=Y + .02, size=130),
       dict(e="@tavsan", x=.73, y=Y + .02, size=120), dict(e="@ayi", x=.83, y=Y + .01, size=150)]
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family="anne", actors=FIN), lines=[
    ("anne", "[warm] Bugün otobüsle duraktan durağa gittik.", {"pause": 1.2, "do": {0: dict(act="happy")}}),
    ("uras", "Otobüs taşır!", {"pause": 1.2, "do": {0: dict(act="idle"), 1: dict(act="jump")}}),
    ("ada", "Sırayla bineriz!", {"pause": 1.2, "do": {1: dict(act="idle"), 2: dict(act="jump")}}),
    ("uras", "Durağa erken geliriz!", {"pause": 1.2, "do": {2: dict(act="idle"), 3: dict(act="jump")}}),
    ("anne", "[proud] Ve inerken teşekkür ederiz!", {"pause": 1.2, "do": {3: dict(act="idle"), 4: dict(act="happy")}}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True, "pause": 1.0, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy"), 3: dict(act="happy")}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=2, scenes=[0], hook="HANGİSİ|YOLCU TAŞIR?",
  cover=dict(who="ada", word="DÜT DÜT!", color="#F7941D", pattern="star", hero="@otobus"),
  title="Hangisi Yolcu Taşır? 🚌 Kepçe mi, Otobüs mü, Vinç mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🚌❓",
    hook="Hangisi yolcu taşır? Kepçe mi, otobüs mü, vinç mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi yolcu taşır? Cevabını yüksek sesle söyle!",
    bullets=["🚌 Taşıtları tanıyoruz", "❓ Minik bilmece: Hangisi yolcu taşır?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "otobüs", "taşıtlar", "pitişler", "çocukvideoları", "bilmece"],
)
