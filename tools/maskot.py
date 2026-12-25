"""KAPAK MASKOTU (kullanıcı, 2026-12-24): Ada ile Uras'ın yalnız kafaları, yüzleri izleyiciye dönük. Her kapağın sağ üst köşesinde durur (engine/thumb.js).
Kapakta yalnız şapkasız hâlleri kullanılır, her mevsim aynı (kullanıcı, 2026-12-25); _kis dosyaları kullanılmaz.
Bir kez üretilir: python3 tools/maskot.py  ->  assets/maskot/{ada3,uras3}{,_kis}.webp"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "motor3d"))
def uret(ad, on, cik, H=1500):
    os.environ.update(KAFA="1", ON=str(on)); import uret as U
    r = U.kareler(ad, "kapak", int(H * 1.3), H, 5, 1, 24)[0]; r.crop(U.kutu(r)).save(cik, quality=92, alpha_quality=98, method=5); print(cik, r.crop(U.kutu(r)).size)
if __name__ == "__main__":
    K = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "maskot"); os.makedirs(K, exist_ok=True)
    for ad in ("ada3", "uras3", "ada3_kis", "uras3_kis"): uret(ad, float(os.environ.get("YON", ".38")), os.path.join(K, ad + ".webp"))
