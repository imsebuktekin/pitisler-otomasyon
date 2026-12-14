# 14 Aralık 2026 (pazartesi) — ÖĞRETİCİ: Kepçe Kumda Saklı Oyuncakları Buluyor (renkler + sayma + pekiştirme soruları)
# Kaynak (konu havuzu): "Kids Playing with JCB to Uncover Hidden Toys from Sand" 169M, "Ekskavatör ... Şehirdeki Süper Oyunlar" 180M.
# Hikâye ve sözler özgün. Şarkı yok. Her sahne canlandırma: kepçe kum yığınını kazar (act="dig"), oyuncak kumdan fırlar,
# sepete uçar. Kum yığını çizimi: engine/vehicles.js "@kum".
EP = dict(
  date="2026-12-14",
  title="Kepçe Kumda Saklı Oyuncakları Buluyor 🚜 Renkleri ve Sayıları Öğreniyoruz | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Kumda Ne Saklı?",
  thumbnail=dict(title="KUMDA|NE VAR?", hero="@kepce", hero_label="KAZAR!", props=["🦖", "🚙"], kids=["uras", "ada"],
                 mood=["wow", "happy"], outfit="builder", bg="park", badge="{DK} DAKİKA • 4 SORU"),
  playlists=["tasitlar", "renkler"],
  description=dict(
    greeting_emoji="🚜🏖️",
    hook="Kepçe kum havuzunu kazıyor ve saklı oyuncakları buluyor! Kırmızı top, mavi araba, sarı civciv, yeşil dinozor: renkleri ve sayıları öğreniyoruz.",
    intro="Anne, Baba İbrahim, Ada ve Uras parktaki kum havuzunda. Kepçe kazdıkça kumun içinden renkli oyuncaklar çıkıyor; her oyuncağın rengini söylüyor, sonra hep birlikte sayıyoruz!",
    bullets=[
      "🚜 Kepçe: kazar, hap hap!",
      "🔴 Kırmızı top",
      "🚙 Mavi araba",
      "🐤 Sarı civciv",
      "🦖 Yeşil dinozor",
      "🔢 Sayılar: Bulduğumuz 4 oyuncağı sayıyoruz",
      "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Kepçe önce ekranda görünür, Anne adını ve ne yaptığını tek kelimeyle söyler (kazar). Her oyuncak kumdan çıkınca önce görünür, sonra rengi söylenir ve çocuğun tekrar etmesi için beklenir. Renkler hikâyede, saymada ve sondaki pekiştirme sorularında en az üç kez tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra bir kaba pirinç ya da kum koyup içine küçük oyuncaklar saklayın; çocuğunuz bulduğu her oyuncağın rengini söylesin ve sonunda birlikte sayın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["kepçe", "renkleriöğreniyorum", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["kepçe", "kepçe çizgi film", "kepçe kumda oyuncak buluyor", "renkleri öğreniyorum", "sayıları öğreniyorum",
        "iş makineleri", "kum havuzu", "çocuklar için kepçe", "saklı oyuncaklar", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
P = "park"
ALL = ["baba", "anne", "ada", "uras"]
KIDS = ["anne", "ada", "uras"]
Y = .86     # zemin hizası
UP = .52    # oyuncak kumdan fırlayınca havada durduğu yükseklik
TOY = {"top": "🔴", "araba": "🚙", "civciv": "🐤", "dino": "🦖"}

def cast(found=(), visible=()):
    """Sıra sabit: 0 kum yığını, 1 kepçe, 2 sepet, 3 top, 4 araba, 5 civciv, 6 dinozor.
    found: sepette duran oyuncaklar (görünür, sepetin üstünde); visible: kumdan çıkmamış ama sahnede olmayan (gizli) varsayılan."""
    pos = {3: .24, 4: .29, 5: .34, 6: .39}  # sepet sırası
    base = [dict(e="@kum", x=.44, y=Y, size=300),
            dict(e="@kepce", x=.66, y=Y, size=260),
            dict(e="🧺", x=.31, y=Y + .02, size=150, hidden=True)]
    for i, k in zip(range(3, 7), ["top", "araba", "civciv", "dino"]):
        if i in found:
            base.append(dict(e=TOY[k], x=pos[i], y=Y - .1, size=100))
        else:
            base.append(dict(e=TOY[k], x=.44, y=Y - .02, size=110, hidden=True))
    if found:
        base[2]["hidden"] = False
    return base

def pop(i, bx):
    """Oyuncak kumdan fırlar ve havada döner."""
    return {i: dict(enter=1, to=.44, toy=UP, act="spin")}

def to_basket(i, bx):
    return {i: dict(act="idle", to=bx, toy=Y - .1)}

CH = []

CH.append(dict(title="Günaydın! Kum Havuzu", emoji="🏖️", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=[dict(e="@kum", x=.44, y=Y, size=300),
       dict(e="@kepce", x=1.3, y=Y, size=260, hidden=True)]), lines=[
    ("anne", "[warm] Günaydın minik dostum! Bugün parktaki kum havuzundayız.", {"pause": 2.0}),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Bakın, kocaman bir kum yığını!", {"pause": 1.8}),
    ("uras", "[excited] Bir de kepçe geliyor!", {"pause": 2.3, "do": {1: dict(enter=1, to=.66, dur=3.5)}}),
    ("anne", "Bu bir kepçe. Kepçe kazar.", {"pause": 2.0, "do": {1: dict(act="dig", say="Hap hap!")}}),
    ("anne", "[to the viewer] Sen de söyle: kepçe kazar!", {"pause": 3.0, "do": {1: dict(act="idle")}}),
    ("ada", "[whispering] Anneciğim, kumun içinde bir şeyler saklıymış!", {"pause": 1.2}),
    ("anne", "[curious] Öyle mi? Hadi kepçe, kaz bakalım!", {"pause": 1.8, "do": {1: dict(act="dig")}}),
  ]),
]))

