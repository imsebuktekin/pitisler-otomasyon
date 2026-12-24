# Ücretsiz seslendirme denemesi (Chatterbox Multilingual, MIT)
Python 3.11 ortamı: `uv pip install chatterbox-tts "setuptools<80" faster-whisper`. Model huggingface.co'dan iner, depoda değildir.
1. `ref.wav`: örnek ses (24 kHz mono, ~14 sn). 2. `s.json`: `[["cümle", sonraki_duraklama_sn], ...]`.
3. `gen.py K N`: cümleleri N işe bölüp K. payı üretir (N=0: yalnız K. cümle); 4 denemeden en doğru okunanı seçer.
4. `mix.py`: kenar seslerini kırpıp `ham.wav` yapar. 5. `chk.py dosya`: ses benzerliği ve yazıya dökme.
Sayıları yazıyla yaz; çok kısa cümlelerden kaçın.
