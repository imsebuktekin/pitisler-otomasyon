# 11 Aralık 2026 (cuma) — MASAL GÜNÜ: Tilki ile Üzümler (Ezop masalı; olay örgüsü herkesin, metin bize ait)
# Yumuşatılmış ders (konu havuzu): tilki önce "ekşidir" deyip vazgeçer, sincap ve baykuş sayesinde yeniden dener,
# yardım ister, üzümün tatlı olduğunu görür ve paylaşır. Kredi modu: tasarruf (Anne eleven_flash_v2_5).
# Sahnedeki sıra her masal sahnesinde aynı: 0 asma ağacı, 1 ÜZÜM, 2 TİLKİ, 3 SİNCAP, 4 BAYKUŞ, 5 kütük, 6 çam.
EP = dict(
  date="2026-12-11",
  masal=True,
  title="Tilki ile Üzümler Masalı 🦊🍇 | Yetişemeyince Ekşi mi Denir? | Pitişler ile Masal Zamanı",
  intro_title="Tilki ile Üzümler Masalı",
  # Kapak: masalın doruk anı — tilki zıplıyor, mor üzümler en yüksek dalda
  thumbnail=dict(style="masal", title="TİLKİ İLE|ÜZÜMLER", bg="park", badge="{DK} DAKİKA • MASAL", outfit="none", glow_x=.62,
                 scene=[dict(e="🌳", x=.62, y=.44, size=560), dict(e="🍇", x=.7, y=.2, size=200, act="love"),
                        dict(e="@tilki", x=.56, y=.66, size=520, act="think"), dict(e="@sincap", x=.88, y=.5, size=220, act="happy"),
                        dict(e="@baykus", x=.36, y=.24, size=170, act="cheer")]),
  playlists=["masallar", "hayvanlar"],
  description=dict(
    greeting_emoji="🦊🍇",
    hook="Tilki mor üzümlere yetişemeyince 'Zaten ekşidir!' dedi. Sonra ne oldu? Anne'nin anlattığı, kahramanlarla canlandırılan bir masal.",
    intro="Anne bugün sana Tilki ile Üzümler masalını anlatıyor. Acıkan tilki yüksekteki üzümlere zıplıyor, yetişemeyince küsüyor; sincap ve baykuş ona yeniden denemeyi öğretiyor!",
    bullets=[
      "🦊 Meraklı tilki acıkıyor",
      "🍇 Asmanın en yüksek dalında mor üzümler",
      "🐾 Hop, hop, hop! Tilki zıplıyor ama yetişemiyor",
      "😝 'Zaten ekşidir!' diyen tilki",
      "🦉 Bilge baykuş: Yeniden deneyelim, yardım isteyelim",
      "🐿️ Sincap yardım ediyor, üç arkadaş üzümleri paylaşıyor",
      "⭐ Masalın dersi: Yetişemediğimize ekşi demeyiz, yeniden deneriz!",
    ],
    question="❓ Masalın ortasında sana soruyoruz: Tilki ne yapacak? Üzümler ekşi mi, tatlı mı?",
    method="Masalı Anne sakin ve akıcı bir dille anlatır; kahramanlar anlatılan her cümleyi canlandırır. Masalın sonunda ders tekrar edilir, çocuğun da söylemesi için beklenir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra çocuğunuzla zorlandığı bir şeyi (ayakkabı bağlamak, yapboz) birlikte yeniden deneyin ve 'yardım eder misin?' demenin de güzel olduğunu konuşun. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["masal", "çocukmasalları", "tilkileüzümler", "pitişler", "masaldinle", "okulöncesi", "ezopmasalları"],
  tags=["tilki ile üzümler", "tilki ile üzümler masalı", "çocuk masalları", "masal dinle", "masal", "uyku masalı",
        "hayvan masalları", "ezop masalları", "okul öncesi masal", "2-5 yaş", "pitişler"],
)

P = "park"
KIDS = ["anne", "ada", "uras"]
GY = .3   # üzümün asmadaki yüksekliği

def cast(**over):
    """Masal sahnelerinin oyuncuları (sıra sabit). over: a<sıra> -> alan değişiklikleri."""
    base = [dict(e="🌳", x=.56, y=.44, size=440, hidden=True),     # 0 asma ağacı
            dict(e="🍇", x=.6, y=GY, size=110, hidden=True),       # 1 üzüm salkımı (en yüksek dal)
            dict(e="@tilki", x=.2, y=.74, size=240, hidden=True),  # 2 tilki
            dict(e="@sincap", x=.86, y=.8, size=150, hidden=True), # 3 sincap
            dict(e="@baykus", x=.82, y=.22, size=150, hidden=True),# 4 baykuş
            dict(e="🪵", x=.24, y=.84, size=150, hidden=True),     # 5 kütük
            dict(e="🌲", x=.12, y=.5, size=300, hidden=True)]      # 6 çam (ormanın kenarı)
    for k, d in over.items():
        base[int(k[1:])].update(d)
    return base

V = dict(hidden=False)
CH = []

CH.append(dict(title="Masal Zamanı", emoji="✨", scenes=[
  dict(bg=P, show=dict(type="story", sign="🌳 Ormanın Kenarı", actors=cast(a0=V, a1=V, a4=V, a6=V)), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün yine masal zamanı.", {"cam": "wide", "do": {4: dict(act="fly"), 1: dict(act="happy")}}),
    ("anne", "Meraklı bir tilkinin ve mor üzümlerin masalını dinleyeceğiz.", {"cam": "wide", "do": {2: dict(enter=1, act="walk", to=.3)}}),
    ("anne", "[softly] Hazır mısın? Bir varmış, bir yokmuş...", {"sfx": "magic", "cam": "wide", "do": {2: dict(act="jump"), 4: dict(act="wave")}}),
  ]),
]))

