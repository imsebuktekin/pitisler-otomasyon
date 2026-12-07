# 7 Aralık 2026 (pazartesi) — Kamyon Çamura Saplandı! Kepçe, Vinç ve Çekici Kurtarıyor
# Önceden yazıldı (2026-12-04, kullanıcı kuralı: çok izlenen çocuk videolarındaki spesifik konular).
# Kaynak: TR'de en çok izlenen çocuk videoları — "Rescue the truck from the pit with excavator and crane truck" (294M),
# "Ekskavatör ... Şehirdeki Süper Oyunlar" (180M), "Kepçe kumda gizli oyuncakları buluyor" (169M).
# Anlatıcı ve öğretici: Anne. 2026-12-07 öğlen yeniden kuruldu (kullanıcı): şarkılar çıkarıldı, her sahne canlandırma. Çizimler: engine/vehicles.js ("@ad").
EP = dict(
  date="2026-12-07",
  title="Kamyon Çamura Saplandı! Kepçe, Vinç ve Çekici Kurtarmaya Geliyor | Pitişler ile 2-5 Yaş Eğitim",
  intro_title="Kamyon Çamura Saplandı!",
  thumbnail=dict(title="KAMYON|SAPLANDI!", hero="@saplanan", hero_label="YARDIM!", props=["@kepce", "@vinc"], kids=["uras", "ada"],
                 mood=["wow", "happy"], outfit="builder", bg="road", badge="{DK} DAKİKA • 4 İŞ MAKİNESİ"),
  playlists=["tasitlar"],
  description=dict(
    greeting_emoji="🚧🚚",
    hook="Damperli kamyon çamura saplandı! Kepçe kazıyor, vinç kaldırıyor, çekici çekiyor. İş makinelerini birlikte tanıyoruz!",
    intro="Anne, Baba İbrahim, Ada ve Uras'la inşaat alanındayız. Saplanan kamyonu kurtarırken her iş makinesinin ne yaptığını öğreniyoruz!",
    bullets=[
      "🚚 Damperli kamyon: toprak taşır",
      "🚜 Kepçe: kazar, hap hap hap!",
      "🏗️ Vinç: kancasıyla yukarı kaldırır",
      "🛻 Çekici: halatla çeker, hadi çek!",
      "🪣 Sayılar: Kepçeyle 3 kova çamur sayıyoruz",
      "🤝 Yardımlaşma: Makineler birlikte çalışınca kamyon kurtuluyor",
      "🎬 Kurtarma: Kepçe kazıyor, vinç kaldırıyor, çekici halatla çekiyor",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Her iş makinesi önce ekranda görünür, sonra Anne adını ve ne yaptığını tek kelimeyle söyler (kazar, kaldırır, çeker) ve çocuğun tekrar etmesi için bekler. Her makine işini ekranda yaparken görülür ve hikâyede, bilmecede ve kapanışta olmak üzere üç kez tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra oyuncak arabalarla kurtarma oyunu oynayın: bir arabayı yastığın altına 'saplayın', diğerleriyle birlikte kurtarın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["işmakineleri", "kepçe", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["kepçe", "kepçe çizgi film", "iş makineleri", "kamyon çamura saplandı", "vinç", "çekici", "damperli kamyon",
        "ekskavatör", "çocuklar için iş makineleri", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
R, P = "road", "park"
ALL = ["baba", "anne", "ada", "uras"]
Y = .86   # yol hizası (araçlar yolun üstünde)
MUD = lambda x=.3: [dict(e="@camur", x=x, y=Y, size=280), dict(e="@damperli", x=x, y=Y + .05, size=280, act="sad"), dict(e="@camur_on", x=x, y=Y, size=280)]
CH = []

CH.append(dict(title="Günaydın! İnşaat Alanı", emoji="🚧", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[dict(e="@damperli", x=-.3, y=Y, size=280, hidden=True)]), lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün iş makinelerini tanıyacağız."),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Bakın, inşaat alanı!"),
    ("uras", "[excited] Kocaman bir kamyon geliyor!", {"pause": 2.0, "do": {0: dict(enter=1, to=.5, dur=3.5)}}),
  ]),
]))

