# Bölüm kaynağı: python3 tools/make_episode.py episodes/2026-12-01  -> episode.json
# Satır biçimi: (kim, "söylenecek metin [duygu etiketleri ile]", {isteğe bağlı bayraklar})
EP = dict(
  date="2026-12-01",
  title="Kar Yağdı! Kardan Adam ve Kar Küreme Aracı ⛄🚜 | Taşıtlar, Hayvanlar, Sayılar | Eğitici Çizgi Film",
  intro_title="Kar Yağdı! Kardan Adam ve Kar Küreme Aracı",
  thumbnail=dict(line1="KAR YAĞDI!", line2="KARDAN ADAM", pill="Kar Küreme Aracı Yardımda!", badge="{DK} DAKİKA • 5 TAŞIT • 5 HAYVAN", emoji=["⛄", "🚜", "🐧", "❄️"], winter=True),
  description=dict(
    greeting_emoji="❄️⛄",
    intro="Ada, Uras, Anne ve Baba ile karlı bir kış gününde kardan adam yapıyor, yolda kalan okul otobüsüne yardım eden kar küreme aracıyla tanışıyor ve kış şarkımızı birlikte söylüyoruz!",
    bullets=[
      "🧣 Kış kıyafetleri: Bere, atkı, eldiven, mont ve botun renklerini öğreniyoruz",
      "🔢 Sayılar: Kartoplarını 1'den 10'a kadar sayıyoruz",
      "🚜 Taşıtlar: Kar küreme aracı, okul otobüsü, itfaiye, ambulans ve polis arabasının seslerini dinliyoruz",
      "🐧 Kış hayvanları: Penguen, kutup ayısı, tavşan, sincap ve baykuşla tanışıyoruz",
      "🎵 Şarkı: Kar Yağıyor Lapa Lapa",
    ],
    question="❓ Her bölümün sonunda minik bir soru var, çocuğunuzla birlikte cevaplayın!",
    parent_note="Video 2-5 yaş için hazırlandı. Kartoplarını çocuğunuzla birlikte sesli sayın, taşıt seslerini taklit edin ve soru anlarında videoyu durdurup cevabı ona söyletin. Dışarı çıkarken kış kıyafetlerini videodaki sırayla birlikte giyebilirsiniz.",
  ),
  hashtags=["kardanadam", "çocukvideoları", "pitişler", "okulöncesi", "eğiticivideo", "kış", "taşıtlar", "hayvansesleri", "saymayıöğreniyorum", "çocukşarkıları"],
  tags=["kardan adam", "kar yağdı", "kar küreme aracı", "taşıtlar ve sesleri", "kış hayvanları", "hayvan sesleri", "sayıları öğreniyorum", "renkleri öğreniyorum", "okul öncesi eğitim", "eğitici çizgi film", "çocuk şarkıları", "kar yağıyor lapa lapa", "pitişler", "ada ve uras"],
)

W = "winter"
CH = []

CH.append(dict(title="Günaydın! Kar Yağmış", emoji="❄️", scenes=[
  dict(bg="home", cast=["baba", "ada", "uras", "anne"], lines=[
    ("baba", "[warm, cheerful] Merhaba minik dostum! Ben Baba. Bugün Pitişler evinde çok heyecanlı bir sabah var. Hadi bakalım, çocuklar uyanmış mı?"),
    ("uras", "[sleepy, yawning] Günaydııın... Babacığım, neden her yer bu kadar beyaz?"),
    ("ada", "[gasps, excited] Uras! Pencereye bak! Kar yağmış! Hem de kocaman kocaman!"),
    ("anne", "[laughs softly] Evet çocuklar, bütün gece lapa lapa kar yağdı. Bahçe bembeyaz oldu."),
    ("uras", "[excited] Yaşasın! Hemen dışarı çıkalım! Ben pijamayla çıkarım, olur mu?"),
    ("anne", "[amused] Pijamayla mı? Üşürsün tatlım! Önce kış kıyafetlerimizi giyeceğiz."),
    ("baba", "[to the viewer, playful] Sen de kış kıyafetlerini biliyor musun? Hadi, Ada ile Uras'a yardım edelim!"),
  ]),
]))

