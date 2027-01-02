# 2 Ocak "Yürüyen Merdiven"in İSPANYOLCA sürümü (kullanıcı, 2027-01-01; yalnız bu video). Sahneler Türkçe bölümden aynen gelir; söz, yazı ve kapak İspanyolcadır.
# python3 episodes/es-2027-01-02/cevir.py  -> episode.json + voice_jobs.json
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(os.path.join(D, "../2027-01-02/episode.json")))
S = {  # *vurgu*
 "c0s0l0": "[warmly] ¡Hola, niños! [excited] Hoy aprendemos a tener *cuidado* en la escalera mecánica.",
 "c0s0l1": "[happy] Mamá, Uras y Ada llegaron a una tienda grande. ¡Una *escalera mecánica!*",
 "c0s0l2": "Los escalones *suben* solos.",
 "c0s0l3": "[excited] ¡Yupi! ¡Yo subo *corriendo!*",
 "c0s0l4": "[gasps] ¡Alto, Uras! [warmly] ¡Aquí no se *corre!*, dijo Mamá.",
 "c0s0l5": "[softly] Uras se detuvo y volvió con *Mamá.*",
 "c1s0l0": "¿De qué color es la línea del borde?",
 "c1s0l1": "[slowly] *¡Amarilla!* La línea amarilla dice: no pises aquí.",
 "c1s0l2": "[playful] Uras *acercó* el pie a la línea amarilla...",
 "c1s0l3": "[gasps] ¡No!, dijo Mamá. [warmly] Los pies van en el *centro.*",
 "c1s0l4": "[happy] ¡Sí! ¡Mis pies en el *centro!*",
 "c2s0l0": "[slowly] Ahora suben con cuidado. Uno, dos... *¡hop!*",
 "c2s0l1": "[softly] La escalera los llevó despacio hacia *arriba.*",
 "c2s0l2": "[warmly] No corremos ni nos sentamos. Nos quedamos *quietos.*",
 "c2s0l3": "[curious] ¿Ya llegamos?",
 "c2s0l4": "[excited] Al final damos un paso con cuidado. ¡Hop! *¡Llegamos!*",
 "c3s0l0": "[playful] ¡Un juego! ¿Qué más es *amarillo* aquí?",
 "c3s0l1": "[excited] ¡Las rayas de los escalones son *amarillas!*",
 "c3s0l2": "[happy] ¡El gorro de Mamá es *amarillo!*",
 "c3s0l3": "[warmly] ¿Llevas algo amarillo? *¡Enséñalo!*",
 "c4s0l0": "[excited] ¡Ahora, *cuatro* preguntas!",
 "c4s0l1": "¿La línea del borde es amarilla o azul?",
 "c4s0l2": "[whispers] Tres... dos... uno...",
 "c4s1l0": "[excited] *¡Amarilla!*",
 "c4s2l0": "¿Pisamos la línea amarilla?",
 "c4s3l0": "[happy] *¡No!*",
 "c4s4l0": "[curious] En la escalera mecánica, ¿corremos o nos quedamos quietos?",
 "c4s5l0": "[playful] *¡Quietos!*",
 "c4s6l0": "¿Dónde van los pies? ¿En el centro o en el borde?",
 "c4s7l0": "[excited] *¡En el centro!*",
 "c4s7l1": "[excited] ¡Acertaste *todo!* ¡Muy bien!",
 "c5s0l0": "[warmly] No pisamos la línea, pies en el centro y *no corremos.*",
 "c5s0l1": "[happy] ¡Adiós, *niños!*",
}
for k in ("c4s2l1", "c4s4l1", "c4s6l1"): S[k] = S["c4s0l2"]   # aynı geri sayım bir kez seslendirilir
BALON = {"Koşarak binerim!": "¡Corriendo!", "Ortada!": "¡Al centro!", "Geldik mi?": "¿Ya llegamos?", "Sarı!": "¡Amarilla!", "Hayır!": "¡No!", "Dururuz!": "¡Quietos!"}
ETIKET = {"Sarı": "Amarilla", "Mavi": "Azul", "Evet": "Sí", "Hayır": "No", "Koşarız": "Corremos", "Dururuz": "Quietos", "Ortada": "Centro", "Kenarda": "Borde"}
BOLUM = [("Escalera Mecánica", "¿Cómo se sube a una escalera mecánica?"), ("¡No Pises la Línea Amarilla!", "¿Qué significa la línea amarilla?"),
         ("Todos Juntos Arriba", "¿Cómo hay que estar en la escalera mecánica?"), ("Buscamos el Amarillo", "¿Qué cosas amarillas hay?"),
         ("¡4 Preguntas!", "¿Qué cuidados hay en la escalera mecánica?"), ("¿Qué Aprendimos?", "¿Cuáles son las reglas de la escalera mecánica?")]
