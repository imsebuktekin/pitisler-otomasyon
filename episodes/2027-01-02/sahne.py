#!/usr/bin/env python3
"""Sahne düzeni (kullanıcı, 2027-01-02: "platformun tepesine çıkınca bir anda kendilerini aşağıda buluyorlar, platformun üstünde durmalılar, kadrajı da ayarla").
Herkes basamağın üstünde biner (yol), üst platforma çıkar ve video sonuna kadar orada kalır. episode.json'u yerinde düzenler; İspanyolca sürüm bunu devralır."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); ep = json.load(open(os.path.join(D, "episode.json")))
def sahne(c, j=0): return ep["chapters"][c]["scenes"][j]
def oyuncu(sc, i, **k): sc["show"]["actors"][i].update(k)
def soz(c, l, i): return ((sahne(c)["lines"][l].get("do") or {}).get(str(i)) or {}).get("say")
def hareket(c, l, d, cam=None):
    L = sahne(c)["lines"][l]; L["do"] = {str(a): b for a, b in d.items()} if d is not None else {}
    if cam: L["cam"] = cam
def sozlu(act, say, **k): return dict(act=act, **({"say": say} if say else {}), **k)
AN, UR, AD = 0, 1, 2
kosar, orta, orta2, vardik = soz(0, 3, UR), soz(1, 3, AN), soz(1, 4, UR), soz(2, 3, AD)
for c, yol in ((0, {AN: -.31, UR: -.07, AD: -.56}), (1, {AN: -.31, UR: .03, AD: -.57}), (2, {UR: -.08, AD: -.22, AN: -.38})):
    for i, s in yol.items(): oyuncu(sahne(c), i, yol=s)
hareket(0, 3, {UR: sozlu("run", kosar, yol=.16, dur=1.2)})
hareket(0, 4, {AN: dict(act="walk", yol=-.28, dur=1.2), UR: dict(act="sad", bekle=.5)})
hareket(0, 5, {UR: dict(act="walk", yol=.02, dur=1.1, face="left"), AN: dict(act="idle")})
hareket(1, 2, {UR: dict(act="walk", yol=.06, yan=.52, dur=1.4)}, "kus")
hareket(1, 3, {UR: dict(act="walk", yan=0.0, dur=1.0, bekle=1.6), AN: sozlu("talk", orta)}, "kus")
hareket(1, 4, {UR: sozlu("happy", orta2)}, "kus")
# binme: önde Uras, ortada Ada, arkasında Anne; üst platformda Ada solda, Anne ortada, Uras sağda (üst üste binmez)
TEPE = {AD: (1.05, .3), AN: (1.22, -.3), UR: (1.40, -.55)}
hareket(2, 0, {UR: dict(act="walk", yol=.18, dur=1.8), AD: dict(act="walk", yol=.03, dur=1.8, bekle=.5), AN: dict(act="walk", yol=-.13, dur=1.8, bekle=1.0)}, "kus")
hareket(2, 1, {i: dict(act="idle", yol=s, dur=11.0, tasi=1) for i, s in ((UR, .66), (AD, .51), (AN, .35))})
hareket(2, 2, None); hareket(2, 3, {AD: sozlu("talk", vardik)})
hareket(2, 4, {i: dict(act="walk", yol=TEPE[i][0], yan=TEPE[i][1], dur=1.4, bekle=b) for i, b in ((UR, 1.2), (AD, 1.5), (AN, 1.8))}, "genis")
# çıktıktan sonraki bütün sahneler platformun ÜSTÜNDE: merdiven aynı yerde, aile tepede
merdiven = sahne(2)["show"]["actors"][3]
def tepede(sc):
    A = sc["show"]["actors"]
    for i, (s, yan) in TEPE.items(): A[i].update(yol=s, yan=yan, face="right"); A[i].pop("hidden", None)
    A[3].update(x=merdiven["x"], y=merdiven["y"], size=merdiven["size"]); A[3].pop("hidden", None)
for c in (3, 4, 5):
    for sc in ep["chapters"][c]["scenes"]:
        if (sc.get("show") or {}).get("type") != "story": continue
        tepede(sc)
        if any(L.get("cam") == "yakin" for L in sc["lines"]): sc["show"]["actors"][AN]["hidden"] = True   # yakın planda kenarda yarım Anne kalmasın
        for L in sc["lines"]:
            for d in (L.get("do") or {}).values():
                for k in ("to", "x"): d.pop(k, None)
sahne(3)["lines"][1]["cam"] = "kus"
ep["chapters"][4]["scenes"][-1]["show"]["kalkis"] = False
json.dump(ep, open(os.path.join(D, "episode.json"), "w"), ensure_ascii=False, indent=1)
print("sahne düzeni uygulandı")