CH.append(dict(title="Kış Kıyafetlerini Giyelim", emoji="🧣", scenes=[
  dict(bg="home", cast=["anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🧢", label="Bere"), dict(emoji="🧣", label="Atkı"), dict(emoji="🧤", label="Eldiven"),
      dict(emoji="🧥", label="Mont"), dict(emoji="🥾", label="Bot")]), lines=[
    ("anne", "[warm] Kış kıyafetlerimizi tek tek giyelim. Hazır mısınız?"),
    ("ada", "[happy] Önce bere! Benim berem mor renkli. Başımı sıcacık tutuyor.", {"reveal": True}),
    ("uras", "[giggles] Benim atkım kırmızı! Bak, boynuma sardım. Boynum hiç üşümeyecek.", {"reveal": True}),
    ("anne", "[gentle] Şimdi de eldivenler. Ellerimiz donmasın diye. Uras, eldiveni ayağına mı giyiyorsun?", {"reveal": True}),
    ("uras", "[laughs] Şaka yaptım anneciğim! Eldiven ellere giyilir. Benimkiler yeşil!"),
    ("ada", "[proud] Sonra mont! Kalın ve sıcacık. Benim montum pembe, tıpkı elbisem gibi.", {"reveal": True}),
    ("anne", "[cheerful] Ve en son botlar! Karda kaymamak için, ayaklarımız ıslanmasın diye.", {"reveal": True}),
    ("baba", "[to the viewer] Hadi sen de say bakalım: bere, atkı, eldiven, mont ve bot! Sence en çok hangisi ısıtır?", {"pause": 2.0}),
    ("ada", "[thoughtful] Bence mont! Çünkü en büyüğü o."),
    ("uras", "[excited] Hepsi birlikte giyince en sıcağı oluyor! Hadi artık dışarı!"),
  ]),
  dict(bg="home", cast=["ada", "uras"], show=dict(type="text", text="Bere • Atkı • Eldiven • Mont • Bot"), lines=[
    ("ada", "[happy] Bere, atkı, eldiven, mont ve bot! Hepsini giydik!"),
    ("uras", "[shouting happily] Kar macerası başlasın!", {"cheer": True}),
  ]),
]))

CH.append(dict(title="Kartoplarını Sayalım", emoji="⚪", scenes=[
  dict(bg=W, cast=["baba", "ada", "uras"], show=dict(type="count", emoji="⚪", n=10), lines=[
    ("baba", "[cheerful] Bahçeye çıktık! Ada ile Uras kartopu yapıyor. Hadi birlikte sayalım, sen de yüksek sesle söyle!"),
    ("uras", "[excited] Bir!", {"reveal": True}),
    ("ada", "[happy] İki!", {"reveal": True}),
    ("uras", "Üç!", {"reveal": True}),
    ("ada", "Dört!", {"reveal": True}),
    ("uras", "[giggles] Beş! Yarısına geldik!", {"reveal": True}),
    ("ada", "Altı!", {"reveal": True}),
    ("uras", "Yedi!", {"reveal": True}),
    ("ada", "[a little out of breath] Sekiz!", {"reveal": True}),
    ("uras", "Dokuz!", {"reveal": True}),
    ("ada", "[excited] Ve... on!", {"reveal": True, "cheer": True}),
    ("baba", "[proud] Harika! Tam on tane kartopu oldu. Sen de saydın mı? Aferin sana!", {"pause": 1.0}),
    ("uras", "[mischievous] Bu kartopları ne yapacağız? Babama mı atalım?"),
    ("baba", "[laughs] Hey! Bana değil! Bence onlardan kocaman bir kardan adam yapalım."),
  ]),
]))

CH.append(dict(title="Kardan Adam Yapıyoruz", emoji="⛄", scenes=[
  dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="snowman", state=dict(buttons=0)), lines=[
    ("anne", "[warm] Kardan adam üç kocaman kar topundan oluşur. En büyüğü altta, ortancası ortada, en küçüğü de en üstte."),
    ("ada", "[curious] Anne, bunlar daire şeklinde değil mi? Yuvarlak yuvarlak!"),
    ("anne", "[pleased] Evet Ada, aferin! Daire. Tıpkı top gibi, güneş gibi."),
    ("uras", "[excited] Ben düğme takmak istiyorum! Taşlardan düğme yapalım!"),
  ]),
  dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="snowman", state=dict(buttons=3)), lines=[
    ("uras", "[counting slowly] Bir düğme... iki düğme... üç düğme! Oldu!"),
    ("ada", "[giggles] Kardan adamımızın gözleri de var, şapkası da var. Ama bir şey eksik..."),
    ("anne", "[playful] Hmm, sence ne eksik olabilir? Yüzüne iyice bak!", {"pause": 1.5}),
    ("uras", "[gasps] Burnu yok! Kardan adamın burnu yok!"),
  ]),
]))