CH.append(dict(title="Damperli Kamyon", emoji="🚚", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[dict(e="@damperli", x=.3, y=Y, size=280)]), lines=[
    ("anne", "Bu bir damperli kamyon. Damperli kamyon taşır.", {"pause": 1.0, "do": {0: dict(to=.62, say="Vrrm!")}}),
    ("anne", "[to the viewer] Sen de söyle: damperli kamyon!", {"pause": 1.8, "do": {0: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Eyvah! Kamyon Saplandı", emoji="😮", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[
      dict(e="@camur", x=.48, y=Y, size=280), dict(e="@damperli", x=.2, y=Y, size=280), dict(e="@camur_on", x=.48, y=Y, size=280)]), lines=[
    ("uras", "[gasps] Eyvah! Kamyon çamura saplandı!", {"pause": 0.8, "do": {1: dict(to=.48, toy=Y + .05, act="stuck")}}),
    ("anne", "Tekerlekler dönüyor ama kamyon gidemiyor.", {"pause": 1.2, "do": {1: dict(act="stuck")}}),
    ("baba", "[playful] Vrrm vrrm... olmuyor!", {"do": {1: dict(act="stuck", say="Vrrm vrrm!")}}),
    ("anne", "[to the viewer] Sence kim yardım edebilir?", {"pause": 2.0, "do": {1: dict(act="sad")}}),
  ]),
]))

CH.append(dict(title="Kepçe Kazar", emoji="🚜", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=MUD() + [dict(e="@kepce", x=1.3, y=Y, size=270, hidden=True)]), lines=[
    ("anne", "Bu bir kepçe. Kepçe kazar.", {"pause": 0.8, "do": {3: dict(enter=1, to=.64)}}),
    ("ada", "[excited] Kepçe kazar! Hap hap!", {"pause": 1.0, "do": {3: dict(act="dig", say="Hap hap!")}}),
    ("anne", "[to the viewer] Sen de söyle: kepçe kazar!", {"pause": 1.8, "do": {3: dict(act="dig")}}),
  ]),
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="story", family=True, actors=MUD() + [dict(e="@kepce", x=.64, y=Y, size=270, act="dig")]), lines=[
    ("anne", "Kepçe çamuru kazıyor. Hadi sayalım!", {"do": {3: dict(act="dig")}}),
    ("uras", "Bir!", {"pause": 0.6, "do": {3: dict(act="dig", say="1")}}),
    ("ada", "İki!", {"pause": 0.6, "do": {3: dict(act="dig", say="2")}}),
    ("uras", "[excited] Üç!", {"cheer": True, "pause": 0.6, "do": {3: dict(act="dig", say="3")}}),
    ("anne", "[proud] Üç kova çamur! Aferin.", {"pause": 1.0, "do": {3: dict(act="happy")}}),
  ]),
]))

CH.append(dict(title="Kim Kaldırabilir?", emoji="❓", scenes=[
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="@vinc", label="Vinç"), dict(emoji="@mikser", label="Mikser"), dict(emoji="🚲", label="Bisiklet")], answer=0), lines=[
    ("anne", "[curious] Hangisi yukarı kaldırır?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("ada", "Vinç!", {"answer": True}),
  ]),
]))

CH.append(dict(title="Vinç Kaldırır", emoji="🏗️", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=[dict(e="@vinc", x=-.3, y=Y, size=280, hidden=True)]), lines=[
    ("anne", "Bu bir vinç. Vinç kaldırır.", {"pause": 0.8, "do": {0: dict(enter=1, to=.55)}}),
    ("ada", "[excited] Yukarı, yukarı!", {"pause": 1.5, "do": {0: dict(act="lift", say="Yukarı!")}}),
    ("anne", "[to the viewer] Sen de söyle: vinç kaldırır!", {"pause": 1.8, "do": {0: dict(act="lift")}}),
  ]),
]))

