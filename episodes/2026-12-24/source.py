# 24 Aralık 2026 (perşembe) — ÖĞRETİCİ: arabada güvenli yolculuk (Bremen tarzı 3B film; kullanıcı, 2026-12-23)
# KULLANICI TALİMATI (2026-12-23): "Yarınki videoyu yaptığımız son kurallar ve taslaklarla, verdiğin örnek video doğrultusunda yap."
#   Yani: 3B aile (gerçek boylar), onaylı ses ve vurgu, cümle arası 0,79 sn (build.py yapar), anlatılan her nesne sahnede, kapakta çakışma yok, 4 pekiştirme sorusu.
#   Kalan dersler için fikir: kapı ve cam (elini, başını dışarı çıkarma), sürücüyü rahatsız etmeme, arabadan kaldırım tarafından inme, parkta kapanış. Bölüm toplamı en fazla 3.000 kredi (şimdiye dek ~956).
# İLK ÜÇ BÖLÜM HAZIR (kullanıcı onayladı, sesleri audio/ içinde): c0, c1 ve c2 repliklerini DEĞİŞTİRME; devamını CH'ye ekle.
# YENİ KURALLAR (kullanıcı, 2026-12-24): CLAUDE.md KANAL PAKETİ geçerli: başlık, kapak ve kış kıyafeti HAZIR; yeni bölümlerde veda yok, arkaya eski öyküleri make_episode.py ekler, READY'den önce DENETÇİ (docs/GUNLUK_GOREV.md).
# Araba içi: @araba_ici (yandan kesit; surus=True, act="drive" = yolda) + oyuncularda otur=True; do içinde kemer=1 takar ("klik" sesi: "sfx": "klik").
# 2026-12-23: kullanıcı onayıyla hayvanların yerine 3B AİLE oynuyor; bölümün devamında da Uras, Ada ve Baba'yı kullan.
# Sıra: 0 URAS, 1 ADA, 2 BABA, 3 araba (dıştan ya da kesit)
EP = dict(
  date="2026-12-24", kadro="aile",
  title="Emniyet Kemeri Nasıl Takılır? 🚗 Klik! Uras Unuttu | Pitişler", arama="emniyet kemeri nasıl takılır",   # aranan cümle (tools/arama.py, 2026-12-24); en çok 62 karakter
  intro_title="Arabada Güvenli Yolculuk",
  # Kapak (yeni kurallar, 2026-12-24): gerçek film karesi (kemer takılma anı), 3 kelimelik arama sorgusu; Ada-Uras amblemi, süre etiketi ve canlı renk kendiliğinden
  thumbnail=dict(style="masal", title="KEMER NASIL|TAKILIR?", bg="sehir", badge="{DK} DAKİKA", badge_yer="sol", kare=dict(replik="c2s0l3", ek=.6)),
  playlists=["dikkat", "aliskanliklar", "tasitlar"],
  description=dict(greeting_emoji="🚗",
    hook="Uras ile Ada arabayla parka gidiyor. Ama Uras önce ön koltuğa geçiyor, sonra kemerini takmayı unutuyor! Arabada güvenli yolculuğun kurallarını birlikte öğreniyoruz.",
    intro="Anne anlatıyor; Uras, Ada ve Baba arabada güvenli yolculuğu gösteriyor: kaldırım tarafından bin, arkada otur, kemerini tak, elini içeride tut, sürücüyü rahatsız etme, araba durunca in.",
    bullets=["🚗 Arabaya kaldırım tarafından bineriz", "💺 Çocuklar arkaya, kendi çocuk koltuğuna biner", "🔒 Klik! Emniyet kemeri her yolculukta takılır",
             "🪟 Elimizi ve başımızı dışarı çıkarmayız", "🛣️ Sürücüyü rahatsız etmeyiz, o yola bakar", "🚸 Araba tam durunca, kaldırım tarafından ineriz",
             "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!"],
    question="❓ Kemer takınca hangi ses gelir?",
    method="Her kural önce bir hatayla başlar (Uras önde oturmak ister, kemerini unutur, yüksek sesle bağırır), Baba nazikçe doğrusunu gösterir, Anne kuralı yavaş ve tek vurguyla söyler. Sonda dört soruyla tekrar edilir.",
    parent_note="Video 2-5 yaş için hazırlandı. Bir sonraki araba yolculuğunda çocuğunuza 'Klik sesi geldi mi?' diye sorun ve kemerini kendisinin takmasına izin verin; çocuk koltuğunu ve kemer ayarını her zaman bir büyük kontrol etmeli. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "emniyetkemeri", "arabadagüvenlik", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["emniyet kemeri", "emniyet kemeri nasıl takılır", "arabada güvenlik", "çocuk koltuğu", "çocuklar arabada nerede oturur",
        "arabada güvenli yolculuk", "trafik kuralları çocuklar için", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
CH.append(dict(title="Parka Gidiyoruz", emoji="🚗", ara="Çocuklar arabaya hangi taraftan binmeli?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=[   # Baba arabayı sürüyor; çocuklar kaldırım tarafında bekliyor
      dict(e="@uras3", x=.60, y=.80, size=520, flip=True), dict(e="@ada3", x=.76, y=.80, size=433, flip=True), dict(e="@araba", x=-.3, y=.75, size=640)]), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün arabada *güvenle* yolculuk yapmayı öğreneceğiz!", {"do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Uras ile Ada parka gidiyor! İşte, Baba'nın kırmızı arabası geldi.", {"cam": "genis", "gorsel_yok": "Baba arabanın içinde", "do": {2: dict(act="drive", to=.20, dur=3.0), 1: dict(act="happy", bekle=2.6), 0: dict(act="happy", bekle=2.6)}}),
    ("anne", "[curious] Arabaya hangi taraftan bineriz? [slowly] Her zaman *kaldırım* tarafından!", {"cam": "genis", "do": {2: dict(act="idle"), 0: dict(act="walk", to=.48, dur=2.6), 1: dict(act="walk", to=.65, dur=2.6)}}),
  ]),
]))
def ici(**ek):
    A = [dict(e="@uras3", x=.325, y=.3, z=-2.6, yuk=1.09, size=307, otur=True), dict(e="@ada3", x=.468, y=.3, z=-2.6, yuk=1.09, size=256, otur=True, kemer=1),
         dict(e="@baba3", x=.607, y=.3, z=-2.6, yuk=1.035, size=460, otur=True, kemer=1), dict(e="@araba_ici", x=.5, y=.8, z=-2.6, yuk=.085, size=1347, surus=True)]
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
CH.append(dict(title="Çocuklar Arkaya Biner", emoji="🚙", ara="Çocuklar arabada neden arka koltukta oturmalı?", scenes=[   # kullanıcı isteği, 2026-12-23
  dict(bg="sehir", show=dict(type="story", actors=ici(_2=dict(x=.90, y=.80, z=-1.3, yuk=0, otur=False, kemer=0, flip=True))), lines=[   # Baba dışarıda, ön koltuk boş
    ("anne", "[playful] Uras hop diye ön koltuğa geçti! [excited] Ben *önde* oturacağım! [warmly] dedi Uras.", {"cam": "genis", "zoom": 1.5, "do": {0: dict(act="happy", to=.607, dur=1.3, hop=1, say="Ben önde!")}}),
    ("anne", "[gasps] Dur Uras! [warmly] dedi Baba. [slowly] Çocuklar arabada *arkaya* biner.", {"cam": "yakin", "do": {2: dict(act="talk", say="Çocuklar arkaya!"), 0: dict(act="idle", flip=False)}}),
    ("anne", "[curious] Peki neden? [warmly] Çünkü çocuklar için en *güvenli* yer, arka koltuktur.", {"cam": "yakin", "do": {1: dict(act="happy", bekle=1.4)}}),
    ("anne", "[excited] Hop! Uras arkaya, kendi çocuk koltuğuna geçti.", {"cam": "genis", "zoom": 1.5, "do": {0: dict(act="happy", to=.325, dur=1.4, hop=1, face="right")}}),
  ]),
  dict(bg="sehir", show=dict(type="story", actors=ici()), lines=[
    ("anne", "[curious] Önde kim oturur? Baba! [playful] Arkada kim oturur? *Çocuklar!*", {"cam": "genis", "zoom": 1.7, "do": {2: dict(act="happy", bekle=1.2, sure=2.0), 0: dict(act="happy", bekle=3.5), 1: dict(act="happy", bekle=3.5)}}),
    ("anne", "[happy] Sen de söyle! Çocuklar arkada oturur!", {"cam": "genis", "zoom": 1.6, "pause": 1.3, "do": {2: dict(act="idle"), 0: dict(act="happy"), 1: dict(act="happy", say="Çocuklar arkada!")}}),
  ]),
]))
CH.append(dict(title="Klik! Kemer Takıldı", emoji="💺", ara="Emniyet kemeri nasıl takılır?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=ici()), lines=[
    ("anne", "[warmly] Uras ile Ada *arka* tarafa, kendi koltuklarına oturdu.", {"cam": "genis", "zoom": 1.7, "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[gasps] Dur bakalım! Uras'ın kemeri *açık* kalmış!", {"cam": "yakin", "do": {0: dict(act="sad"), 1: dict(act="idle")}}),
    ("anne", "[whispers] Kemerini çek... [curious] yuvasına tak... [excited] *klik!*", {"cam": "yakin", "sfx": "klik", "sfx_at": 2.72, "do": {0: dict(act="idle", kemer=1, bekle=.55, kemer_sn=2.2)}}),
    ("anne", "[playful] Klik! Kemerimi taktım! [warmly] dedi Uras.", {"cam": "yakin", "do": {0: dict(act="happy", say="Klik!")}}),
    ("anne", "[deep voice] Kemerler takılmadan araba gitmez! [warmly] dedi Baba.", {"do": {2: dict(act="talk", say="Kemerler tamam mı?")}}),
    ("anne", "[whispers] Bir... [excited] iki... [shouting] *üç!* [happy] Haydi, yola çıkıyoruz!", {"cam": "genis", "zoom": 1.75, "do": {i: dict(act="happy", bekle=1.35) for i in range(3)}}),
    ("anne", "[excited] Kemerler takılı, yolculuk güvenli! Parka gidiyoruz!", {"cam": "genis", "zoom": 1.6, "do": {3: dict(act="drive"), 2: dict(act="idle"), 0: dict(act="happy"), 1: dict(act="happy", say="Yaşasın!")}}),
  ]),
]))