CH.append(dict(title="Kardan Adamın Burnu Nerede?", emoji="🥕", scenes=[
  dict(bg=W, cast=["baba", "ada", "uras", "anne"], show=dict(type="choice", options=[
      dict(emoji="🍌", label="Muz"), dict(emoji="🍎", label="Elma"), dict(emoji="🥕", label="Havuç")], answer=2), lines=[
    ("baba", "[excited] Kardan adamın burnu kayboldu! Hadi birlikte bulalım!"),
    ("anne", "[warm] Mutfaktan üç şey getirdim. Burnu hangisi olsun çocuklar?"),
    ("baba", "[playful] Muz mu? Elma mı? Yoksa havuç mu? Üç... iki... bir..."),
    ("uras", "[shouting happily] Havuç!", {"answer": True}),
    ("ada", "[giggles] Kardan adamımız hazır! Turuncu burnu ne kadar da yakıştı!"),
    ("baba", "[cheerful] Sen de havuç dedin mi? Bravo! Turuncu, uzun ve sivri bir havuç."),
  ]),
  dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="snowman", state=dict(buttons=3, nose=True, scarf=True, happy=True)), lines=[
    ("ada", "[sweetly] Ona da bir atkı takalım ki üşümesin."),
    ("anne", "[laughs softly] Ne kadar düşüncelisin Ada. Kardan adam da çok mutlu oldu bak, gülümsüyor!"),
    ("uras", "[proud] Bu dünyanın en güzel kardan adamı! Adını da Pamuk koyalım!"),
  ]),
]))

CH.append(dict(title="Kar Küreme Aracı Yardıma Koşuyor", emoji="🚜", scenes=[
  dict(bg="road", snow=True, cast=["baba", "ada", "uras"], show=dict(type="item", emoji="🚌", label="Okul Otobüsü"), lines=[
    ("baba", "[storytelling] Tam o sırada sokaktan bir ses geldi. Bakın, okul otobüsü karda kalmış!"),
    ("ada", "[worried] Eyvah! Tekerlekleri kara saplanmış. Otobüs ilerleyemiyor."),
    ("uras", "[thinking] Kim yardım edebilir ki? Bu kar çok kalın!"),
    ("baba", "[reassuring] Merak etmeyin çocuklar, karlı günlerin kahramanı geliyor!"),
  ]),
  dict(bg="road", snow=True, cast=["baba", "ada", "uras"], show=dict(type="item", emoji="🚜", label="Kar Küreme Aracı"), lines=[
    ("baba", "[excited] İşte kar küreme aracı! Önündeki kocaman küreğiyle yoldaki karları kenara itiyor.", {"fx": "Vrrrm!"}),
    ("uras", "[amazed] Vay canına! Vrrrm vrrrm! Karları itiyor, yol açılıyor!", {"fx": "Vrrrm!"}),
    ("ada", "[relieved] Otobüs kurtuldu! Yaşasın, çocuklar okula gidebilecek!", {"cheer": True}),
    ("baba", "[to the viewer] Sen de kar küreme aracı gibi ses çıkarabilir misin? Hadi, vrrrm!", {"pause": 1.5}),
  ]),
  dict(bg="road", snow=True, cast=["baba", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🚜", label="Kar Küreme"), dict(emoji="🚌", label="Otobüs"), dict(emoji="🚒", label="İtfaiye"),
      dict(emoji="🚑", label="Ambulans"), dict(emoji="🚓", label="Polis")]), lines=[
    ("baba", "[cheerful] Karlı günlerde başka hangi taşıtlar bize yardım eder? Hadi tanıyalım!"),
    ("uras", "[proud] Kar küreme aracı! Yolları açar.", {"reveal": True}),
    ("ada", "[happy] Okul otobüsü! Çocukları okula götürür. Düt düt!", {"reveal": True}),
    ("uras", "[excited] İtfaiye! Kırmızı renkli. Yangını söndürür. Dii-daa dii-daa!", {"reveal": True}),
    ("ada", "[gentle] Ambulans! Hasta olanlara yardım eder. Viyuu viyuu!", {"reveal": True}),
    ("uras", "[serious, cute] Ve polis arabası! Bizi korur. Vuu vuu!", {"reveal": True}),
    ("baba", "[to the viewer] Beş taşıt saydık! Senin en sevdiğin hangisi? Bana söyler misin?", {"pause": 2.0}),
    ("ada", "[giggles] Benimki ambulans, çünkü herkese yardım ediyor."),
    ("uras", "[excited] Benimki kar küreme aracı! Büyüyünce onu kullanacağım!"),
  ]),
]))

