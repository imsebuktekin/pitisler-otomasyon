# 24 Aralık 2026 (perşembe) — ÖĞRETİCİ: arabada güvenli yolculuk (Bremen tarzı 3B film; kullanıcı, 2026-12-23)
# KULLANICI TALİMATI (2026-12-23): "Yarınki videoyu yaptığımız son kurallar ve taslaklarla, verdiğin örnek video doğrultusunda yap."
#   Yani: 3B aile (gerçek boylar), onaylı ses ve vurgu, cümle arası 0,79 sn (build.py yapar), anlatılan her nesne sahnede, kapakta çakışma yok, 4 pekiştirme sorusu.
#   Kalan dersler için fikir: kapı ve cam (elini, başını dışarı çıkarma), sürücüyü rahatsız etmeme, arabadan kaldırım tarafından inme, parkta kapanış. Bölüm toplamı en fazla 3.000 kredi (şimdiye dek ~956).
# İLK ÜÇ BÖLÜM HAZIR (kullanıcı onayladı, sesleri audio/ içinde): c0, c1 ve c2 repliklerini DEĞİŞTİRME; devamını CH'ye ekle.
# Araba içi: @araba_ici (yandan kesit; surus=True, act="drive" = yolda) + oyuncularda otur=True; do içinde kemer=1 takar ("klik" sesi: "sfx": "klik").
# 2026-12-23: kullanıcı onayıyla hayvanların yerine 3B AİLE oynuyor; bölümün devamında da Uras, Ada ve Baba İbrahim'i kullan.
# Sıra: 0 URAS, 1 ADA, 2 BABA İBRAHİM, 3 araba (dıştan ya da kesit)
EP = dict(
  date="2026-12-24", kadro="aile",
  title="Arabaya Binerken Ne Yapmalıyız? 🚗 Klik! Emniyet Kemeri | Pitişler",
  intro_title="Arabada Güvenli Yolculuk",
  thumbnail=dict(style="masal", title="KLİK!|KEMER TAKILDI", bg="sehir", badge="{DK} DAKİKA • 4 SORU", badge_yer="sol", glow_x=.72,
                 scene=[dict(e="@araba", x=.20, y=.575, size=450, z=1), dict(e="@uras3", x=.468, ayak=.822, size=352, z=3, act="happy"), dict(e="@ada3", x=.612, ayak=.822, size=352, z=3, act="happy"),
                        dict(e="@anne3", x=.762, ayak=.822, size=352, z=2), dict(e="@baba3", x=.94, ayak=.822, size=352, z=2, flip=True)]),
  playlists=["aliskanliklar", "tasitlar"],
  description=dict(greeting_emoji="🚗", hook="Uras ile Ada arabayla parka gidiyor. Ama Uras kemerini takmayı unutmuş!", intro="Arabada güvenli yolculuğun kurallarını öğreniyoruz.",
    bullets=["🚗 Arabaya kaldırım tarafından bineriz", "💺 Çocuklar arkaya, kendi çocuk koltuğuna biner", "🔒 Klik! Emniyet kemeri"], question="❓ Kemer takınca hangi ses gelir?", method="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["pitişler", "emniyetkemeri", "okulöncesi"], tags=["emniyet kemeri", "arabada güvenlik", "çocuk koltuğu"],
)
CH = []
CH.append(dict(title="Parka Gidiyoruz", emoji="🚗", ara="Çocuklar arabaya hangi taraftan binmeli?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=[   # Baba İbrahim arabayı sürüyor; çocuklar kaldırım tarafında bekliyor
      dict(e="@uras3", x=.60, y=.80, size=520, flip=True), dict(e="@ada3", x=.76, y=.80, size=433, flip=True), dict(e="@araba", x=-.3, y=.75, size=640)]), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün arabada *güvenle* yolculuk yapmayı öğreneceğiz!", {"do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[happy] Uras ile Ada parka gidiyor! İşte, Baba İbrahim'in kırmızı arabası geldi.", {"cam": "genis", "gorsel_yok": "Baba İbrahim arabanın içinde", "do": {2: dict(act="drive", to=.20, dur=3.0), 1: dict(act="happy", bekle=2.6), 0: dict(act="happy", bekle=2.6)}}),
    ("anne", "[curious] Arabaya hangi taraftan bineriz? [slowly] Her zaman *kaldırım* tarafından!", {"cam": "genis", "do": {2: dict(act="idle"), 0: dict(act="walk", to=.48, dur=2.6), 1: dict(act="walk", to=.65, dur=2.6)}}),
  ]),
]))
def ici(**ek):
    A = [dict(e="@uras3", x=.325, y=.3, z=-2.6, yuk=1.09, size=307, otur=True), dict(e="@ada3", x=.468, y=.3, z=-2.6, yuk=1.09, size=256, otur=True, kemer=1),
         dict(e="@baba3", x=.607, y=.3, z=-2.6, yuk=1.035, size=460, otur=True, kemer=1), dict(e="@araba_ici", x=.5, y=.8, z=-2.6, yuk=.085, size=1347, surus=True)]
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
CH.append(dict(title="Çocuklar Arkaya Biner", emoji="🚙", ara="Çocuklar arabada neden arka koltukta oturmalı?", scenes=[   # kullanıcı isteği, 2026-12-23
  dict(bg="sehir", show=dict(type="story", actors=ici(_2=dict(x=.90, y=.80, z=-1.3, yuk=0, otur=False, kemer=0, flip=True))), lines=[   # Baba İbrahim dışarıda, ön koltuk boş
    ("anne", "[playful] Uras hop diye ön koltuğa geçti! [excited] Ben *önde* oturacağım! [warmly] dedi Uras.", {"cam": "genis", "zoom": 1.5, "do": {0: dict(act="happy", to=.607, dur=1.3, hop=1, say="Ben önde!")}}),
    ("anne", "[gasps] Dur Uras! [warmly] dedi Baba İbrahim. [slowly] Çocuklar arabada *arkaya* biner.", {"cam": "yakin", "do": {2: dict(act="talk", say="Çocuklar arkaya!"), 0: dict(act="idle", flip=False)}}),
    ("anne", "[curious] Peki neden? [warmly] Çünkü çocuklar için en *güvenli* yer, arka koltuktur.", {"cam": "yakin", "do": {1: dict(act="happy", bekle=1.4)}}),
    ("anne", "[excited] Hop! Uras arkaya, kendi çocuk koltuğuna geçti.", {"cam": "genis", "zoom": 1.5, "do": {0: dict(act="happy", to=.325, dur=1.4, hop=1, face="right")}}),
  ]),
  dict(bg="sehir", show=dict(type="story", actors=ici()), lines=[
    ("anne", "[curious] Önde kim oturur? Baba İbrahim! [playful] Arkada kim oturur? *Çocuklar!*", {"cam": "genis", "zoom": 1.7, "do": {2: dict(act="happy", bekle=1.2, sure=2.0), 0: dict(act="happy", bekle=3.5), 1: dict(act="happy", bekle=3.5)}}),
    ("anne", "[happy] Sen de söyle! Çocuklar arkada oturur!", {"cam": "genis", "zoom": 1.6, "pause": 1.3, "do": {2: dict(act="idle"), 0: dict(act="happy"), 1: dict(act="happy", say="Çocuklar arkada!")}}),
  ]),
]))
CH.append(dict(title="Klik! Kemer Takıldı", emoji="💺", ara="Emniyet kemeri nasıl takılır?", scenes=[
  dict(bg="sehir", show=dict(type="story", actors=ici()), lines=[
    ("anne", "[warmly] Uras ile Ada *arka* tarafa, kendi koltuklarına oturdu.", {"cam": "genis", "zoom": 1.7, "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[gasps] Dur bakalım! Uras'ın kemeri *açık* kalmış!", {"cam": "yakin", "do": {0: dict(act="sad"), 1: dict(act="idle")}}),
    ("anne", "[whispers] Kemerini çek... [curious] yuvasına tak... [excited] *klik!*", {"cam": "yakin", "sfx": "klik", "sfx_at": 2.72, "do": {0: dict(act="idle", kemer=1, bekle=.55, kemer_sn=2.2)}}),
    ("anne", "[playful] Klik! Kemerimi taktım! [warmly] dedi Uras.", {"cam": "yakin", "do": {0: dict(act="happy", say="Klik!")}}),
    ("anne", "[deep voice] Kemerler takılmadan araba gitmez! [warmly] dedi Baba İbrahim.", {"do": {2: dict(act="talk", say="Kemerler tamam mı?")}}),
    ("anne", "[whispers] Bir... [excited] iki... [shouting] *üç!* [happy] Haydi, yola çıkıyoruz!", {"cam": "genis", "zoom": 1.75, "do": {i: dict(act="happy", bekle=1.35) for i in range(3)}}),
    ("anne", "[excited] Kemerler takılı, yolculuk güvenli! Parka gidiyoruz!", {"cam": "genis", "zoom": 1.6, "do": {3: dict(act="drive"), 0: dict(act="happy"), 1: dict(act="happy", say="Yaşasın!")}}),
  ]),
]))
EP["chapters"] = CH
EP["short"] = dict(chapter=2, scenes=[0], hook="KLİK!|KEMER TAKILDI", cover=dict(who="uras", word="KLİK!", color="#F7941D", hero="@araba"), title="Klik! Kemer Takıldı 🚗 #shorts",
  description=dict(greeting_emoji="🚗", hook="Uras kemerini unuttu!", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."), hashtags=["shorts", "pitişler"])