# ---- Devam (sabah görevi, 2026-12-24): cam, sürücü, güvenle inme, 4 soru, kısa özet (veda yok; arkaya eski öyküler eklenir) ----
CH.append(dict(title="Elimizi Camdan Çıkarmayız", emoji="🪟", ara="Çocuklar arabada elini camdan çıkarır mı?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=ici(_0=dict(kemer=1))), lines=[
    ("anne", "[happy] Vın vın! Araba yolda gidiyor. Ada *pencereden* dışarı baktı.", {"cam": "genis", "zoom": 1.6, "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 1: dict(act="happy")}}),
    ("anne", "[curious] Ada elini dışarı uzatmak istedi. [gasps] Dur Ada! [warmly] dedi Baba.", {"cam": "genis", "zoom": 1.6, "do": {3: dict(act="drive"), 1: dict(act="idle"), 2: dict(act="idle", face="right")}}),
    ("anne", "[slowly] Araba giderken elimizi ve başımızı *dışarı* çıkarmayız.", {"cam": "yakin", "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 1: dict(act="sad")}}),
    ("anne", "[playful] Ada ellerini dizine koydu. Dışarıya *sadece* bakarız! [warmly] dedi Ada.", {"cam": "yakin", "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 1: dict(act="happy")}}),
  ]),
]))
CH.append(dict(title="Baba Yola Bakıyor", emoji="🛣️", ara="Arabada çocuklar sürücüyü neden rahatsız etmemeli?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=ici(_0=dict(kemer=1))), lines=[
    ("anne", "[mischievously] Uras birden *çok* yüksek sesle bağırdı. Hey! Hey!", {"cam": "yakin", "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 0: dict(act="happy", say="Hey! Hey!")}}),
    ("anne", "[whispers] Ama Baba arabayı sürüyordu... [slowly] Sürücünün *yola* bakması gerekir.", {"cam": "genis", "zoom": 1.6, "do": {3: dict(act="drive"), 2: dict(act="idle", face="right"), 0: dict(act="idle")}}),
    ("anne", "[warmly] Araba giderken bağırmayız, sürücüyü rahatsız etmeyiz.", {"cam": "genis", "zoom": 1.6, "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 0: dict(act="sad")}}),
    ("anne", "[whispers] Uras sesini kıstı. [happy] Kardeşiyle *sessizce* el çırptı.", {"cam": "yakin", "do": {2: dict(act="idle", face="right"), 3: dict(act="drive"), 0: dict(act="happy"), 1: dict(act="happy")}}),
  ]),
]))
CH.append(dict(title="Güvenle İneriz", emoji="🚸", ara="Çocuklar arabadan nasıl güvenle iner?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=[dict(e="@uras3", x=.47, y=.80, size=520, hidden=True), dict(e="@ada3", x=.47, y=.80, size=433, hidden=True),
       dict(e="@baba3", x=.47, y=.80, size=700, hidden=True), dict(e="@araba", x=-.3, y=.76, size=980)]), lines=[
    ("anne", "[excited] Ve işte park! Araba yavaşladı ve *durdu*.", {"cam": "genis", "do": {3: dict(act="drive", to=.26, dur=3.0)}}),
    ("anne", "[curious] Hemen inelim mi? [slowly] Önce araba *tam* durur, büyüğümüz tamam der.", {"cam": "genis", "do": {3: dict(act="idle")}}),
    ("anne", "[deep voice] Tamam çocuklar, inebilirsiniz! [warmly] dedi Baba.", {"cam": "genis", "do": {2: dict(enter=1, act="talk", to=.55, dur=1.2, say="Tamam!")}}),
    ("anne", "[warmly] Uras ile Ada *kaldırım* tarafından, Baba'nın elini tutarak indi.", {"cam": "genis", "do": {0: dict(enter=1, act="walk", to=.66, dur=1.4), 1: dict(enter=1, act="walk", to=.79, dur=1.8), 2: dict(act="idle")}}),
    ("anne", "[whispers] Bir... [excited] iki... [shouting] *üç!* [happy] Hep birlikte parka!", {"cam": "genis", "do": {i: dict(act="happy", bekle=1.4) for i in range(3)}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6, "do": {2: dict(act="idle", face="right")}})
def soru(lines):   # soru sahnesi araba içinde: cevap veren çocuk ekranda (kullanıcı kuralı: konuşan görünür; 2B ailenin kışlığı yok)
    return dict(bg="sehir", show=dict(type="story", actors=ici(_0=dict(kemer=1))), lines=lines)
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Arabada güvenlik kuralları nelerdir?", scenes=[
  soru([
    ("anne", "[excited] Şimdi sıra sende! Sana *dört* soru soracağım. Hazır mısın?", {"cam": "genis", "zoom": 1.6, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="idle", face="right")}}),
    ("anne", "[curious] Çocuklar nerede oturur? Önde mi, arkada mı?", {"pause": 3.0, "cam": "genis", "zoom": 1.6, "do": {0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle", face="right")}}),
    CD,
    ("ada", "[excited] Arkada!", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Arkada!")}}),
    ("anne", "[happy] Bravo! Çocuklar *arkada* oturur.", {"cam": "genis", "zoom": 1.6, "do": {0: dict(act="happy"), 1: dict(act="happy"), 2: dict(act="idle", face="right")}}),
  ]),
  soru([
    ("anne", "[curious] Kemerimizi takınca hangi ses gelir? Bum mu, klik mi?", {"pause": 3.0, "cam": "genis", "zoom": 1.6, "do": {0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle", face="right")}}),
    CD,
    ("uras", "[playful] Klik!", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Klik!")}}),
    ("anne", "[excited] Aferin! Klik! Kemer *takıldı*.", {"cam": "genis", "zoom": 1.6, "do": {0: dict(act="happy"), 2: dict(act="idle", face="right")}}),
  ]),
  soru([
    ("anne", "[curious] Yolculukta elimizi pencereden çıkarır mıyız?", {"pause": 3.0, "cam": "genis", "zoom": 1.6, "do": {0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle", face="right")}}),
    CD,
    ("ada", "[warmly] Çıkarmayız!", {"answer": True, "cam": "yakin", "do": {1: dict(act="happy", say="Çıkarmayız!")}}),
    ("anne", "[slowly] Doğru! Elimizi *içeride* tutarız.", {"cam": "genis", "zoom": 1.6, "do": {1: dict(act="happy"), 2: dict(act="idle", face="right")}}),
  ]),
  soru([
    ("anne", "[curious] İnerken hangi taraftan ineriz? Kaldırım mı, yol mu?", {"pause": 3.0, "cam": "genis", "zoom": 1.6, "do": {0: dict(act="idle"), 1: dict(act="idle"), 2: dict(act="idle", face="right")}}),
    CD,
    ("uras", "[excited] Kaldırım!", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Kaldırım!")}}),
    ("anne", "[excited] *Dört* soruyu da bildin. Aferin sana!", {"cam": "genis", "zoom": 1.6, "do": {0: dict(act="happy", bekle=1.0), 1: dict(act="happy", bekle=1.0), 2: dict(act="idle", face="right")}}),
  ]),
]))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Arabada güvenli yolculuk için neler yapılır?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=ici(_0=dict(kemer=1))), lines=[
    ("anne", "[warmly] Kaldırımdan bineriz, çocuklar arkada oturur, kemer klik diye takılır.", {"cam": "genis", "zoom": 1.6, "do": {2: dict(act="idle", face="right"), 0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[slowly] Elimizi içeride tutarız, sürücüyü rahatsız etmeyiz. [happy] *Güvenli* yolculuk!", {"cam": "genis", "zoom": 1.7, "do": {0: dict(act="happy", bekle=2.0), 1: dict(act="happy", bekle=2.0), 2: dict(act="idle", face="right")}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=2, scenes=[0], hook="EYVAH!|KEMER AÇIK", cover=dict(who="uras", word="KLİK!", color="#F7941D", hero="@araba"), title="Klik! Kemer Takıldı 🚗 #shorts",
  description=dict(greeting_emoji="🚗", hook="Uras kemerini unuttu!", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."), hashtags=["shorts", "pitişler"])
