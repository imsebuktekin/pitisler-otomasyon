# 7 Aralık 2026 (pazartesi) — Kamyon Çamura Saplandı! Kepçe, Vinç ve Çekici Kurtarıyor
# Önceden yazıldı (2026-12-04, kullanıcı kuralı: çok izlenen çocuk videolarındaki spesifik konular).
# Kaynak: TR'de en çok izlenen çocuk videoları — "Rescue the truck from the pit with excavator and crane truck" (294M),
# "Ekskavatör ... Şehirdeki Süper Oyunlar" (180M), "Kepçe kumda gizli oyuncakları buluyor" (169M).
# Anlatıcı ve öğretici: Anne. Pazartesi = yeni şarkı günü (aşağıda SONG). Çizimler: engine/vehicles.js ("@ad").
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
      "🎵 Yeni şarkı: İş Makineleri Şarkısı",
      "🚒 Bonus şarkı: Taşıtlar Karda",
    ],
    question="❓ Her bölümde minik bir soru var, 3-2-1'den önce cevabı söyle!",
    method="Her iş makinesi önce ekranda görünür, sonra Anne adını ve ne yaptığını tek kelimeyle söyler (kazar, kaldırır, çeker) ve çocuğun tekrar etmesi için bekler. Her makine hikâyede, bilmecede ve şarkıda olmak üzere üç kez tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. İzledikten sonra oyuncak arabalarla kurtarma oyunu oynayın: bir arabayı yastığın altına 'saplayın', diğerleriyle birlikte kurtarın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek.",
  ),
  hashtags=["işmakineleri", "kepçe", "pitişler", "okulöncesi", "eğiticivideo", "taşıtlar", "çocukvideoları"],
  tags=["kepçe", "kepçe çizgi film", "iş makineleri", "kamyon çamura saplandı", "vinç", "çekici", "damperli kamyon",
        "ekskavatör", "çocuklar için iş makineleri", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
# Pazartesi yeni şarkı: üret → audio/song.mp3 + yazıya dök → audio/song.words.json; sonra kütüphaneye ekle (slug: is-makineleri)
EP["song_prompt"] = ("Neşeli Türkçe çocuk şarkısı, 105 BPM, ukulele, ksilofon, el çırpma ve hafif davul; ana vokal sıcak bir kadın sesi (Anne), "
  "nakaratta çocuk korosu (Ada ve Uras) ve 'hap hap hap', 'yukarı yukarı' gibi yanıtlar; 70 saniye, net ve yavaş telaffuz. "
  "Vokal ilk saniyede başlasın: enstrümantal giriş yok, kıtalar arasında enstrümantal ara yok, kısa bitiş (vocals start immediately, no instrumental intro or breaks). Sözler: ")
SONG = ["Kepçe kazar, hap hap hap", "Çamuru alır, hap hap hap", "Vinç kaldırır, yukarı yukarı", "Kancası iner, aşağı aşağı",
        "Çekici çeker, hadi hadi çek", "Kamyon kurtuldu, vrrm vrrm", "Birlikte olunca her iş kolay", "Yardımlaşalım, hep beraber!"]
EP["song_prompt"] += " / ".join(SONG)

R, P, H = "road", "park", "home"
ALL = ["baba", "anne", "ada", "uras"]
CH = []

CH.append(dict(title="Günaydın! İnşaat Alanı", emoji="🚧", scenes=[
  dict(bg=R, cast=ALL, lines=[
    ("anne", "[warm] Merhaba minik dostum! Bugün iş makinelerini tanıyacağız."),
    ("baba", "[cheerful] Merhaba, ben İbrahim! Bakın, inşaat alanı!"),
    ("uras", "[excited] Kocaman bir kamyon geliyor!"),
  ]),
]))

CH.append(dict(title="Damperli Kamyon", emoji="🚚", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="item", emoji="@damperli", label="Damperli Kamyon"), lines=[
    ("anne", "Bu bir damperli kamyon. Damperli kamyon taşır.", {"fx": "Vrrm!"}),
    ("anne", "[to the viewer] Sen de söyle: damperli kamyon!", {"pause": 1.8}),
  ]),
]))

CH.append(dict(title="Eyvah! Kamyon Saplandı", emoji="😮", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="item", emoji="@saplanan", label="Çamura Saplandı!"), lines=[
    ("uras", "[gasps] Eyvah! Kamyon çamura saplandı!"),
    ("anne", "Tekerlekler dönüyor ama kamyon gidemiyor."),
    ("baba", "[playful] Vrrm vrrm... olmuyor!"),
    ("anne", "[to the viewer] Sence kim yardım edebilir?", {"pause": 2.0}),
  ]),
]))