CH.append(dict(title="Acıkan Tilki", emoji="🦊", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a6=V, a2=dict(hidden=False, x=.16, act="sleep"))), lines=[
    ("anne", "[warm] Ormanın kenarında, kırmızı kuyruklu, meraklı bir tilki yaşarmış.", {"actor": 2, "do": {2: dict(act="sleep")}}),
    ("anne", "Bir sonbahar sabahı tilki uyanmış ve karnı gurul gurul guruldamış.", {"do": {2: dict(act="shake")}}),
    ("anne", "[sly] Ah, çok acıktım! Bugün ne yesem acaba? demiş tilki.", {"actor": 2, "do": {2: dict(act="tired", say="Çok acıktım!")}}),
    ("anne", "Az gitmiş, uz gitmiş, dere tepe düz gitmiş.", {"do": {2: dict(act="run", to=.7)}}),
    ("anne", "Derken kocaman, yeşil bir asmanın altına gelmiş.", {"cam": "wide", "do": {2: dict(act="walk", to=1.1, exit=1)}}),
  ]),
]))

CH.append(dict(title="Mor Üzümler", emoji="🍇", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.12))), lines=[
    ("anne", "Asmanın en yüksek dalında mor mor üzümler sallanıyormuş.", {"cam": "wide", "do": {1: dict(act="wave"), 2: dict(act="walk", to=.4)}}),
    ("anne", "Üzümler güneşte parıl parıl parlıyormuş.", {"do": {1: dict(act="happy")}}),
    ("anne", "[sly] Mmm, ne güzel üzümler! Hepsini yiyeceğim! demiş tilki.", {"actor": 2, "do": {2: dict(act="happy", say="Ne güzel üzümler!")}}),
    ("anne", "Tilki ayak parmaklarının ucunda yükselmiş, uzanmış da uzanmış.", {"do": {2: dict(act="walk", to=.55, toy=.7)}}),
    ("anne", "Ama üzümler çok yüksekteymiş; burnu bile yetişmemiş.", {"do": {2: dict(act="sad", toy=.74)}}),
  ]),
]))

CH.append(dict(title="Hop! Hop! Hop!", emoji="🐾", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.55), a4=V)), lines=[
    ("anne", "Tilki biraz geri çekilmiş, koşmuş ve hop diye zıplamış!", {"do": {2: dict(act="jump", say="Hop!")}}),
    ("anne", "Olmamış. Bir daha zıplamış, bu sefer daha yükseğe!", {"do": {2: dict(act="jump", to=.5, say="Hop hop!")}}),
    ("anne", "Yine olmamış. Üçüncü kez zıplamış, kuyruğunu sallaya sallaya!", {"do": {2: dict(act="jump", to=.58)}}),
    ("anne", "Ama minik patileri bir türlü üzümlere yetişememiş.", {"do": {2: dict(act="tired"), 1: dict(act="wave")}}),
    ("anne", "[sly] Puf! Çok yoruldum, demiş tilki ve yere oturmuş.", {"actor": 2, "do": {2: dict(act="tired", say="Puf, yoruldum!")}}),
  ]),
]))