CH.append(dict(title="Kış Hayvanları ve Sesleri", emoji="🐧", scenes=[
  dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="items", items=[
      dict(emoji="🐧", label="Penguen"), dict(emoji="🐻‍❄️", label="Kutup Ayısı"), dict(emoji="🐇", label="Tavşan"),
      dict(emoji="🐿️", label="Sincap"), dict(emoji="🦉", label="Baykuş")]), lines=[
    ("anne", "[warm] Biliyor musunuz, bazı hayvanlar karı ve soğuğu çok sever. Hadi kış hayvanlarıyla tanışalım!"),
    ("ada", "[giggles] Penguen! Paytak paytak yürür, buzda kayar. Tıpış tıpış!", {"reveal": True}),
    ("uras", "[deep funny voice] Kutup ayısı! Bembeyaz ve kocaman. Grrr!", {"reveal": True}),
    ("anne", "[laughs] Çok güzel taklit ettin Uras! Şimdi de tavşan. Karda zıp zıp zıplar, uzun kulakları var.", {"reveal": True}),
    ("ada", "[happy] Sincap! Kışın yemek için fındıklarını saklar. Çok akıllı!", {"reveal": True}),
    ("uras", "[whispering] Ve baykuş... Gece uyanık kalır. Huu huu!", {"reveal": True}),
    ("anne", "[to the viewer] Sen hangi hayvanın sesini yapabilirsin? Hadi bir dene!", {"pause": 2.0}),
    ("uras", "[laughs] Ben kutup ayısı oldum! Grrr! Ada, seni yakalayacağım!"),
    ("ada", "[giggles] Ben de penguen gibi kayarak kaçarım! Yakalayamazsın!"),
  ]),
  dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🐧", label="Penguen"), dict(emoji="🐮", label="İnek"), dict(emoji="🐿️", label="Sincap")], answer=2), lines=[
    ("anne", "[playful] Bir bilmece! Kışın yemek için fındık saklayan hayvan hangisi? Penguen mi, inek mi, sincap mı?"),
    ("anne", "[whispering] Düşün bakalım... Üç... iki... bir..."),
    ("ada", "[excited] Sincap!", {"answer": True}),
    ("anne", "[proud] Doğru! Sen de bildin mi? Harikasın!"),
  ]),
]))

CH.append(dict(title="Şarkı: Kar Yağıyor Lapa Lapa", emoji="🎵", scenes=[
  dict(bg=W, cast=["baba", "ada", "uras", "anne"], audio="song.mp3", show=dict(type="song", float=["❄️", "⛄", "🧣", "🐧"], lyrics=[
    "Kar yağıyor lapa lapa", "Bembeyazdır her yer bak", "Bere, atkı, eldiven", "Hadi çıkalım dışarı",
    "Bir, iki, üç kartopu", "Kardan adam yapalım", "Havuç burnu turuncu", "Hep birlikte gülelim",
    "Kar yağıyor lapa lapa", "Pitişlerle oynayalım", "La la la la, lapa lapa", "Kış gününü sevelim!"])),
]))

