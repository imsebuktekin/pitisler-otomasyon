# 31 Aralık 2026 (perşembe 11:00) — MASAL: Zencefilli Kurabiye Adam (halk masalı; olay örgüsü herkesin, metin bize ait). RENK SERİSİ: kovalayan her hayvan rengiyle gelir,
# sıra her seferinde baştan sayılır (birikmeli tekrar). Kurabiye yenmez: köprüden kaçar, tilki özür diler, hep birlikte kar topu oynarlar. Ders: tatlı söze hemen inanılmaz.
# Mekân: mutfak → winter → winter@gunbatimi (köprü, gerilim) → winter (barış). Sıra: 0 KURABİYE ADAM, 1 CİVCİV, 2 DOMUZ, 3 İNEK, 4 TİLKİ, 5 köprü.
import json, os
_KAPAK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/pitisler-gorsel/ornekler/renk_2026-12-31.json")))
EP = dict(
  date="2026-12-31", masal=True,
  title="Zencefilli Kurabiye Adam Masalı 🍪 | Çizgi Film Masal", arama="zencefilli kurabiye adam masalı",
  intro_title="Zencefilli Kurabiye Adam",
  thumbnail=_KAPAK,
  playlists=["masallar", "renkler", "hayvanlar"],
  description=dict(greeting_emoji="🍪",
    hook="Mutfakta pişen zencefilli kurabiye birden canlanıyor ve kaçıyor! Sarı civciv, pembe domuz, beyaz inek peşinde... Peki turuncu tilki ona yardım mı edecek?",
    intro="Anne bugün sana Zencefilli Kurabiye Adam masalını anlatıyor. Her yeni arkadaş rengiyle geliyor; sen de sırayı Anne'yle birlikte say!",
    bullets=["🍪 Kahverengi Kurabiye Adam kaçıyor", "🐥 Sarı civciv, 🐷 pembe domuz, 🐄 beyaz inek peşinde", "🦊 Turuncu tilki tatlı tatlı konuşuyor",
             "🌉 Köprüde heyecanlı an", "⛄ Sonunda hep birlikte karda oyun", "⭐ Masalın dersi: Herkesin tatlı sözüne hemen inanılmaz"],
    question="❓ Kurabiye Adam'ın peşinden kimler koştu? Renkleriyle say!",
    method="Masalı Anne akıcı ve sakin anlatır; her hayvan rengiyle sahneye gelir ve sıra baştan sayılır, çocuk sayıma katılır. Kahramanlar anlatılan her cümleyi canlandırır.",
    parent_note="Video 2-5 yaş için hazırlandı. Masaldan sonra evdeki oyuncakları renklerine göre sıraya dizip 'arkasında kim var?' oyununu oynayın. Dünya Sağlık Örgütü 2-4 yaş için günde en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izlemek."),
  hashtags=["masal", "çocukmasalları", "zencefillikurabiyeadam", "pitişler", "masaldinle", "renkler"],
  tags=["zencefilli kurabiye adam masalı", "kurabiye adam masalı", "zencefilli kurabiye adam", "çocuk masalları", "masal dinle",
        "renkler", "hayvan masalları", "kış masalı", "okul öncesi masal", "2-5 yaş", "pitişler"],
)
CH = []
def kis(**ek):
    A = [dict(e="@kurabiye_adam", x=.30, y=.82, size=230, face="right"), dict(e="@civciv", x=-.15, y=.84, size=130, hidden=True),
         dict(e="@domuz", x=-.15, y=.84, size=250, hidden=True), dict(e="@inek", x=-.2, y=.84, size=380, hidden=True),
         dict(e="@tilki", x=.80, y=.84, size=270, hidden=True, face="left"), dict(e="@kopru", x=.62, y=.86, size=520, hidden=True)]
    for k, v in sorted(ek.items()):
        n = int(k[1:])
        if n == len(A): A.append(dict(v))
        else: A[n].update(v)
    return A