CH.append(dict(title="Sence Tilki Ne Yapacak?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🔁", label="Yeniden dener"), dict(emoji="🚶", label="Vazgeçer")], answer=1), lines=[
    ("anne", "[curious] Tilki çok yoruldu. Sence ne yapacak? Yeniden mi deneyecek, vazgeçecek mi?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[curious] Bence vazgeçecek!", {"answer": True}),
    ("anne", "[softly] Hadi görelim..."),
  ]),
]))

CH.append(dict(title="Zaten Ekşidir!", emoji="😝", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.55, act="tired"),
                                                  a3=dict(hidden=False, x=.86, y=.8))), lines=[
    ("anne", "Tilki ayağa kalkmış, burnunu havaya dikmiş ve arkasını dönmüş.", {"do": {2: dict(act="shake", face="left")}}),
    ("anne", "[sly] Zaten o üzümler ekşidir! Ben ekşi üzüm sevmem! demiş.", {"actor": 2, "do": {2: dict(act="idle", say="Zaten ekşidir!", to=.4)}}),
    ("anne", "O sırada çimenlerde oynayan küçük sincap bunu duymuş.", {"do": {3: dict(act="jump", to=.74)}}),
    ("anne", "[squeaky] Ekşi mi? Ama sen onları hiç tatmadın ki! demiş sincap.", {"actor": 3, "do": {3: dict(act="wave", say="Tatmadın ki!")}}),
    ("anne", "Tilki biraz utanmış, kulakları aşağı düşmüş.", {"do": {2: dict(act="sad", face="right")}}),
  ]),
]))

CH.append(dict(title="Bilge Baykuş", emoji="🦉", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=V, a2=dict(hidden=False, x=.4, act="sad"), a3=dict(hidden=False, x=.74, y=.8))), lines=[
    ("anne", "Ağacın tepesindeki yaşlı baykuş da her şeyi görmüş.", {"do": {4: dict(enter=1, act="fly", to=.7, toy=.26)}}),
    ("anne", "[warm] Baykuş yumuşacık bir sesle demiş ki: Tilki kardeş, üzülme.", {"actor": 4, "do": {4: dict(act="wave", say="Üzülme!")}}),
    ("anne", "Yetişemediğimiz şeye ekşi demeyelim. Biraz düşünelim, yeniden deneyelim.", {"actor": 4, "do": {4: dict(act="happy", say="Yeniden dene!")}}),
    ("anne", "Tek başına olmazsa da arkadaşlarımızdan yardım isteriz.", {"do": {4: dict(act="wave"), 3: dict(act="jump")}}),
    ("anne", "[sly] Tilki bir an düşünmüş ve gülümsemiş: Haklısın baykuş!", {"actor": 2, "do": {2: dict(act="happy", say="Haklısın!")}}),
  ]),
]))

CH.append(dict(title="Yeniden Deniyoruz", emoji="💪", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=dict(hidden=False, y=.12), a2=dict(hidden=False, x=.4), a3=dict(hidden=False, x=.8, y=.8),
                                                  a4=dict(hidden=False, x=.86, y=.24), a5=V)), lines=[
    ("anne", "Tilki etrafa bakmış ve çimenlerin arasında bir kütük bulmuş.", {"do": {2: dict(act="walk", to=.32, face="left"), 5: dict(act="happy")}}),
    ("anne", "Kütüğü itmiş de itmiş, tam asmanın altına getirmiş.", {"do": {5: dict(act="idle", to=.55, toy=.84), 2: dict(act="walk", to=.46)}}),
    ("anne", "Hop diye kütüğün üstüne çıkmış ve patilerini uzatmış.", {"do": {2: dict(act="jump", to=.55, toy=.72)}}),
    ("anne", "Ama üzümler hâlâ biraz yüksekteymiş.", {"do": {2: dict(act="sad"), 1: dict(act="wave")}}),
    ("anne", "[sly] Sincap kardeş, bana yardım eder misin? demiş tilki kibarca.", {"actor": 2, "do": {2: dict(act="idle", say="Yardım eder misin?")}}),
    ("anne", "[squeaky] Tabii ki! demiş sincap ve ağaca tırmanmış, tırmanmış.", {"actor": 3, "do": {3: dict(act="run", to=.66, toy=.16, say="Tabii ki!")}}),
    ("anne", "Sincap üzüm salkımını minik dişleriyle dalından koparmış.", {"do": {3: dict(act="shake"), 1: dict(act="shake")}}),
    ("anne", "Ve salkımı hop diye tilkinin patilerine bırakmış!", {"do": {1: dict(act="idle", to=.56, toy=.54), 2: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Ekşi mi, Tatlı mı?", emoji="❓", scenes=[
  dict(bg=P, cast=KIDS, show=dict(type="choice", options=[dict(emoji="🍋", label="Ekşi"), dict(emoji="🍯", label="Tatlı")], answer=1), lines=[
    ("anne", "[curious] Tilki şimdi üzümü tadacak. Sence üzümler ekşi mi, tatlı mı?", {"pause": 2.0}),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "[excited] Tatlı!", {"answer": True}),
  ]),
]))

