# 28 Aralık 2026 (pazartesi) — RENK SERİSİ: Sebzeler ve Renkler, Uras yeşili neden sevmiyor? (docs/RENK_SERISI.md senaryosu, aynen)
# Mekân mutfak; sebzeler konuşur, yenirken gösterilmez: tencereye "havuza atlar gibi" girer (exit). Kredi: tasarruf (kalan ~3.800, yenilemeye 3 gün).
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_2026-12-28.json")))
EP = dict(
  date="2026-12-28", kadro="aile",
  title="Sebzeler ve Renkler 🥦 Uras Yeşili Neden Sevmiyor? | Pitişler", arama="sebzeler ve renkler",
  intro_title="Sebzeler ve Renkler",
  thumbnail=_KAPAK,
  playlists=["renkler", "meyve_sebze", "aliskanliklar"],
  description=dict(greeting_emoji="🥦",
    hook="Uras yeşil yemiyor! Brokoli çok üzülüyor. Kırmızı domates, turuncu havuç ve mor patlıcan yardıma koşuyor.",
    intro="Anne anlatıyor; sebzeler Uras'la renk saklambacı oynuyor, sonra rengârenk bir çorba için tencereye atlıyor. Uras yeşili ilk kez deniyor.",
    bullets=["🍅 Domates kırmızı", "🥕 Havuç turuncu", "🍆 Patlıcan mor", "🥦 Brokoli yeşil",
             "🥄 Yeni bir yemeğin önce tadına bakarız", "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!"],
    question="❓ Senin en sevdiğin sebze hangi renk?",
    method="Öykü bir sorunla başlar (Uras yeşil yemiyor); her sebze rengi söylenince sahneye gelir, renk saklambacıyla tekrar edilir. Sonda dört soru.",
    parent_note="Video 2-5 yaş için hazırlandı. Sofrada sebzelerin rengini birlikte söyleyin ve çocuğunuzdan yalnız bir kaşık denemesini isteyin; zorlamayın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["pitişler", "sebzelerverenkler", "renkleriöğreniyorum", "okulöncesi", "eğiticivideo", "çocukvideoları"],
  tags=["sebzeler ve renkler", "renkleri öğreniyorum", "sebzeleri öğreniyorum", "çocuklar için sebzeler", "brokoli",
        "çocuk sebze yemiyor", "renkler", "eğitici çizgi film", "2-5 yaş eğitici video", "pitişler", "ada ve uras"],
)
CH = []
# Sıra: 0 URAS, 1 ANNE, 2 brokoli, 3 domates, 4 havuç, 5 patlıcan, 6 tencere, 7 kaşık (Uras'ın elinde)
def mutfak(**ek):
    A = [dict(e="@uras3", x=.25, y=.80, size=520, face="right"), dict(e="@anne3", x=.83, y=.80, size=715, face="left"),
         dict(e="@brokoli", x=.37, y=.84, size=200), dict(e="@domates", x=.45, y=.84, size=160, hidden=True),
         dict(e="@sebze_havuc", x=.64, y=.84, size=190, hidden=True), dict(e="@patlican", x=.72, y=.84, size=180, hidden=True),
         dict(e="@tencere", x=.54, y=.86, size=295), dict(e="🥄", size=90, hidden=True, tut=0, tut_yuk=.40, tut_ileri=.28)]
    for k, v in ek.items(): A[int(k[1:])].update(v)
    return A
CH.append(dict(title="Yeşil Olmaz!", emoji="🥦", ara="Çocuklar neden sebze yemek istemez?", scenes=[
  dict(bg="mutfak", show=dict(type="story", actors=mutfak()), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün sebzelerle *renkleri* öğreneceğiz!", {"cam": "genis", "do": {0: dict(act="happy"), 1: dict(act="happy")}}),
    ("anne", "[curious] Mutfakta çorba pişecek. Ama Uras kollarını kavuşturmuş.", {"cam": "genis", "do": {0: dict(act="sad"), 1: dict(act="idle")}}),
    ("uras", "[sad] Ben *yeşil* yemem!", {"cam": "yakin", "do": {0: dict(act="sad", say="Yeşil yemem!")}}),
    ("anne", "[gasps] Bunu duyan brokoli zıpladı! [sad] Beni neden sevmiyorsun? dedi brokoli.", {"cam": "genis", "do": {2: dict(act="sad", hop=1, say="Beni neden sevmiyorsun?")}}),
    ("anne", "[softly] Uras hiç yeşil sebze *denememişti* ki...", {"cam": "genis", "do": {2: dict(act="sad"), 0: dict(act="idle")}}),
  ]),
]))
CH.append(dict(title="Renkler Yardıma Koşuyor", emoji="🍅", ara="Hangi sebze hangi renktir?", scenes=[   # Shorts bu sahneden: dikey kadrajda yüzler kesilmesin diye herkes biraz sağda
  dict(bg="mutfak", show=dict(type="story", actors=mutfak(_0=dict(x=.33), _2=dict(x=.43), _3=dict(x=.51), _6=dict(x=.60), _4=dict(x=.70), _5=dict(x=.78), _1=dict(x=.95, hidden=True))), lines=[
    ("anne", "[playful] Arkadaşlar, bana yardım edin! dedi brokoli.", {"cam": "genis", "do": {2: dict(act="talk", say="Yardım edin!")}}),
    ("anne", "[excited] Tıp tıp tıp! *Kırmızı* domates yuvarlana yuvarlana geldi.", {"cam": "genis", "do": {3: dict(enter=1, x=.46, act="walk", to=.51, dur=1.2, bekle=.9), 2: dict(act="idle")}}),
    ("anne", "[happy] Hop hop hop! *Turuncu* havuç zıplaya zıplaya geldi.", {"cam": "genis", "do": {4: dict(enter=1, act="happy", hop=1, bekle=.8)}}),
    ("anne", "[whispers] Peki bu kim? [excited] *Mor* patlıcan!", {"cam": "genis", "do": {5: dict(enter=1, act="happy", bekle=1.2)}}),
    ("anne", "[curious] Kırmızı, turuncu, mor... Hangi renk *eksik*?", {"cam": "genis", "do": {3: dict(act="idle"), 4: dict(act="idle"), 5: dict(act="idle")}}),
    ("uras", "[curious] Yeşil mi?", {"cam": "yakin", "do": {0: dict(act="idle", say="Yeşil mi?")}}),
    ("anne", "[happy] Evet! Yeşil olmazsa takım tamamlanmaz! dedi domates.", {"cam": "genis", "do": {3: dict(act="talk", say="Yeşil de gel!"), 2: dict(act="happy", hop=1)}}),
  ]),
]))
CH.append(dict(title="Renk Saklambacı", emoji="🙈", ara="Sebzelerle renkler nasıl öğrenilir?", scenes=[
  dict(bg="mutfak", show=dict(type="story", actors=mutfak(_3=dict(hidden=False), _4=dict(hidden=False), _5=dict(hidden=False))), lines=[
    ("anne", "[mischievously] Sebzeler Uras'la bir oyun oynadı: saklambaç!", {"cam": "genis", "gorsel_yok": "sebzeler saklanıyor", "do": {3: dict(exit=1, bekle=1.6), 4: dict(exit=1, bekle=1.9), 5: dict(exit=1, bekle=2.2), 0: dict(act="happy")}}),
    ("anne", "[curious] Kırmızı sebze, neredesin? [excited] Domates hop diye çıktı!", {"cam": "genis", "do": {3: dict(enter=1, act="happy", hop=1, bekle=2.0)}}),
    ("anne", "[curious] Turuncu sebze, neredesin? [playful] Havuç kıkırdayarak çıktı.", {"cam": "genis", "do": {4: dict(enter=1, act="happy", hop=1, bekle=1.9)}}),
    ("anne", "[whispers] Mor sebze, neredesin? [excited] İşte patlıcan!", {"cam": "genis", "do": {5: dict(enter=1, act="happy", hop=1, bekle=1.7)}}),
    ("anne", "[warmly] Senin üstünde bu renklerden biri var mı? *Göster!*", {"cam": "genis", "pause": 1.5, "do": {0: dict(act="happy", hop=1), 3: dict(act="idle"), 4: dict(act="idle"), 5: dict(act="idle")}}),
  ]),
]))
CH.append(dict(title="Rengârenk Çorba", emoji="🍲", ara="Çocuğa brokoli nasıl sevdirilir?", scenes=[
  dict(bg="mutfak", show=dict(type="story", actors=mutfak(_3=dict(hidden=False), _4=dict(hidden=False), _5=dict(hidden=False))), lines=[
    ("anne", "[happy] Şimdi çorba zamanı. Kırmızı domates tencereye *atladı!*", {"cam": "genis", "do": {3: dict(act="happy", hop=1, to=.54, dur=1.0, bekle=1.0, exit=1), 1: dict(act="happy")}}),
    ("anne", "[playful] Turuncu havuç da atladı. Mor patlıcan da!", {"cam": "genis", "do": {4: dict(act="happy", hop=1, to=.54, dur=.9, exit=1), 5: dict(act="happy", hop=1, to=.54, dur=.9, bekle=1.9, exit=1)}}),
    ("anne", "[sad] Brokoli kenarda tek başına kaldı.", {"cam": "genis", "do": {2: dict(act="sad")}}),
    ("uras", "[softly] Gel brokoli, sen de gel!", {"cam": "yakin", "do": {0: dict(act="happy", say="Sen de gel!")}}),
    ("anne", "[excited] Brokoli sevinçle havalandı ve... *hop!* Tencereye girdi.", {"cam": "genis", "do": {2: dict(act="happy", hop=1, to=.54, dur=1.3, exit=1, bekle=1.6)}}),
    ("anne", "[curious] Uras bir kaşık aldı. Durdu, düşündü...", {"cam": "yakin", "do": {7: dict(enter=1), 0: dict(act="walk", to=.42, dur=1.4)}}),
    ("uras", "[excited] Mmm! Yeşil *çok güzelmiş!*", {"cam": "yakin", "gorsel_yok": "brokoli tencerede, çorbada", "do": {0: dict(act="happy", hop=1, say="Çok güzelmiş!")}}),
    ("anne", "[warmly] Tadına bakmadan bilemeyiz. Bir kaşık *denemek* yeter.", {"cam": "genis", "do": {1: dict(act="happy"), 0: dict(act="happy")}}),
  ]),
]))
CD = ("anne", "[whispers] Üç... iki... bir...", {"pause": 0.6})
def kart(opts, ans, lines, konu=None):   # soru kartı: karlı arka plan (kar yağışı kartı canlı tutar; mutfakta donuk kalır); konu = sorulan sebze kartın üstünde
    return dict(bg="winter", cast=[], show=dict(type="choice", options=opts, answer=ans, **({"konu": konu} if konu else {})), lines=lines)
