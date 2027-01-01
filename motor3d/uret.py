#!/usr/bin/env python3
"""Pitişler 3B modellerini çizer (kredisiz). Kullanım:
  python3 motor3d/uret.py onizle kedi,kopek [hareket] cikti.png   -> hızlı kontrol sayfası
  python3 motor3d/uret.py kaydet kedi,kopek                       -> hareket şeritleri + kapak resmi assets/sprites3d/ altına, katalog güncellenir
  python3 motor3d/uret.py ekle araba,otobus idle                   -> var olan modele tek hareket ekler
  python3 motor3d/uret.py sahne-onizle park,road/dik cikti.png     -> arka plan kontrol sayfası
  python3 motor3d/uret.py sahne park,road | hepsi                  -> arka planlar assets/arka/ altına (yatay + dik)
"""
import sys, os, json, subprocess as sp, tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
K = Path(__file__).resolve().parent; KOK = K.parent; CIKTI = KOK / 'assets' / 'sprites3d'
KARE = 12
# Hareket başına kare sayısı ve döngü süresi (sn). Kare/süre ~ 10-25 kare/sn: yavaş harekette az, hızlıda çok kare.
KARELER = {'idle': (24, 2.6), 'talk': (24, 1.25), 'walk': (20, .85), 'run': (14, .52), 'joy': (24, 1.05), 'sad': (12, 2.2), 'sleep': (12, 3.0),
           'drive': (30, 1.6), 'dig': (30, 2.8), 'collect_mavi': (30, 3.0), 'collect_sari': (30, 3.0), 'collect_yesil': (30, 3.0)}
HAREKETLER = {'hayvan': ['idle', 'talk', 'walk', 'run', 'joy', 'sad', 'sleep'], 'arac': ['drive', 'idle', 'joy'], 'esya': ['idle']}
GEZEGEN = ('gunes', 'ay', 'dunya', 'mars', 'jupiter', 'saturn', 'merkur', 'venus', 'uranus', 'neptun', 'brokoli', 'domates', 'patlican', 'sebze_havuc')   # konuşan kahramanlar: python3 motor3d/uret.py kapak gunes,ay,... kapak | korku
KAPAK = {'hayvan': ['kapak', 'joy', 'run', 'sad', 'sleep', 'korku'], 'arac': ['drive'], 'esya': ['idle']}   # kapak ve yakın plan için büyük tek kareler
KAZAN = 'damperli cop mikser vinc itfaiye kepce ekskavator cekici saplanan'.split()
MODELLER = {
 'hayvan': dict(domuz='🐷🐖', kedi='🐱🐈', kopek='🐶🐕', at='🐴🐎', inek='🐮🐄', keci='🐐', kuzu='🐑🐏', aslan='🦁', ayi='🐻', tilki='🦊', kurt='🐺', tavsan='🐰🐇',
   fare='🐭🐁', sincap='🐿', fil='🐘', horoz='🐓', tavuk='🐔', civciv='🐥🐤🐣', ordek='🦆', karga='', baykus='🦉', kaplumbaga='🐢', kurbaga='🐸', esek='🫏', ari='🐝', balik='🐟🐠', karinca='🐜',
   kurabiye_adam='', agustos='🦗',
   anne3='', baba3='', ada3='', uras3='',   # aile (insan.hpp); hayvan türü gibi oynar
   anne3_kis='', baba3_kis='', ada3_kis='', uras3_kis='', anne3_bahar='', baba3_bahar='', ada3_bahar='', uras3_bahar=''),   # mevsim kıyafetleri (kullanıcı, 2026-12-24)
 'arac': dict(araba='🚗', polis='🚓', taksi='🚕', otobus='🚌', ambulans='🚑', itfaiye='🚒', traktor='🚜', damperli='', saplanan='', cop='', mikser='', cekici='', vinc='', kepce='', ekskavator='', roket='🚀'),
 'esya': dict(kutu_mavi='', kutu_sari='', kutu_yesil='', ev_saman='', ev_tahta='', ev_tugla='', ev='🏠', agac='🌳', cam_agaci='🌲', bulut='☁', kum='', camur='', camur_on='', davul='🥁', trompet='🎺',
   koltuk='', masa='', sandalye='', sandik='', kuyu='', fener='🏮', tencere='🍲', kopru='', degirmen='', araba_ici='', dunya='🌍', ay='', mars='', jupiter='', karton_kutu='📦', karton_ev='', karton_araba='', karton_araba_kirmizi='', karton_araba_mavi='', karton_araba_sari='', karton_araba_yesil='', gokkusagi='🌈', gokkusagi0='', gokkusagi1='', gokkusagi2='', gokkusagi3='', gokkusagi4='', gokkusagi5='', gokkusagi6='', brokoli='🥦', domates='🍅', patlican='🍆', sebze_havuc='', balon_kirmizi='🎈', balon_sari='', balon_mavi='', balon_yesil='', yuruyen_merdiven='',
   boya_kirmizi='', boya_sari='', boya_mavi='', boya_yesil='', boya_turuncu='', boya_mor='', dokuk_kirmizi='', dokuk_sari='', dokuk_mavi='', dokuk_yesil='', dokuk_turuncu='', dokuk_mor='', golet_kirmizi='', golet_sari='', golet_mavi='', seritler='', pamuk='', serit_gok1='', serit_gok2='', serit_gok3='', serit_gok4='', serit_gok5='', serit_gok6='', serit_gok7='', dere='', golet_yesil='', golet_turuncu='', golet_mor='',
   saturn='🪐', merkur='', venus='', uranus='', neptun='', gunes='☀',
   yilbasi_agaci='🎄', yilbasi_agaci1='', yilbasi_agaci2='', yilbasi_agaci3='', yilbasi_agaci4='', priz='', priz_fisli='', fis='', sus_kirmizi='', sus_sari='', sus_mavi='', yildiz='', hediye='🎁', isik_dizisi='', sus_kutusu='', kurabiye='', kardan_adam='⛄', saat='',
   testi='🏺', havuc='🥕', uzum='🍇', ekmek='🍞', ag='', gitar='🎸')}