CH.append(dict(title="Paylaşınca Daha Tatlı", emoji="🤝", scenes=[
  dict(bg=P, show=dict(type="story", actors=cast(a0=V, a1=dict(hidden=False, x=.46, y=.62), a2=dict(hidden=False, x=.4, y=.74),
                                                  a3=dict(hidden=False, x=.66, y=GY + .04), a4=dict(hidden=False, x=.86, y=.24))), lines=[
    ("anne", "Tilki bir üzüm tanesi tatmış ve gözleri kocaman açılmış.", {"do": {2: dict(act="jump")}}),
    ("anne", "[sly] Mmm! Bu üzümler hiç ekşi değil, bal gibi tatlıymış! demiş.", {"actor": 2, "do": {2: dict(act="happy", say="Bal gibi tatlı!")}}),
    ("anne", "Tilki üzümleri sincapla ve baykuşla paylaşmış.", {"do": {3: dict(act="run", to=.6, toy=.8), 4: dict(act="fly", to=.74, toy=.6)}}),
    ("anne", "Üç arkadaş asmanın altında oturup mis gibi üzümleri yemişler.", {"cam": "wide", "do": {3: dict(act="happy"), 4: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[sly] Teşekkürler arkadaşlar! Bir daha asla ekşi demeyeceğim! demiş tilki.", {"actor": 2, "do": {2: dict(act="cheer", say="Teşekkürler!")}}),
  ]),
]))

CH.append(dict(title="Masaldan Ne Öğrendik?", emoji="⭐", scenes=[
  dict(bg=P, show=dict(type="story", sign="⭐ Masalın Dersi", actors=cast(a0=V, a1=dict(hidden=False, x=.5, y=.6),
       a2=dict(hidden=False, x=.36, y=.74), a3=dict(hidden=False, x=.64, y=.8), a4=dict(hidden=False, x=.8, y=.56), a6=V)), lines=[
    ("anne", "[warm] Tilki önce vazgeçti ve üzümlere ekşi dedi.", {"cam": "wide", "do": {2: dict(act="sad")}}),
    ("anne", "Ama sonra düşündü, yeniden denedi ve arkadaşından yardım istedi.", {"cam": "wide", "do": {2: dict(act="happy"), 3: dict(act="wave")}}),
    ("anne", "[warm] Masalın dersi şu: Yetişemediğimize ekşi demeyiz, yeniden deneriz!", {"cam": "wide", "do": {4: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[to the viewer] Şimdi sen söyle: Yeniden denerim!", {"pause": 2.0, "do": {2: dict(act="cheer"), 3: dict(act="cheer"), 4: dict(act="cheer")}}),
    ("anne", "[warm] Gökten üç salkım üzüm düşmüş: biri tilkiye, biri sincaba, biri de bu masalı dinleyen sana!",
     {"sfx": "magic", "cam": "wide", "do": {2: dict(act="spin"), 3: dict(act="jump"), 1: dict(act="happy")}}),
  ]),
]))

EP["chapters"] = CH
# Shorts: masalın en heyecanlı anı (tilki üç kez zıplıyor, yetişemiyor)
EP["short"] = dict(
  chapter=3, scenes=[0], hook="YETİŞEBİLECEK|Mİ?",
  cover=dict(who="uras", word="HOP!", color="#8E5CE6", pattern="star", hero="@tilki"),
  title="Tilki Üzümlere Yetişebilecek mi? 🦊🍇 Hop Hop Hop! | Pitişler #shorts",
  description=dict(
    greeting_emoji="🦊🍇",
    hook="Acıkan tilki yüksekteki mor üzümlere zıplıyor: hop, hop, hop! Yetişebilecek mi?",
    intro="Tilki ile Üzümler masalının en heyecanlı anı.",
    bullets=["🍇 Üzümler en yüksek dalda", "🐾 Tilki üç kez zıplıyor"],
    question="❓ Sence tilki üzümlere yetişebilecek mi?",
    parent_note="Video 2-5 yaş için hazırlandı. Masalın tamamı kanalımızda.",
  ),
  hashtags=["shorts", "masal", "tilkileüzümler", "pitişler", "çocukmasalları"],
)