CH.append(dict(title="Kırmızı Top", emoji="🔴", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast()), lines=[
    ("anne", "Kepçe kazıyor, kazıyor...", {"pause": 2.3, "do": {1: dict(act="dig")}}),
    ("uras", "[gasps] Bir şey çıktı!", {"pause": 2.0, "do": {1: dict(act="idle"), **pop(3, .24)}}),
    ("anne", "Bu bir top. Top kırmızı.", {"pause": 2.0, "do": {3: dict(act="happy")}}),
    ("anne", "Sen de söyle: kırmızı!", {"pause": 3.0}),
    ("baba", "[playful] Topu sepete koyalım.", {"pause": 2.3, "do": {2: dict(enter=1), **to_basket(3, .24)}}),
  ]),
]))

CH.append(dict(title="Mavi Araba", emoji="🚙", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast(found=(3,))), lines=[
    ("anne", "Kepçe yine kazıyor. Hap hap hap!", {"pause": 2.3, "do": {1: dict(act="dig", say="Hap hap!")}}),
    ("ada", "[excited] Bir araba çıktı!", {"pause": 2.0, "do": {1: dict(act="idle"), **pop(4, .29)}}),
    ("anne", "Bu bir araba. Araba mavi.", {"pause": 2.0, "do": {4: dict(act="happy", say="Vın vın!")}}),
    ("anne", "Sen de söyle: mavi!", {"pause": 3.0}),
    ("uras", "Arabayı da sepete koyuyorum!", {"pause": 2.3, "do": to_basket(4, .29)}),
  ]),
]))

CH.append(dict(title="Hangisi Kırmızı?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="🚙", label="Araba"), dict(emoji="🔴", label="Top"), dict(emoji="🐤", label="Civciv")], answer=1), lines=[
    ("anne", "[curious] Hangisi kırmızı? Araba mı, top mu, civciv mi?", {"pause": 3.3}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Top!", {"answer": True}),
    ("anne", "[proud] Bravo! Top kırmızı.", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Sarı Civciv", emoji="🐤", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast(found=(3, 4))), lines=[
    ("anne", "Kepçe daha derine kazıyor.", {"pause": 2.3, "do": {1: dict(act="dig")}}),
    ("uras", "[giggles] Cik cik! Bir civciv çıktı!", {"pause": 2.0, "do": {1: dict(act="idle"), **pop(5, .34)}}),
    ("anne", "Bu bir oyuncak civciv. Civciv sarı.", {"pause": 2.0, "do": {5: dict(act="happy", say="Cik cik!")}}),
    ("anne", "Sen de söyle: sarı!", {"pause": 3.0}),
    ("baba", "[playful] Civciv uçuyor... sepete kondu!", {"pause": 2.3, "do": to_basket(5, .34)}),
  ]),
]))