CH.append(dict(title="Çekici Çeker", emoji="🛻", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family=True, actors=MUD() + [dict(e="@cekici", x=1.3, y=Y, size=280, hidden=True, face="right")]), lines=[
    ("anne", "Bu bir çekici. Çekici çeker.", {"pause": 1.0, "do": {3: dict(enter=1, to=.62, face="right")}}),
    ("uras", "[excited] Hep birlikte: hadi çek!", {"pause": 0.8, "do": {3: dict(tow=1, act="pull")}}),
    ("anne", "[to the viewer] Sen de bağır: hadi çek!", {"pause": 2.5, "do": {3: dict(to=.84, act="pull"), 1: dict(to=.52, toy=Y)}}),
    ("ada", "[cheering] Kamyon kurtuldu!", {"cheer": True, "pause": 1.5, "do": {1: dict(act="happy"), 3: dict(act="happy", untow=1)}}),
  ]),
]))

THREE = [dict(e="@kepce", x=.26, y=Y, size=250), dict(e="@vinc", x=.55, y=Y, size=250), dict(e="@cekici", x=.82, y=Y, size=250)]
CH.append(dict(title="Kim Ne Yapar?", emoji="🧰", scenes=[
  dict(bg=R, cast=["anne"], show=dict(type="story", family="anne", actors=THREE), lines=[
    ("anne", "Kepçe kazar.", {"pause": 1.2, "do": {0: dict(act="dig")}}),
    ("anne", "Vinç kaldırır.", {"pause": 1.2, "do": {0: dict(act="idle"), 1: dict(act="lift")}}),
    ("anne", "Çekici çeker.", {"pause": 1.2, "do": {1: dict(act="idle"), 2: dict(act="pull")}}),
  ]),
]))

CH.append(dict(title="Hangisi Kazar?", emoji="❓", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="@kepce", label="Kepçe"), dict(emoji="@vinc", label="Vinç"), dict(emoji="@cekici", label="Çekici")], answer=0), lines=[
    ("anne", "[playful] Hangisi kazar? Kepçe mi, vinç mi, çekici mi?"),
    ("anne", "[whispering] Üç... iki... bir...", {"pause": 0.6}),
    ("uras", "[excited] Kepçe!", {"answer": True}),
    ("anne", "[proud] Bravo! Kepçe kazar."),
  ]),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="story", family="anne", actors=THREE), lines=[
    ("anne", "[warm] Bugün iş makinelerini tanıdık.", {"pause": 0.5}),
    ("uras", "Kepçe kazar!", {"pause": 0.8, "do": {0: dict(act="dig")}}),
    ("ada", "Vinç kaldırır!", {"pause": 0.8, "do": {0: dict(act="idle"), 1: dict(act="lift")}}),
    ("baba", "Çekici çeker!", {"pause": 0.8, "do": {1: dict(act="idle"), 2: dict(act="pull")}}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True, "pause": 1.0, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="happy")}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=8, scenes=[0], hook="HANGİSİ|KAZAR?",
  cover=dict(who="ada", word="KAZAR!", color="#F7941D", pattern="heart", hero="@kepce"),  # ilk 1 sn: tek karakter + tek kelime
  title="Hangisi Kazar? 🚜 Kepçe mi, Vinç mi, Çekici mi? | Pitişler #shorts",
  description=dict(
    greeting_emoji="🚜❓",
    hook="Hangisi kazar? Kepçe mi, vinç mi, çekici mi? 3-2-1'den önce cevabını söyle!",
    intro="Anne soruyor: Hangisi kazar? Cevabını yüksek sesle söyle!",
    bullets=["🚜 İş makinelerini tanıyoruz", "❓ Minik bilmece: Hangisi kazar?"],
    question="❓ Sence hangisi? Cevabını yüksek sesle söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza sorun.",
  ),
  hashtags=["shorts", "kepçe", "işmakineleri", "pitişler", "çocukvideoları", "bilmece"],
)