def derle():
    if os.environ.get('CIZ'): return Path(os.environ['CIZ'])
    exe = K / 'ciz'; kay = list(K.glob('*.hpp')) + [K / 'main.cpp']
    if exe.exists() and exe.stat().st_mtime > max(f.stat().st_mtime for f in kay): return exe
    cc = 'clang++' if sp.run(['which', 'clang++'], capture_output=True).returncode == 0 else 'g++'
    sp.run([cc, '-std=c++20', '-O3', '-w', '-fno-math-errno', '-ffp-contract=fast', str(K / 'main.cpp'), '-o', str(exe)], check=True); return exe

def kareler(model, har, W, H, ilk=0, adet=KARE, toplam=KARE):
    """Saydam RGBA kareler: siyah ve gri zemin üzerinde iki çizimden gerçek kenar saydamlığı hesaplanır."""
    exe = str(derle())
    P = [sp.Popen([exe, model, har, b, str(W), str(H), str(ilk), str(adet), str(toplam)], stdout=sp.PIPE) for b in ('0', '200')]
    out = []
    for _ in range(adet):
        a, b = [np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).astype(np.float32) for p in P]
        al = np.clip(1 - (b - a).mean(2) / b[0, 0].mean(), 0, 1); al[al < .012] = 0
        c = np.clip(a / np.maximum(al, .02)[..., None], 0, 255)
        out.append(Image.fromarray(np.dstack([c, al * 255]).round().astype('uint8')))
    for p in P: p.wait()
    return out

def tur(m): return next(t for t, d in MODELLER.items() if m in d)

def kutu(im, e=10):
    b = im.getchannel('A').point(lambda v: 255 if v > e else 0).getbbox(); return b or (0, 0, 1, 1)

