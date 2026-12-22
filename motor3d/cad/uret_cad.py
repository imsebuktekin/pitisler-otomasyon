#!/usr/bin/env python3
"""CadQuery ile katı modelden eşya: pahlı, yuvarlatılmış, delikli, döndürülmüş parçalar (0 kredi).
Kullanım: python3 motor3d/cad/uret_cad.py [ad,ad|hepsi]   → motor3d/cad/model/<ad>.txt (ağ; depoya girer, üretim makinesine cadquery GEREKMEZ)
Sonra:    python3 motor3d/uret.py kaydet <ad>              → sprite şeridi + katalog; bölümde "@<ad>"
Kurulum yalnız yeni model yaparken: pip install cadquery (Apache-2.0, https://github.com/CadQuery/cadquery).
Ölçü: 1 birim ≈ bir hayvanın yarı boyu; taban z=0, CadQuery'de z yukarı, -y izleyiciye bakar. Malzeme: ahsap, metal, kumas, tugla, hasir, isik.
İlke: önce ana gövde, sonra kes/birleştir, EN SON pah (fillet) — kenarı yumuşak nesne oyuncak gibi durur."""
import sys, math
from pathlib import Path
import cadquery as cq
CIK = Path(__file__).resolve().parent / 'model'
MAT = dict(ahsap=40, metal=1, kumas=12, tugla=42, isik=43, hasir=44)
W = cq.Workplane
AH, KA, SA, KI, MA, GR, KR = '#C98A4B', '#8E5A2E', '#FFC93C', '#E2503F', '#3E8EDB', '#8C97AA', '#FFF3DC'
def kutu(x, y, z, r=.04, yer=(0, 0, 0)): return W().box(x, y, z, centered=(True, True, False)).edges().fillet(r).translate(yer)
def sil(r, h, pah=.03, yer=(0, 0, 0)): return W().circle(r).extrude(h).edges().fillet(pah).translate(yer)
def donel(p): return W('XZ').polyline(p).close().revolve(360, (0, 0, 0), (0, 1, 0))
def masa():
    b = [(kutu(1.9, 1.05, .13, .05, (0, 0, .80)), AH, 'ahsap')]
    for x in (-.78, .78):
        for y in (-.38, .38): b.append((W().circle(.085).workplane(offset=.80).circle(.055).loft().rotate((0, 0, .4), (1, 0, .4), 180).translate((x, y, 0)), KA, 'ahsap'))
    return b + [(kutu(1.6, .06, .10, .02, (0, -.38, .68)), KA, 'ahsap'), (kutu(1.6, .06, .10, .02, (0, .38, .68)), KA, 'ahsap')]
def sandalye():
    b = [(kutu(.72, .68, .10, .04, (0, 0, .48)), AH, 'ahsap'), (kutu(.62, .58, .09, .04, (0, 0, .565)), KI, 'kumas')]
    b += [(sil(.05, .50, .02, (x, y, 0)), KA, 'ahsap') for x in (-.28, .28) for y in (-.26, .26)] + [(sil(.05, .80, .03, (x, .28, .55)), KA, 'ahsap') for x in (-.28, .28)]
    return b + [(kutu(.66, .07, .13, .03, (0, .28, z)), AH, 'ahsap') for z in (.80, 1.05, 1.24)]
def sandik():
    g = W().box(1.5, .95, .62, centered=(True, True, False)).edges('|Z').fillet(.06).faces('>Z').shell(-.07)
    k = W('YZ').moveTo(-.475, 0).lineTo(.475, 0).threePointArc((0, .43), (-.475, 0)).close().extrude(.75, both=True).edges().fillet(.035)
    k = k.rotate((0, .475, 0), (1, .475, 0), -38).translate((0, 0, .63))
    b = [(g, KA, 'ahsap'), (k, AH, 'ahsap'), (kutu(1.34, .78, .30, .10, (0, 0, .34)), SA, 'metal')]
    b += [(W('YZ').rect(1.02, .66).rect(.94, .60).extrude(.07, both=True).translate((x, 0, .32)), SA, 'metal') for x in (-.5, .5)]
    b += [(W().sphere(.12).translate((x, y, .66)), SA, 'metal') for x, y in ((-.4, -.15), (-.1, .1), (.25, -.12), (.5, .12), (.05, -.2))] + [(W().sphere(.09).translate((-.2, -.22, .67)), KI, 'metal'), (W().sphere(.09).translate((.42, -.25, .66)), '#45C6A0', 'metal')]
    return b + [(kutu(.22, .07, .24, .03, (0, -.49, .36)).cut(W('XZ').circle(.035).extrude(1, both=True).translate((0, 0, .50))), GR, 'metal')]
def kuyu():
    d = W().circle(.72).circle(.52).extrude(.70).edges('>Z').fillet(.05)
    cat = W('XZ').polyline([(-1.0, 0), (0, .55), (1.0, 0), (.9, -.08), (0, .42), (-.9, -.08)]).close().extrude(.62, both=True).edges('|Y').fillet(.03).rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 1.72))
    b = [(d, '#D9785C', 'tugla'), (W().circle(.78).circle(.50).extrude(.10).edges().fillet(.03).translate((0, 0, .68)), KR, 'kumas'), (sil(.52, .02, .005, (0, 0, .42)), MA, 'metal'), (cat, KI, 'ahsap')]
    b += [(sil(.06, 1.05, .02, (x, 0, .72)), KA, 'ahsap') for x in (-.64, .64)] + [(W('YZ').circle(.06).extrude(.72, both=True).translate((0, 0, 1.45)), AH, 'ahsap'), (sil(.015, .42, .005, (.05, -.06, 1.04)), KR, 'hasir')]
    return b + [(donel([(0, 0), (.15, 0), (.20, .26), (.17, .26), (.13, .04), (0, .04)]).translate((.05, -.06, .80)), AH, 'ahsap')]