CH.append(dict(title="Yeşil Dinozor", emoji="🦖", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast(found=(3, 4, 5))), lines=[
    ("ada", "[curious] Kumda başka oyuncak var mı?", {"pause": 1.8}),
    ("anne", "Bakalım. Kepçe son kez kazıyor!", {"pause": 2.3, "do": {1: dict(act="dig", say="Hap hap!")}}),
    ("uras", "[gasps] Eyvah, bu bir dinozor!", {"pause": 2.0, "do": {1: dict(act="idle"), **pop(6, .39)}}),
    ("baba", "[laughs] Korkma, oyuncak dinozor. Rrrr!", {"pause": 1.8, "do": {6: dict(act="shake", say="Rrrr!")}}),
    ("anne", "Bu bir dinozor. Dinozor yeşil.", {"pause": 2.0, "do": {6: dict(act="happy")}}),
    ("anne", "Sen de söyle: yeşil!", {"pause": 3.0}),
    ("ada", "Dinozor da sepete!", {"pause": 2.3, "do": to_basket(6, .39)}),
  ]),
]))

CH.append(dict(title="Hadi Sayalım!", emoji="🔢", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast(found=(3, 4, 5, 6))), lines=[
    ("anne", "[warm] Sepette kaç oyuncak var? Hadi birlikte sayalım!", {"pause": 1.8}),
    ("uras", "Bir!", {"pause": 1.8, "do": {3: dict(act="jump", say="1")}}),
    ("ada", "İki!", {"pause": 1.8, "do": {3: dict(act="idle"), 4: dict(act="jump", say="2")}}),
    ("uras", "Üç!", {"pause": 1.8, "do": {4: dict(act="idle"), 5: dict(act="jump", say="3")}}),
    ("ada", "[excited] Dört!", {"pause": 1.8, "do": {5: dict(act="idle"), 6: dict(act="jump", say="4")}}),
    ("anne", "[proud] Dört oyuncak buldu kepçe! Aferin.", {"pause": 2.3, "do": {6: dict(act="idle"), 1: dict(act="happy")}}),
    ("baba", "[warm] Teşekkürler kepçe! Sen çok iyi kazıyorsun.", {"pause": 2.0, "do": {1: dict(act="dig", say="Hap hap!")}}),
  ]),
]))

CH.append(dict(title="Saklambaç: Yeniden Bul!", emoji="🙈", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family=True, actors=cast(found=(3, 4, 5, 6))), lines=[
    ("anne", "[playful] Şimdi oyuncakları yeniden kuma saklayalım. Sen de gözlerini kapat!", {"pause": 2.3,
      "do": {3: dict(to=.44, toy=Y, exit=1), 4: dict(to=.44, toy=Y, exit=1), 5: dict(to=.44, toy=Y, exit=1), 6: dict(to=.44, toy=Y, exit=1)}}),
    ("ada", "[giggles] Bir, iki, üç... Gözlerimi kapattım!", {"pause": 2.8}),
    ("anne", "Kepçe, kırmızı topu bul!", {"pause": 2.8, "do": {1: dict(act="dig", say="Hap hap!")}}),
    ("uras", "[excited] Kırmızı top burada!", {"pause": 2.3, "do": {1: dict(act="idle"), 3: dict(enter=1, x=.44, y=Y - .02, to=.36, toy=UP, act="spin")}}),
    ("anne", "Şimdi mavi arabayı bul!", {"pause": 2.8, "do": {1: dict(act="dig")}}),
    ("ada", "[excited] Mavi araba da burada!", {"pause": 2.3, "do": {1: dict(act="idle"), 4: dict(enter=1, x=.44, y=Y - .02, to=.5, toy=UP, act="spin")}}),
    ("anne", "[proud] Kepçe hepsini buldu. Yaşasın!", {"pause": 2.6, "do": {1: dict(act="dig"),
      5: dict(enter=1, x=.44, y=Y - .02, to=.42, toy=.42, act="happy"), 6: dict(enter=1, x=.44, y=Y - .02, to=.56, toy=.42, act="happy")}}),
    ("baba", "[cheerful] Kepçe kazar, biz buluruz!", {"cheer": True, "pause": 2.3, "do": {1: dict(act="happy")}}),
  ]),
]))

