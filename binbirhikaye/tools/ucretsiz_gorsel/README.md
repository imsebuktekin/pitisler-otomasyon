# Kredisiz görsel üretimi (Binbir Hikaye stili)

FLUX.2-klein-4B (Apache-2.0, huggingface.co), yalnız işlemciyle çalışır: görsel başına yaklaşık 1 dakika, kredi harcamaz.

1. `/root/img` içinde Python 3.11 sanal ortamı: torch, torchvision, diffusers, transformers, accelerate, scikit-image. Model `m/` klasörüne iner.
2. `sahneler.py`: ortak stil metni ve sahne tarifleri. İnsansız sahneleri `INSANSIZ` listesine ekle.
3. `python gor.py metin` (tarifleri kodlar), sonra `python gor.py duz <tohum> [sahne ...]` -> `o/`.
4. `python renk.py o/*.png` -> `r/`: renk ve ışığı Nusaybin bölümünün görsellerine eşler.
5. `python son.py`: seçilenleri 1280x720 olarak bölüm klasörüne yazar.

Bellek 15 GB: ses üretimiyle (ucretsiz_ses/gen2.py) aynı anda çalıştırma.
Kontrol: elektrikli lamba, yazı, imza, döneme uymayan kıyafet çıkarsa sahneyi yeni tohumla yeniden üret.