def kaydet(m):
    """Modelin bütün hareketlerini şerit (kare ızgarası, webp) ve büyük kapak kareleri olarak yazar; katalog kaydını döndürür."""
    H = 640; W = int(H * 1.3); t = tur(m); CIKTI.mkdir(parents=True, exist_ok=True)
    hr = HAREKETLER[t] + (['dig'] if m in KAZAN else []) + (['collect_mavi', 'collect_sari', 'collect_yesil'] if m == 'cop' else [])
    kay = {'tur': t, 'yon': 'on' if t == 'esya' else 'sag', 'emoji': [e for e in MODELLER[t][m]], 'hareket': {}, 'kapak': {}}
    for h in hr:
        n, sure = (1, 1) if t == 'esya' else KARELER[h]
        R = kareler(m, h, W, H, 0, n, n); B = [kutu(r) for r in R]
        x0, y0, x1, y1 = [f(b[i] for b in B) for i, f in enumerate((min, min, max, max))]
        x0, y0, x1, y1 = max(0, x0 - 3), max(0, y0 - 3), min(W, x1 + 3), min(H, y1 + 3)
        if h == hr[0]:  # ölçü: ilk hareketin ilk karesi (duruş)
            b = B[0]; kay.update(w=b[2] - b[0], h=b[3] - b[1]); ax, ay = (b[0] + b[2]) / 2, b[3]
        cw, ch = x1 - x0, y1 - y0; c = max(1, min(6, n)); S = Image.new('RGBA', (cw * c, ch * -(-n // c)))
        for i, r in enumerate(R): S.paste(r.crop((x0, y0, x1, y1)), (i % c * cw, i // c * ch))
        S.save(CIKTI / f'{m}_{h}.webp', quality=76, alpha_quality=88, method=5)
        kay['hareket'][h] = {'n': n, 'sn': sure, 'c': c, 'cw': cw, 'ch': ch, 'ox': round(ax - x0, 1), 'oy': round(ay - y0, 1)}
    K2 = 2.2; BW, BH = int(W * K2), int(H * K2)
    for h in KAPAK[t]:
        n = KARELER.get(h, (24, 1))[0]; f = {'joy': 9, 'run': 3, 'kapak': 5}.get(h, 0)
        r = kareler(m, h, BW, BH, f if t != 'esya' else 0, 1, n if t != 'esya' else 1)[0]; b = kutu(r); r.crop(b).save(CIKTI / f'{m}_buyuk_{h}.webp', quality=88, alpha_quality=95, method=5)
        kay['kapak'][h] = {'w': b[2] - b[0], 'h': b[3] - b[1], 'ox': round(ax * K2 - b[0], 1), 'oy': round(ay * K2 - b[1], 1), 'k': K2}
    asil = m.rsplit('_', 1)[0]
    if asil in ('ada3', 'uras3', 'anne3', 'baba3') and asil != m:   # bere boyu uzatmasın: ölçek asıl modelden (gerçek boy oranı)
        q = json.loads((CIKTI / f'{asil}.json').read_text()); kay.update(w=q['w'], h=q['h'])
    (CIKTI / f'{m}.json').write_text(json.dumps(kay, ensure_ascii=False)); print(m, flush=True); return kay

def ekle(m, h):
    """Var olan modele tek hareket ekler (öbür şeritlere dokunmaz)."""
    H = 640; W = int(H * 1.3); j = CIKTI / f'{m}.json'; kay = json.loads(j.read_text()); il = next(iter(kay['hareket'])); b = kutu(kareler(m, il, W, H, 0, 1, KARELER[il][0])[0]); ax, ay = (b[0] + b[2]) / 2, b[3]
    n, sure = KARELER[h]; R = kareler(m, h, W, H, 0, n, n); B = [kutu(r) for r in R]
    x0, y0, x1, y1 = [f(q[i] for q in B) for i, f in enumerate((min, min, max, max))]; x0, y0, x1, y1 = max(0, x0 - 3), max(0, y0 - 3), min(W, x1 + 3), min(H, y1 + 3)
    cw, ch = x1 - x0, y1 - y0; c = min(6, n); S = Image.new('RGBA', (cw * c, ch * -(-n // c)))
    for i, r in enumerate(R): S.paste(r.crop((x0, y0, x1, y1)), (i % c * cw, i // c * ch))
    S.save(CIKTI / f'{m}_{h}.webp', quality=76, alpha_quality=88, method=5)
    kay['hareket'][h] = {'n': n, 'sn': sure, 'c': c, 'cw': cw, 'ch': ch, 'ox': round(ax - x0, 1), 'oy': round(ay - y0, 1)}; j.write_text(json.dumps(kay, ensure_ascii=False)); print(m, h, flush=True)

def kapak_ekle(m, h):
    """Var olan modele tek büyük kapak karesi ekler (ör. korku). Duruş ölçüsü ilk hareketten alınır."""
    H = 640; W = int(H * 1.3); j = CIKTI / f'{m}.json'; kay = json.loads(j.read_text()); il = next(iter(kay['hareket'])); b = kutu(kareler(m, il, W, H, 0, 1, KARELER[il][0])[0]); ax, ay = (b[0] + b[2]) / 2, b[3]
    r = kareler(m, h, int(W * 2.2), int(H * 2.2), 0, 1, 24)[0]; b = kutu(r); r.crop(b).save(CIKTI / f'{m}_buyuk_{h}.webp', quality=88, alpha_quality=95, method=5)
    kay['kapak'][h] = {'w': b[2] - b[0], 'h': b[3] - b[1], 'ox': round(ax * 2.2 - b[0], 1), 'oy': round(ay * 2.2 - b[1], 1), 'k': 2.2}; j.write_text(json.dumps(kay, ensure_ascii=False)); print(m, 'kapak', h, flush=True)

SAHNELER = 'park farm road sehir orman winter night sea space home mutfak insaat'.split()
def sahne(ad):
    A = KOK / 'assets' / 'arka'; A.mkdir(exist_ok=True)
    for ek, W, H in (('', 1920, 1080), ('_dik', 1080, 1920)):
        kareler('sahne:' + ad, 'idle', W, H, 0, 1)[0].save(A / f'{ad}{ek}.webp', quality=84, alpha_quality=92, method=5)
    print(ad, flush=True)

def katalog():
    K = {f.stem: json.loads(f.read_text()) for f in sorted(CIKTI.glob('*.json')) if f.stem != 'katalog'}
    (CIKTI / 'katalog.json').write_text(json.dumps(K, ensure_ascii=False, separators=(',', ':')).replace('},"', '},\n"')); print(len(K), 'model')

if __name__ == '__main__':
    derle(); mod, ml = sys.argv[1], sys.argv[2].split(',')
    if mod == 'kaydet':
        if ml == ['hepsi']: ml = [m for d in MODELLER.values() for m in d]
        with ThreadPoolExecutor(2) as ex: list(ex.map(kaydet, ml))
        katalog()
    if mod == 'ekle':   # ekle araba,otobus idle
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda m: ekle(m, sys.argv[3]), ml))
        katalog()
    if mod == 'kapak':  # kapak aslan,fare korku
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda m: kapak_ekle(m, sys.argv[3]), ml))
        katalog()
    if mod == 'sahne':  # sahne park,farm | sahne hepsi
        with ThreadPoolExecutor(2) as ex: list(ex.map(sahne, SAHNELER if ml == ['hepsi'] else ml))
    if mod == 'sahne-onizle':
        with ThreadPoolExecutor(3) as ex: R = list(ex.map(lambda m: kareler('sahne:' + m.split('/')[0], 'idle', *((270, 480) if '/dik' in m else (640, 360)), 0, 1)[0], ml))
        W = Image.new('RGB', (1920, -(-len(R) // 3) * 360), (170, 220, 250))
        for i, im in enumerate(R): W.paste(im, (i % 3 * 640, i // 3 * 360), im)
        W.save(sys.argv[-1])
    if mod == 'onizle':
        hr = sys.argv[3].split(',') if len(sys.argv) > 4 else ['idle']; N = 340; kr = [3, 9] if len(hr) == 1 and len(ml) < 4 else [3]
        isler = [(m, h, k) for m in ml for h in hr for k in kr]
        with ThreadPoolExecutor(4) as ex: R = list(ex.map(lambda i: kareler(i[0], i[1], int(N * 1.3), N, i[2], 1)[0], isler))
        c = min(6, len(R)); W = Image.new('RGB', (int(c * N * 1.3), -(-len(R) // c) * N), (120, 195, 110))
        for i, im in enumerate(R): W.paste(im, (int(i % c * N * 1.3), i // c * N), im)
        W.save(sys.argv[-1])