CH.append(dict(title="Bugün Neler Öğrendik?", emoji="🍫", scenes=[
  dict(bg="home", cast=["baba", "ada", "uras", "anne"], show=dict(type="items", items=[
      dict(emoji="🧣", label="Kış Kıyafetleri"), dict(emoji="⚪", label="10 Kartopu"), dict(emoji="⛄", label="Kardan Adam"),
      dict(emoji="🚜", label="Taşıtlar"), dict(emoji="🐧", label="Kış Hayvanları")]), lines=[
    ("anne", "[warm] Eve döndük! Herkese sıcacık bir çikolata hazırladım. Ellerimiz ısınsın."),
    ("uras", "[happy sigh] Mmm, çok güzel kokuyor! Teşekkürler anneciğim."),
    ("baba", "[cheerful] Bugün neler öğrendik bakalım? Önce kış kıyafetlerini giydik.", {"reveal": True}),
    ("ada", "[happy] Sonra on tane kartopu saydık!", {"reveal": True}),
    ("uras", "[proud] Havuç burunlu kardan adamımız Pamuk'u yaptık!", {"reveal": True}),
    ("ada", "[gentle] Kar küreme aracı otobüsü kurtardı, taşıtları tanıdık.", {"reveal": True}),
    ("uras", "[excited] Ve kış hayvanlarının seslerini yaptık! Grrr!", {"reveal": True}),
    ("baba", "[to the viewer, warm] Sen de bizimle her şeyi öğrendin. Çok teşekkür ederiz minik dostum!"),
    ("anne", "[softly] Dışarı çıkarken kış kıyafetlerini giymeyi unutma, tamam mı?"),
    ("ada", "[sweetly] Yarın yeni bir maceraya görüşmek üzere!"),
    ("uras", "[shouting happily] Hoşça kal! Pitişleeer!", {"cheer": True}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(
  chapter=6, scenes=[1], hook="KIŞIN FINDIK|SAKLAYAN KİM?",
  title="Kışın Fındık Saklayan Hayvan Hangisi? 🐿️❄️ Kış Hayvanları Bilmecesi | Pitişler #shorts",
  description=dict(
    greeting_emoji="🐿️❄️",
    intro="Anne, Ada ve Uras'a bir bilmece soruyor: Kışın yemek için fındık saklayan hayvan hangisi? Penguen mi, inek mi, sincap mı?",
    bullets=["🐧 Kış hayvanları: Penguen, inek ve sincabı tanıyoruz", "🌰 Hayvanlar kışa nasıl hazırlanır, birlikte öğreniyoruz"],
    question="❓ Sence hangisi? 3-2-1'den önce cevabını söyle!",
    parent_note="Video 2-5 yaş için hazırlandı. Geri sayımdan önce videoyu durdurup çocuğunuza \"Sence hangisi?\" diye sorun.",
  ),
  hashtags=["shorts", "kışhayvanları", "pitişler", "çocukvideoları", "okulöncesi", "bilmece", "sincap"],
)

# ---------------- Genişletmeler (15-20 dk hedefi) ----------------
# 0) Kahvaltı sahnesi
CH[0]["scenes"].append(dict(bg="home", cast=["baba", "ada", "uras", "anne"], show=dict(type="items", items=[
    dict(emoji="🥛", label="Süt"), dict(emoji="🍞", label="Ekmek"), dict(emoji="🧀", label="Peynir"), dict(emoji="🍅", label="Domates"), dict(emoji="🥚", label="Yumurta")]), lines=[
  ("anne", "[warm] Ama önce kahvaltı! Karda oynamak için güçlü olmalıyız."),
  ("uras", "[whining playfully] Ama anneee, kar eriyecek!"),
  ("baba", "[laughs] Merak etme Uras, kar hiçbir yere kaçmıyor. Hadi masaya bakalım, neler var?"),
  ("ada", "[happy] Sıcacık süt! Beyaz renkli, tıpkı kar gibi.", {"reveal": True}),
  ("uras", "[munching] Mis gibi ekmek! Çıtır çıtır.", {"reveal": True}),
  ("ada", "Sarı peynir!", {"reveal": True}),
  ("uras", "[giggles] Kırmızı domates! Ben domatesi çok seviyorum.", {"reveal": True}),
  ("anne", "[proud] Ve haşlanmış yumurta! Hepsi bizi güçlü yapar.", {"reveal": True}),
  ("baba", "[to the viewer] Sen bu sabah kahvaltıda ne yedin? Bize söyler misin?", {"pause": 2.0}),
  ("ada", "[satisfied] Karnım doydu! Teşekkürler anneciğim, ellerine sağlık."),
  ("uras", "[excited] Benim de! Şimdi giyinme zamanı!"),
]))

# 2) Büyük mü küçük mü?
CH[2]["scenes"].append(dict(bg=W, cast=["baba", "ada", "uras"], show=dict(type="choice", countdown=False, options=[
    dict(emoji="⚪", label="Küçük"), dict(emoji="🌕", label="Büyük")], answer=1), lines=[
  ("ada", "[curious] Baba bak, benim kartopum küçücük. Uras'ınki ise kocaman!"),
  ("uras", "[proud] Benimki büyük! Yuvarladıkça büyüdü, büyüdü, büyüdü!"),
  ("baba", "[to the viewer] Sence hangisi büyük? Göster bakalım parmağınla!", {"pause": 2.0}),
  ("baba", "[cheerful] Evet! Uras'ın kartopu büyük, Ada'nınki küçük. Büyük ve küçük, zıt anlamlı kelimeler.", {"answer": True}),
  ("ada", "[giggles] O zaman ben de büyük yapacağım! Yuvarla, yuvarla, yuvarla!"),
]))

# 5) Taşıtları tek tek tanıyalım (kar küreme ve otobüs sahnelerinden sonra, liste sahnesinden önce)
vehicles = [
  ("🚒", "İtfaiye", [
    ("baba", "[storytelling] Uzaktan bir ses geliyor... Dii-daa dii-daa! Bu hangi taşıt acaba?", {"fx": "Dii-daa!"}),
    ("uras", "[excited] İtfaiye! Kocaman ve kırmızı! Uzun bir merdiveni var."),
    ("ada", "[curious] İtfaiyeciler karda ne yapıyor baba?"),
    ("baba", "[warm] Soğukta borular donmasın diye kontrol ediyorlar. Bir de ağaçta mahsur kalan kediyi kurtarmaya gidiyorlar!"),
    ("ada", "[relieved] Oh, kedicik kurtulacak. Teşekkürler itfaiyeciler!"),
  ]),
  ("🚑", "Ambulans", [
    ("ada", "[gentle] Bak, bir de beyaz bir araç var. Üstünde kırmızı çizgiler. Viyuu viyuu!", {"fx": "Viyuu!"}),
    ("baba", "Bu ambulans. Hasta ya da yaralanan insanları hastaneye götürür."),
    ("uras", "[thoughtful] Karda kayıp düşen biri olursa ambulans gelir, değil mi?"),
    ("baba", "[warm] Evet oğlum. Bu yüzden karda koşmadan, dikkatli yürümeliyiz."),
  ]),
  ("🚓", "Polis Arabası", [
    ("uras", "[excited] Vuu vuu! Polis arabası geldi!", {"fx": "Vuu vuu!"}),
    ("baba", "[cheerful] Polisler kaygan yollarda arabaların yavaş gitmesini sağlıyor. Herkes güvende olsun diye."),
    ("ada", "[sweetly] Polis amca bize el salladı! Merhaba polis amca!"),
    ("uras", "[proud] Ben de büyüyünce polis olacağım! Ya da kar küreme aracı şoförü. İkisi birden!"),
    ("baba", "[laughs] İkisi birden mi? Çok çalışkan olman gerekecek o zaman!"),
  ]),
]
road_scenes = CH[5]["scenes"]
extra = [dict(bg="road", snow=True, cast=["baba", "ada", "uras"], show=dict(type="item", emoji=e, label=l), lines=ls) for e, l, ls in vehicles]
CH[5]["scenes"] = road_scenes[:2] + extra + road_scenes[2:]

# 6) Hayvanları tek tek tanıyalım (liste sahnesinden önce)
animals = [
  ("🐧", "Penguen", [
    ("anne", "[storytelling] Çok çok uzakta, buzlarla kaplı bir yerde penguenler yaşar."),
    ("ada", "[giggles] Penguenler uçamaz ama çok güzel yüzer! Bir de karınlarının üstünde kayarlar. Vıjjj!"),
    ("uras", "[laughs] Ben de penguen gibi yürüyorum, bak! Paytak paytak!"),
  ]),
  ("🐻‍❄️", "Kutup Ayısı", [
    ("anne", "[warm] Kutup ayısının tüyleri bembeyazdır. Karın içinde saklanır, görmek çok zor!"),
    ("uras", "[surprised] Bembeyaz mı? O zaman kardan adamla saklambaç oynasa kimse bulamaz!"),
    ("ada", "[giggles] Ama kutup ayısının burnu siyah. Burnundan buluruz!"),
  ]),
  ("🐇", "Tavşan", [
    ("ada", "[happy] Tavşanlar karda zıp zıp zıplar. Bazılarının tüyü kışın beyaza döner!"),
    ("anne", "[gentle] Evet Ada. Böylece karda saklanabilirler. Ne akıllıca, değil mi?"),
    ("uras", "[excited] Hadi tavşan gibi zıplayalım! Bir, iki, üç, zıp!"),
  ]),
]
anim_scenes = CH[6]["scenes"]
extra = [dict(bg=W, cast=["anne", "ada", "uras"], show=dict(type="item", emoji=e, label=l), lines=ls) for e, l, ls in animals]
CH[6]["scenes"] = anim_scenes[:1] + extra + anim_scenes[1:]

# Yeni bölüm: Karda kimin ayak izi var? (şarkıdan önce)
footprints = dict(title="Karda Kimin Ayak İzi Var?", emoji="🐾", scenes=[
  dict(bg=W, cast=["baba", "ada", "uras"], show=dict(type="item", emoji="🐾", label="Ayak İzleri"), lines=[
    ("ada", "[whispering, curious] Şşşt! Bakın, karda minik minik izler var. Biri buradan geçmiş!"),
    ("uras", "[whispering] Kim geçmiş acaba? Hadi izleri takip edelim!"),
    ("baba", "[mysterious, playful] Yavaş yavaş, sessizce... İzler ağacın arkasına gidiyor."),
  ]),
  dict(bg=W, cast=["baba", "ada", "uras"], show=dict(type="choice", options=[
      dict(emoji="🐱", label="Kedi"), dict(emoji="🐦", label="Kuş"), dict(emoji="🐶", label="Köpek")], answer=0), lines=[
    ("baba", "[to the viewer] Bu izler kimin olabilir? Kedi mi, kuş mu, köpek mi? Sen ne dersin?", {"pause": 1.5}),
    ("uras", "[whispering] Üç... iki... bir..."),
    ("ada", "[delighted] Kedi! Miyav diyen tatlı bir kedi!", {"answer": True}),
    ("uras", "[laughs] Kedicik karda üşümüş! Hadi onu eve, sıcağa götürelim."),
    ("baba", "[warm] Çok güzel bir fikir. Hayvanlara yardım etmek çok güzel bir davranış."),
  ]),
])
CH.insert(7, footprints)

# Kapanışa ikinci şarkı tekrarı (aynı ses dosyası, ek maliyet yok) ve taşıt şarkısı
CH.insert(6, dict(title="Şarkı: Taşıtlar Karda", emoji="🎶", scenes=[
  dict(bg="road", snow=True, cast=["baba", "ada", "uras", "anne"], audio="song2.mp3", show=dict(type="song", float=["🚜", "🚌", "🚒", "🚑", "🚓"], lyrics=[
    "Kar küreme geliyor, vrrrm vrrrm", "Yolları açıyor, vrrrm vrrrm", "Okul otobüsü, düt düt düt", "Çocukları taşıyor, düt düt düt",
    "İtfaiye kırmızı, dii-daa dii-daa", "Ambulans koşuyor, viyuu viyuu", "Polis arabası, vuu vuu vuu", "Hep birlikte yardım ediyoruz!"])),
]))
CH.append(dict(title="Hep Birlikte: Kar Yağıyor Lapa Lapa", emoji="⛄", scenes=[
  dict(bg=W, cast=["baba", "ada", "uras", "anne"], audio="song.mp3", show=dict(type="song", float=["❄️", "⛄", "🧣", "🐧"], lyrics=[
    "Kar yağıyor lapa lapa", "Bembeyazdır her yer bak", "Bere, atkı, eldiven", "Hadi çıkalım dışarı",
    "Bir, iki, üç kartopu", "Kardan adam yapalım", "Havuç burnu turuncu", "Hep birlikte gülelim",
    "Kar yağıyor lapa lapa", "Pitişlerle oynayalım", "La la la la, lapa lapa", "Kış gününü sevelim!"])),
]))
# Shorts: kış hayvanları bölümü (indeks kaydı sonrası 7), bilmece sahnesi listede 4. sırada
EP["short"]["chapter"] = 7
EP["short"]["scenes"] = [4]