CH.append(dict(title="Fırından Kaçan Kurabiye", emoji="🍪", ara="Zencefilli Kurabiye Adam masalı nasıl başlar?", scenes=[
  dict(bg="mutfak", show=dict(type="story", actors=[dict(e="@kurabiye_adam", x=.50, y=.84, size=230, act="sleep")]), lines=[
    ("anne", "[warmly] Merhaba çocuklar! [excited] Bugün Zencefilli Kurabiye Adam masalını *dinleyeceğiz!*", {"cam": "genis"}),
    ("anne", "[softly] Bir kış sabahı, mutfakta mis gibi bir zencefilli kurabiye pişmiş. Kahverengi ve sıcacık.", {"cam": "yakin"}),
    ("anne", "[gasps] Kurabiye birden gözlerini açmış ve hop diye *zıplamış!*", {"cam": "yakin", "do": {0: dict(act="jump", hop=1)}}),
    ("uras", "[playful] Koş koş, yakalayamazsın! Ben *Kurabiye Adam'ım!*", {"cam": "genis", "do": {0: dict(act="run", to=1.2, dur=2.6, say="Yakalayamazsın!")}}),
  ]),
]))
CH.append(dict(title="Arkasında Kim Var?", emoji="🐥", ara="Kurabiye Adam'ın peşinden kimler koştu?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=kis()), lines=[
    ("anne", "[excited] Kurabiye Adam karlı yolda koşmuş, koşmuş.", {"cam": "genis", "do": {0: dict(act="run", x=.05, to=.62, dur=2.6)}}),
    ("anne", "[playful] Cik cik! *Sarı* civciv peşine düşmüş. Dur, dur! demiş civciv.", {"cam": "genis", "do": {1: dict(enter=1, act="run", to=.42, dur=1.8, say="Dur, dur!")}}),
    ("anne", "[curious] Arkasında kim var? [excited] *Sarı* civciv!", {"cam": "genis", "do": {1: dict(act="happy", hop=1), 0: dict(act="run", to=.72, dur=1.2)}}),
    ("anne", "[playful] Oink oink! *Pembe* domuz da peşine düşmüş.", {"cam": "genis", "do": {2: dict(enter=1, act="run", to=.28, dur=2.0)}}),
    ("anne", "[curious] Arkasında kim var? [excited] Sarı civciv, *pembe* domuz!", {"cam": "genis", "do": {1: dict(act="happy", hop=1, bekle=.8), 2: dict(act="happy", hop=1, bekle=1.7)}}),
    ("anne", "[deep voice] Mööö! *Beyaz* inek de ağır ağır gelmiş.", {"cam": "genis", "do": {3: dict(enter=1, act="walk", to=.13, dur=2.4)}}),
    ("anne", "[curious] Arkasında kim var? [excited] Sarı civciv, pembe domuz, *beyaz* inek!", {"cam": "genis", "do": {1: dict(act="happy", hop=1, bekle=.8), 2: dict(act="happy", hop=1, bekle=1.7), 3: dict(act="happy", bekle=2.6)}}),
    ("uras", "[playful] Koş koş, yakalayamazsın! Ben *Kurabiye Adam'ım!*", {"cam": "genis", "do": {0: dict(act="run", to=1.2, dur=2.4, say="Yakalayamazsın!"), 1: dict(act="run", to=1.1, dur=3.0, bekle=.6), 2: dict(act="run", to=1.1, dur=3.2, bekle=.8), 3: dict(act="walk", to=1.1, dur=3.6, bekle=1.0)}}),
  ]),
]))
CH.append(dict(title="Kardan Adam", emoji="⛄", ara="Kurabiye Adam kardan adamdan ne istedi?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=[dict(e="@kurabiye_adam", x=.05, y=.82, size=230, face="right"), dict(e="@kardan_adam", x=.62, y=.84, size=420),
       dict(e="@civciv", x=-.2, y=.84, size=130, hidden=True), dict(e="@domuz", x=-.2, y=.84, size=250, hidden=True), dict(e="@inek", x=-.25, y=.84, size=380, hidden=True)]), lines=[
    ("anne", "[curious] Yolda kocaman bir kardan adam duruyormuş. Burnu *turuncu* bir havuçmuş.", {"cam": "genis", "do": {0: dict(act="run", to=.42, dur=2.0)}}),
    ("uras", "[whispers] Kardan adam, kardan adam! Beni saklar mısın?", {"cam": "yakin", "do": {0: dict(act="talk", say="Beni saklar mısın?")}}),
    ("anne", "[warmly] Kardan adam gülümsemiş. Arkama geç, kimse görmez! demiş.", {"cam": "genis", "do": {1: dict(act="happy"), 0: dict(act="walk", to=.66, dur=1.2, exit=1, bekle=1.4)}}),
    ("anne", "[whispers] Sarı civciv, pembe domuz, beyaz inek gelmiş. Etrafa bakmışlar... [curious] Kurabiye nerede?", {"cam": "genis", "gorsel_yok": "kurabiye kardan adamın arkasında saklı", "do": {2: dict(enter=1, act="walk", to=.30, dur=1.6), 3: dict(enter=1, act="walk", to=.20, dur=1.8, bekle=.4), 4: dict(enter=1, act="walk", to=.08, dur=2.0, bekle=.8)}}),
    ("anne", "[gasps] Hapşuu! Kardan adamın arkasından minik bir *hapşırık* gelmiş!", {"cam": "yakin", "do": {0: dict(enter=1, x=.70, act="shake", hop=1), 2: dict(act="happy", hop=1), 3: dict(act="happy", hop=1)}}),
    ("uras", "[playful] Koş koş, yakalayamazsın! Ben *Kurabiye Adam'ım!*", {"cam": "genis", "do": {0: dict(act="run", to=1.2, dur=2.2, say="Yakalayamazsın!"), 2: dict(act="run", to=1.1, dur=3.0, bekle=.6), 3: dict(act="run", to=1.1, dur=3.2, bekle=.8), 4: dict(act="walk", to=1.1, dur=3.6, bekle=1.0)}}),
  ]),
]))
CH.append(dict(title="Turuncu Tilki", emoji="🦊", ara="Kurabiye Adam masalında tilki ne yaptı?", scenes=[
  dict(bg="winter@gunbatimi", show=dict(type="story", actors=kis(_0=dict(x=.05, y=.86), _4=dict(x=.10, y=.75, face="right"), _5=dict(hidden=False), _6=dict(e="@dere", x=.62, y=.90, size=900), _7=dict(e="@cam_agaci", x=.10, y=.79, size=560))), lines=[
    ("anne", "[whispers] Kurabiye Adam bir köprünün başına gelmiş ve durmuş.", {"cam": "genis", "do": {0: dict(act="run", to=.40, dur=2.0)}}),
    ("anne", "[curious] Ağaçların arkasında bir şey kıpırdamış... [gasps] *Turuncu* bir kuyruk!", {"cam": "genis", "do": {4: dict(enter=1, act="walk", to=.20, toy=.84, dur=1.6, bekle=2.5), 7: dict(act="shake"), 0: dict(act="idle", face="left")}}),
    ("anne", "[mischievously] Turuncu tilki tatlı tatlı konuşmuş. Gel, seni karşıya *geçireyim*, demiş.", {"cam": "genis", "do": {4: dict(act="talk", say="Gel, seni geçireyim!"), 0: dict(act="idle", face="left")}}),
    ("anne", "[curious] Kurabiye Adam düşünmüş. [softly] Bu tilki neden bu kadar tatlı konuşuyor?", {"cam": "yakin", "do": {0: dict(act="idle"), 4: dict(act="happy")}}),
    ("anne", "[gasps] Tilki birden *Hammm!* diye Kurabiye Adam'a doğru atılmış!", {"cam": "genis", "do": {4: dict(act="talk", say="Hammm!", to=.30, dur=.5, hop=1, bekle=1.7), 0: dict(act="shake", face="left", bekle=2.1)}}),
    ("anne", "[excited] Kurabiye Adam hop diye atlamış ve köprüden koşarak kaçmış!", {"cam": "genis", "do": {0: dict(act="run", face="right", to=1.2, dur=2.6), 4: dict(act="sad")}}),
  ]),
]))
CH.append(dict(title="Köprüde Arkadaşlar", emoji="⛄", ara="Kurabiye Adam masalının sonu nasıl biter?", scenes=[
  dict(bg="winter", show=dict(type="story", actors=kis(_0=dict(x=-.1), _1=dict(x=.62, hidden=False), _2=dict(x=.72, hidden=False), _3=dict(x=.86, hidden=False, face="left"), _4=dict(x=-.15, hidden=True), _5=dict(hidden=False, x=.30), _6=dict(e="@dere", x=.30, y=.90, size=900))), lines=[
    ("anne", "[softly] Köprünün öbür ucunda kim varmış biliyor musun?", {"cam": "genis", "do": {0: dict(act="run", x=.30, to=.52, dur=1.6)}}),
    ("anne", "[happy] Sarı civciv, pembe domuz ve beyaz inek! [warmly] Biz seninle *oynamak* istiyorduk! demişler.", {"cam": "genis", "do": {1: dict(act="happy", hop=1, say="Oynayalım!"), 2: dict(act="happy", hop=1, bekle=.6), 3: dict(act="happy", bekle=1.2), 0: dict(act="idle")}}),
    ("anne", "[sad] Turuncu tilki de başını öne eğip gelmiş. Özür dilerim, demiş tilki.", {"cam": "genis", "do": {4: dict(enter=1, act="sad", to=.38, dur=2.2, say="Özür dilerim!")}}),
    ("anne", "[excited] Ve hep birlikte karda zıplaya zıplaya *oynamışlar!*", {"cam": "genis", "do": {i: dict(act="jump", hop=1, bekle=.3 * i) for i in range(5)}}),
    ("anne", "[warmly] Masalımızın dersi: Herkesin *tatlı* sözüne hemen inanmayız. [happy] Hoşça kalın çocuklar!", {"cam": "genis", "do": {i: dict(act="happy") for i in range(5)}}),
  ]),
]))

EP["chapters"] = CH
EP["short"] = dict(chapter=3, scenes=[0], hook="TİLKİYE|İNANIR MI?", title="Turuncu Tilki Geliyor! 🦊 Zencefilli Kurabiye Adam #shorts",
  description=dict(greeting_emoji="🦊", hook="Turuncu tilki tatlı tatlı konuşuyor... Kurabiye Adam ona inanacak mı?", intro="", bullets=[], question="", parent_note="Video 2-5 yaş için hazırlandı."),
  hashtags=["shorts", "pitişler", "masal", "kurabiyeadam"])