VOICE = {"anne": "dUbpJ5qw9ZFmjWPvD77r", "ada": "4eZZ5m2F3HA9ZeaqY4Md", "uras": "infmjrqsJ6jAKPB7HATT"}
jobs, ayni = [], {}
for ci, ch in enumerate(ep["chapters"]):
    ch["title"], ch["ara"] = BOLUM[ci]
    for sc in ch["scenes"]:
        for o in (sc.get("show") or {}).get("options") or []: o["label"] = ETIKET[o["label"]]
        for l in sc["lines"]:
            s = S[l["id"]]
            l["text"] = re.sub(r"\[[^\]]*\]\s*", "", s).replace("*", "").strip()
            l["say"] = re.sub(r"\*([^*]+)\*", lambda m: m.group(1).upper(), s)
            for d in (l.get("do") or {}).values():
                if "say" in d: d["say"] = BALON[d["say"]]
            if l["say"] not in ayni:
                ayni[l["say"]] = l["id"]
                if not os.path.exists(os.path.join(D, "audio", l["id"] + ".mp3")):
                    jobs.append({"id": l["id"], "voice_id": VOICE[l["who"]], "prompt": l["say"]})
            else:
                l["kopya"] = ayni[l["say"]]
ep.update(dil="es", saat=19, arka=[], title="Escalera Mecánica ⚠️ ¡No Pises la Línea Amarilla! | Pitişler", arama="escalera mecánica",
          intro_title="Escalera Mecánica", playlists=["espanol"])
ep["thumbnail"].update(title="¡LÍNEA|AMARILLA!", badge="{DK} MINUTOS")
ep["thumbnail"]["scene"][0].update(x=.62, size=560)   # merdiven ve Uras daha büyük, ayağı basamağın sarı kenarının dibinde
ep["thumbnail"]["scene"][1].update(x=.45, size=600)
ep["description"] = dict(greeting_emoji="⚠️",
    hook="¡Uras quiere subir corriendo a la escalera mecánica! Mamá le enseña qué significa la línea amarilla.",
    intro="Mamá cuenta la historia: Uras y Ada suben con cuidado. No pisamos la línea amarilla, los pies van en el centro, no corremos y al final damos un paso con cuidado.",
    bullets=["🟡 La línea amarilla del borde: ¡no la pises!", "👣 Los pies en el centro del escalón", "🚫 En la escalera mecánica no se corre ni se sienta",
             "⬆️ Al final, un paso con cuidado", "🧠 4 preguntas: ¡contesta antes del 3-2-1!"],
    question="❓ ¿Has subido a una escalera mecánica? ¿Con quién ibas?",
    method="La regla se enseña con una pequeña historia: Uras quiere correr, Mamá lo detiene y lo hacen bien paso a paso. El color amarillo ayuda a recordar la regla.",
    parent_note="Video para niños de 2 a 5 años. Antes de subir, muestren juntos la línea amarilla, den la mano al niño y revisen los cordones.")
ep["hashtags"] = ["pitişler", "escaleramecánica", "seguridadinfantil", "videoseducativos", "niños", "español"]
ep["tags"] = ["escalera mecánica", "seguridad para niños", "línea amarilla", "videos educativos para niños", "dibujos animados en español",
              "reglas de seguridad", "preescolar", "pitişler", "ada y uras"]
ep["short"].update(hook="¡LÍNEA|AMARILLA!", title="¡No Pises la Línea Amarilla! ⚠️ Escalera Mecánica #shorts", hashtags=["shorts", "pitişler", "escaleramecánica", "niños"],
    description=dict(greeting_emoji="⚠️", hook="¿Qué significa la línea amarilla de la escalera mecánica? ¡Contesta tú primero!", intro="", bullets=[], question="", parent_note="Video para niños de 2 a 5 años."))