def masada(lines, **ek):   # sebzeler çorbada (gizli); cevaplanan sebze tencereden hop diye çıkar
    return dict(bg="mutfak", show=dict(type="story", actors=mutfak(_0=dict(x=.40), _2=dict(x=.54), _3=dict(x=.54), _4=dict(x=.54), _5=dict(x=.54), **ek)), lines=lines)
CIK = lambda x: dict(enter=1, act="happy", hop=1, to=x, dur=.8)
CH.append(dict(title="Hadi Bakalım: 4 Soru!", emoji="🧠", ara="Sebzeler hangi renktir?", scenes=[
  kart([dict(emoji="🔴", label="Kırmızı"), dict(emoji="🔵", label="Mavi")], 0, konu="@domates", lines=[
    ("anne", "[excited] Şimdi sıra sende! Sana *dört* soru soracağım. Hazır mısın?", {"gorsel_yok": "soru kartı"}),
    ("anne", "[curious] Domates ne renk? Kırmızı mı, mavi mi?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  masada([
    ("uras", "[excited] *Kırmızı!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Kırmızı!"), 3: CIK(.66)}}),
    ("anne", "[happy] Bravo! Domates *kırmızı*.", {"cam": "genis", "do": {3: dict(act="happy", hop=1)}})]),
  kart([dict(emoji="🍆", label="Patlıcan"), dict(emoji="🥕", label="Havuç")], 1, [
    ("anne", "[curious] Turuncu sebze hangisi? Patlıcan mı, havuç mu?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  masada([
    ("uras", "[playful] *Havuç!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Havuç!"), 4: CIK(.66)}}),
    ("anne", "[excited] Aferin! Havuç *turuncu*.", {"cam": "genis", "do": {4: dict(act="happy", hop=1)}})]),
  kart([dict(emoji="🟢", label="Yeşil"), dict(emoji="🟣", label="Mor")], 0, konu="@brokoli", lines=[
    ("anne", "[curious] Brokoli ne renk? Yeşil mi, mor mu?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  masada([
    ("uras", "[happy] *Yeşil!*", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Yeşil!"), 2: CIK(.66)}}),
    ("anne", "[slowly] Doğru! Brokoli *yeşil*.", {"cam": "genis", "do": {2: dict(act="happy", hop=1)}})]),
  kart([dict(emoji="🏃", label="Kaçarız"), dict(emoji="🥄", label="Tadına bakarız")], 1, [
    ("anne", "[curious] Yeni bir yemeği ne yaparız? Kaçar mıyız, tadına mı bakarız?", {"pause": 3.0, "gorsel_yok": "soru kartı"}),
    CD]),
  masada([
    ("uras", "[excited] Tadına bakarız!", {"answer": True, "cam": "yakin", "do": {0: dict(act="happy", say="Tadına bakarız!"), 7: dict(enter=1)}}),
    ("anne", "[excited] *Dört* soruyu da bildin. Aferin sana!", {"cam": "genis", "do": {0: dict(act="happy", hop=1), 1: dict(act="happy")}})]),
]))
CH.append(dict(title="Bugün Neler Öğrendik?", emoji="⭐", ara="Sebzelerin renkleri nelerdir?", scenes=[
  masada([
    ("anne", "[warmly] Domates *kırmızı*, havuç turuncu, patlıcan mor, brokoli de yeşil!", {"cam": "genis", "do": {3: {**CIK(.64), "bekle": .3}, 4: {**CIK(.72), "bekle": 1.4}, 5: {**CIK(.66), "bekle": 2.6, "to": .80}, 2: {**CIK(.70), "bekle": 3.6, "to": .30}}}),
    ("anne", "[happy] Hoşça kalın çocuklar! [warmly] Bir kaşık denemeyi unutmayın!", {"cam": "genis", "do": {**{i: dict(act="happy", bekle=.4) for i in (0, 1, 2, 3, 4, 5)}, 7: dict(enter=1)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=1, scenes=[0], hook="HANGİ RENK|EKSİK?",
  title="Hangi Renk Eksik? 🥦 Sebzeler ve Renkler #shorts",
  description=dict(greeting_emoji="🥦", hook="Kırmızı, turuncu, mor... Hangi renk eksik?", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "renkler", "sebzeler"])
