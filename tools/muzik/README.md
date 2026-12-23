# Fon müziği (ACE-Step 1.5)

Müzikler https://github.com/ACE-Music/ACE-Step-1.5 (MIT) ile bulut makinede, ücretsiz üretildi. Model depoda değildir (9,4 GB); huggingface.co izni gerekir.

1. ACE-Step deposunu `repo/` olarak klonla, `ACE-Step/Ace-Step1.5` modelini `repo/checkpoints/` içine indir.
2. `beste.py <sn> <tür>:<tohum>`: besteler (`cikti/*.pt`). 3. `coz.py <ad>`: sese çevirir. 4. `dongu.py <ad>`: kesintisiz döngü yapar.

Onaylananlar: `bg_ogretici.ogg` = ogretici:27; `bg_masal.ogg` = masal:35 (112 vuruş tarifi); `bg_yaratici.ogg` = y2:5. Hayvan sesi gibi efektleri bu model ÜRETEMEZ (2026-12-23'te 14 deneme: uğultu ya da müzik).