# PEKİŞTİRME SORULARI (kullanıcı, 2026-12-10)
CD = ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6})
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🕊️", label="Uçar"), dict(emoji="@kepce", label="Kazar")], answer=1), lines=[
    ("anne", "[excited] Şimdi sıra sende! Sana dört soru soracağım. Hazır mısın?", {"pause": 2.3}),
    ("anne", "Kepçe ne yapar? Uçar mı, kazar mı?", {"pause": 3.8}),
    CD,
    ("ada", "[excited] Kazar!", {"answer": True}),
    ("anne", "[proud] Bravo! Kepçe kazar.", {"pause": 2.0}),
  ]),
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="🟢", label="Yeşil"), dict(emoji="🔵", label="Mavi"), dict(emoji="🔴", label="Kırmızı")], answer=1), lines=[
    ("anne", "Araba ne renkti?", {"pause": 3.8}),
    CD,
    ("uras", "Mavi!", {"answer": True}),
    ("anne", "[proud] Bravo! Araba mavi.", {"pause": 2.0}),
  ]),
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="🚙", label="Araba"), dict(emoji="🐤", label="Civciv"), dict(emoji="🦖", label="Dinozor")], answer=2), lines=[
    ("anne", "[curious] Hangisi yeşil?", {"pause": 3.8}),
    CD,
    ("ada", "Dinozor!", {"answer": True}),
    ("anne", "[proud] Bravo! Dinozor yeşil.", {"pause": 2.0}),
  ]),
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[
      dict(emoji="3️⃣", label="Üç"), dict(emoji="4️⃣", label="Dört"), dict(emoji="5️⃣", label="Beş")], answer=1), lines=[
    ("anne", "[curious] Kepçe kaç oyuncak buldu?", {"pause": 3.8}),
    CD,
    ("uras", "[excited] Dört!", {"answer": True}),
    ("anne", "[proud] Bravo! Dört oyuncak.", {"pause": 2.0}),
    ("anne", "[proud] Dört soruyu da bildin. Aferin sana!", {"cheer": True, "pause": 2.3}),
  ]),
]))

FIN = cast(found=(3, 4, 5, 6))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=P, cast=ALL, show=dict(type="story", family="anne", actors=FIN), lines=[
    ("anne", "[warm] Bugün kepçe kumda saklı oyuncakları buldu.", {"pause": 2.0, "do": {1: dict(act="dig")}}),
    ("uras", "Top kırmızı!", {"pause": 2.0, "do": {1: dict(act="idle"), 3: dict(act="jump")}}),
    ("ada", "Araba mavi!", {"pause": 2.0, "do": {3: dict(act="idle"), 4: dict(act="jump")}}),
    ("uras", "Civciv sarı!", {"pause": 2.0, "do": {4: dict(act="idle"), 5: dict(act="jump")}}),
    ("ada", "Dinozor yeşil!", {"pause": 2.0, "do": {5: dict(act="idle"), 6: dict(act="jump")}}),
    ("anne", "[proud] Ve kepçe kazar!", {"pause": 2.0, "do": {6: dict(act="idle"), 1: dict(act="happy")}}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True, "pause": 1.8, "do": {3: dict(act="happy"), 4: dict(act="happy"), 5: dict(act="happy"), 6: dict(act="happy")}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=3, scenes=[0], hook="HANGİSİ|KIRMIZI?",
  cover=dict(who="ada", word="KIRMIZI!", color="#EC5C9A", pattern="heart", hero="🔴"),
  title="Hangisi Kırmızı? 🔴 Araba mı, Top mu, Civciv mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🔴❓",
    hook="Hangisi kırmızı? Araba mı, top mu, civciv mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi kırmızı? Cevabını yüksek sesle söyle!",
    bullets=["🎨 Renkleri öğreniyoruz", "❓ Minik bilmece: Hangisi kırmızı?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "renkler", "kepçe", "pitişler", "çocukvideoları", "bilmece"],
)