CH.append(dict(title="Kepçe Kazar", emoji="🚜", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="item", emoji="@kepce", label="Kepçe"), lines=[
    ("anne", "Bu bir kepçe. Kepçe kazar.", {"fx": "Hap hap!"}),
    ("ada", "[excited] Kepçe kazar! Hap hap!"),
    ("anne", "[to the viewer] Sen de söyle: kepçe kazar!", {"pause": 1.8}),
  ]),
  dict(bg=R, cast=["anne", "ada", "uras"], show=dict(type="count", emoji="🪣", n=3), lines=[
    ("anne", "Kepçe çamuru kazıyor. Hadi sayalım!"),
    ("uras", "Bir!", {"reveal": True}),
    ("ada", "İki!", {"reveal": True}),
    ("uras", "[excited] Üç!", {"reveal": True, "cheer": True}),
    ("anne", "[proud] Üç kova çamur! Aferin.", {"pause": 1.0}),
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
  dict(bg=R, cast=ALL, show=dict(type="item", emoji="@vinc", label="Vinç"), lines=[
    ("anne", "Bu bir vinç. Vinç kaldırır.", {"fx": "Yukarı!"}),
    ("ada", "[excited] Yukarı, yukarı!"),
    ("anne", "[to the viewer] Sen de söyle: vinç kaldırır!", {"pause": 1.8}),
  ]),
]))

CH.append(dict(title="Çekici Çeker", emoji="🛻", scenes=[
  dict(bg=R, cast=ALL, show=dict(type="item", emoji="@cekici", label="Çekici"), lines=[
    ("anne", "Bu bir çekici. Çekici çeker.", {"fx": "Hadi çek!"}),
    ("uras", "[excited] Hep birlikte: hadi çek!"),
    ("anne", "[to the viewer] Sen de bağır: hadi çek!", {"pause": 1.8}),
    ("ada", "[cheering] Kamyon kurtuldu!", {"cheer": True}),
  ]),
]))

CH.append(dict(title="Kim Ne Yapar?", emoji="🧰", scenes=[
  dict(bg=P, cast=["anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="@kepce", label="Kazar"), dict(emoji="@vinc", label="Kaldırır"), dict(emoji="@cekici", label="Çeker")]), lines=[
    ("anne", "Kepçe kazar.", {"reveal": True, "pause": 1.2}),
    ("anne", "Vinç kaldırır.", {"reveal": True, "pause": 1.2}),
    ("anne", "Çekici çeker.", {"reveal": True, "pause": 1.2}),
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

CH.append(dict(title="Şarkı: İş Makineleri", emoji="🎵", scenes=[
  dict(bg=R, cast=ALL, lines=[
    ("ada", "[excited] Hadi şarkı söyleyelim!"),
    ("anne", "[to the viewer] Sen de söyle, ellerini çırp!"),
  ]),
  dict(bg=R, cast=ALL, audio="song.mp3", show=dict(type="song", float=["@kepce", "@vinc", "@cekici", "🚧"], lyrics=SONG)),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", scenes=[
  dict(bg=H, cast=ALL, show=dict(type="items", items=[
      dict(emoji="@kepce", label="Kepçe"), dict(emoji="@vinc", label="Vinç"), dict(emoji="@cekici", label="Çekici")]), lines=[
    ("anne", "[warm] Bugün iş makinelerini tanıdık.", {"pause": 0.5}),
    ("uras", "Kepçe kazar!", {"reveal": True}),
    ("ada", "Vinç kaldırır!", {"reveal": True}),
    ("baba", "Çekici çeker!", {"reveal": True}),
    ("ada", "[sweetly] Hoşça kal!", {"cheer": True}),
  ]),
]))

# Şarkının ücretsiz tekrarı (süre ve ezber için), kapanıştan önce
CH.insert(len(CH) - 1, dict(title="Hep Birlikte: İş Makineleri", emoji="🎶", scenes=[
  dict(bg=P, cast=ALL, audio="song.mp3", show=dict(type="song", float=["@kepce", "@damperli", "@vinc", "@cekici"], lyrics=SONG)),
]))

# Süre için ücretsiz eklemeler (2026-12-07 sabah): kütüphaneden ikinci şarkı ve bir tekrar daha
CH.insert(len(CH) - 1, dict(title="Şarkı: Taşıtlar Karda", emoji="🚒", scenes=[
  dict(bg=R, cast=ALL, audio="song2.mp3", show=dict(type="song", float=["@cekici", "🚌", "🚒", "🚑"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm", "Yolları açıyor, vrrrm vrrrm", "Okul otobüsü, düt düt düt", "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa", "Ambulans koşuyor, viyuu viyuu", "Polis arabası, vuu vuu vuu", "Hep birlikte yardım ediyoruz!"])),
]))
CH.insert(len(CH) - 1, dict(title="Şimdi Sen Söyle: İş Makineleri", emoji="🎤", scenes=[
  dict(bg=R, cast=ALL, audio="song.mp3", show=dict(type="song", float=["@kepce", "@vinc", "@cekici", "@damperli"], lyrics=SONG)),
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