def fener():
    b = [(sil(.30, .09, .03), GR, 'metal'), (sil(.17, .40, .16, (0, 0, .13)), '#FFE27A', 'isik'), (donel([(0, .62), (.31, .62), (.10, .82), (0, .82)]), KI, 'metal')]
    b += [(sil(.025, .55, .01, (.24 * math.cos(a), .24 * math.sin(a), .08)), GR, 'metal') for a in [math.pi / 4 + i * math.pi / 2 for i in range(4)]]
    return b + [(cq.Workplane(obj=cq.Solid.makeTorus(.15, .025, cq.Vector(0, 0, .92), cq.Vector(0, 1, 0))), GR, 'metal')]
def tencere():
    g = donel([(0, 0), (.42, 0), (.50, .10), (.50, .48), (.56, .52), (.50, .56), (.44, .50), (.43, .12), (0, .08)])
    b = [(g, MA, 'metal'), (sil(.45, .05, .02, (0, 0, .42)), '#F2A65A', 'kumas')] + [(W().sphere(.07).translate((x, y, .47)), c, 'kumas') for x, y, c in ((-.2, -.1, '#FF7A45'), (.12, -.2, '#6CC24A'), (.2, .1, '#FF7A45'), (-.05, .15, '#6CC24A'))]
    return b + [(cq.Workplane(obj=cq.Solid.makeTorus(.12, .035, cq.Vector(x, 0, .42), cq.Vector(0, 0, 1))), GR, 'metal') for x in (-.58, .58)]
def kopru():
    ust = W('XZ').moveTo(-2.0, 0).threePointArc((0, .72), (2.0, 0)).lineTo(2.0, -.02).lineTo(1.75, -.02).threePointArc((0, .54), (-1.75, -.02)).lineTo(-2.0, -.02).close().extrude(.55, both=True)
    b = [(ust.edges('|Y').fillet(.004), '#C9B7A4', 'tugla')]
    for y in (-.50, .50):
        for i in range(7):
            x = -1.65 + .55 * i; z = .72 - .72 * (x / 2.0) ** 2; b.append((sil(.055, .52, .03, (x, y, z - .05)), KA, 'ahsap'))
        b.append((W('XZ').moveTo(-1.8, .52).threePointArc((0, 1.17), (1.8, .52)).lineTo(1.8, .44).threePointArc((0, 1.08), (-1.8, .44)).close().extrude(.05, both=True).translate((0, y, 0)), AH, 'ahsap'))
    return b
def degirmen():
    g = W().circle(.80).workplane(offset=2.0).circle(.52).loft(); kapi = W('XZ').rect(.42, .70).extrude(.12).edges('|Y and >Z').fillet(.18).translate((0, -.70, .35))
    b = [(g, KR, 'kumas'), (sil(.86, .14, .05), '#C9B7A4', 'tugla'), (donel([(0, 2.0), (.64, 2.0), (.12, 2.62), (0, 2.64)]), KI, 'ahsap'), (kapi, MA, 'ahsap'), (W('XZ').circle(.15).extrude(.10).translate((0, -.58, 1.25)), '#FFE79A', 'isik'), (W('XZ').circle(.10).extrude(.30).edges().fillet(.03).translate((0, -.52, 1.92)), KA, 'ahsap')]
    for i in range(4):
        k = kutu(.05, .04, 1.25, .01).union(kutu(.30, .03, .92, .01, (.14, 0, .28))); b.append((k.rotate((0, 0, 0), (0, 1, 0), 22 + 90 * i).translate((0, -.78, 1.92)), AH if i % 2 else SA, 'hasir'))
    return b
MODEL = dict(masa=masa, sandalye=sandalye, sandik=sandik, kuyu=kuyu, fener=fener, tencere=tencere, kopru=kopru, degirmen=degirmen)
def yaz(ad):
    out = []; nk = 0
    for sk, renk, mat in MODEL[ad]():
        c = tuple(int(renk[i:i + 2], 16) for i in (1, 3, 5))
        for face in [f for o in sk.vals() for f in o.Faces()]:   # her yüz ayrı: kenar keskin, yüz içi pürüzsüz
            V, T = face.tessellate(.014, .42)
            if not T: continue
            P = [(v.x, v.z, -v.y) for v in V]; N = [[0, 0, 0] for _ in P]   # z yukarı → y yukarı; -y → izleyici (+z)
            for t in T:
                a, b, d = (P[i] for i in t); u = [b[i] - a[i] for i in range(3)]; w = [d[i] - a[i] for i in range(3)]; n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
                for i in t:
                    for k in range(3): N[i][k] += n[k]
            out.append(f"{MAT[mat]} {c[0]} {c[1]} {c[2]} {len(P)} {len(T)}")
            for p, n in zip(P, N):
                L = math.sqrt(sum(x * x for x in n)) or 1; out.append(' '.join(f'{x:.4g}' for x in (*p, *(x / L for x in n))))
            out += [' '.join(map(str, t)) for t in T]; nk += len(T)
    CIK.mkdir(exist_ok=True); (CIK / f'{ad}.txt').write_text('\n'.join(out) + '\n'); print(ad, nk, 'üçgen', (CIK / f'{ad}.txt').stat().st_size // 1024, 'KB')
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else 'hepsi'
    for m in (MODEL if a == 'hepsi' else a.split(',')): yaz(m)