# --- İspanyolca sürümün sahne düzeltmeleri (denetçi, 2027-01-02): herkes basamağın üstünde (yol), Uras'ın ayağı sarı çizgide, yakın planlarda yarım Anne yok ---
def sahne(c, j=0): return ep["chapters"][c]["scenes"][j]
def oyuncu(sc, i, **k): sc["show"]["actors"][i].update(k)
def hareket(c, l, d, cam=None, j=0):
    L = sahne(c, j)["lines"][l]; L["do"] = {str(a): b for a, b in d.items()} if d is not None else {}
    if cam: L["cam"] = cam
AN, UR, AD = 0, 1, 2
for c, yol in ((0, {AN: -.31, UR: -.07, AD: -.56}), (1, {AN: -.31, UR: .03, AD: -.57}), (2, {UR: -.08, AD: -.22, AN: -.38})):
    for i, s in yol.items(): oyuncu(sahne(c), i, yol=s)
hareket(0, 3, {UR: dict(act="run", yol=.16, dur=1.2, say="¡Corriendo!")})
hareket(0, 4, {AN: dict(act="walk", yol=-.28, dur=1.2), UR: dict(act="sad", bekle=.5)})
hareket(0, 5, {UR: dict(act="walk", yol=.02, dur=1.1, face="left"), AN: dict(act="idle")})
hareket(1, 2, {UR: dict(act="walk", yol=.06, yan=.52, dur=1.4)}, "kus")
hareket(1, 3, {UR: dict(act="walk", yan=0.0, dur=1.0, bekle=1.6), AN: dict(act="talk", say="¡Al centro!")}, "kus")
hareket(1, 4, {UR: dict(act="happy", say="¡Al centro!")}, "kus")
# binme: önde Uras, ortada Ada, arkasında Anne (Ada'nın hemen gerisinde); üçü de yukarı bakar
hareket(2, 0, {UR: dict(act="walk", yol=.18, dur=1.8), AD: dict(act="walk", yol=.03, dur=1.8, bekle=.5), AN: dict(act="walk", yol=-.13, dur=1.8, bekle=1.0)}, "kus")
hareket(2, 1, {i: dict(act="idle", yol=s, dur=11.0, tasi=1) for i, s in ((UR, .66), (AD, .51), (AN, .35))})
hareket(2, 2, None); hareket(2, 3, {AD: dict(act="talk", say="¿Ya llegamos?")})
hareket(2, 4, {UR: dict(act="walk", yol=1.34, dur=1.4, bekle=1.2), AD: dict(act="walk", yol=1.18, dur=1.4, bekle=1.5), AN: dict(act="walk", yol=1.02, dur=1.4, bekle=1.8)})
sahne(3)["lines"][1]["cam"] = "kus"
for sc in ep["chapters"][4]["scenes"]:
    for L in sc["lines"]:
        if L.get("who") == "ada" and L.get("text") == "¡En el centro!" and L.get("do", {}).get("2", {}).get("say"): L["do"]["2"]["say"] = "¡En el centro!"
for sc in ep["chapters"][4]["scenes"]:
    if any(L.get("cam") == "yakin" for L in sc["lines"]): sc["show"]["actors"][0]["hidden"] = True   # yakın planda kenarda yarım Anne kalmasın
ep["chapters"][4]["scenes"][-1]["show"]["kalkis"] = False   # kısa İspanyolca cümlede çıkış savrulması kadrajı bozuyordu
sahne(2)["lines"][4]["cam"] = "genis"
ozet = sahne(5)["show"]["actors"]   # özet: merdiven ve sarı çizgi ekranda (bölüm 3 yerleşimi)
for i, x in ((0, .14), (1, .40), (2, .29), (3, .80)): ozet[i]["x"] = x
ozet[3].pop("hidden", None)
ep["description"]["bullets"] = [b.replace("no se corre ni se sienta", "no corremos ni nos sentamos") for b in ep["description"]["bullets"]]

json.dump(ep, open(os.path.join(D, "episode.json"), "w"), ensure_ascii=False, indent=1)
json.dump(jobs, open(os.path.join(D, "voice_jobs.json"), "w"), ensure_ascii=False, indent=1)
for a, b in ayni.items(): pass
for ch in ep["chapters"]:
    for sc in ch["scenes"]:
        for l in sc["lines"]:
            k = l.get("kopya"); src, dst = os.path.join(D, "audio", f"{k}.mp3"), os.path.join(D, "audio", l["id"] + ".mp3")
            if k and os.path.exists(src) and not os.path.exists(dst): open(dst, "wb").write(open(src, "rb").read())
print(len(jobs), "ses,", sum(len(j["prompt"]) for j in jobs), "karakter; başlık", len(ep["title"]))
