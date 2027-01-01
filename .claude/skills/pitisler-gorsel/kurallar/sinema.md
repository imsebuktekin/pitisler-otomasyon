# Sinema yöntemi (film yönetmeni)
Bütün yeteneklerin tek yöntemde birleşmiş hâli: **3B sahne + oyunculuk + akan kamera + ışık + tasarım kuralı.** `show type="story"` sahneleri kendiliğinden film olarak çekilir (`engine/yonetmen.js` yönetir, `motor3d/film.hpp` çizer). Senaryo biçimi değişmez.

## Yönetmenin kendiliğinden yaptıkları
- **Tek akan çekim.** Sahne içinde kesme yok; kamera bir kadrajdan ötekine süzülür, replikten 0,28 sn önce harekete geçer, varınca sakince yaklaşır.
- **Çekim ölçeği replikten çıkar:** konuşan → yakın plan; yürüyen/koşan → önünde boşluk bırakan takip; birden çok kişi ya da beliren ev → grup; yalnız anlatım → yavaş dönen geniş plan.
- **Gökten geçiş.** Sahne sonunda kamera göğe kalkar, bölüm başlığı gökte açılır, kamera yeni sahneye iner.
- **Oyunculuk.** Adım gidilen yola eşittir (ayak kaymaz), hareketler birbirine kaynaşır, dinleyen konuşana bakar, koşup eve giren kapıda küçülür.
- **Lens ve ışık.** Yakında arka plan yumuşar, uzakta her şey net; gölge, hafif sis, uçuşan polen/ateş böceği/kar, rüzgârda kıpırdayan ağaçlar, 3B bulutlar.

- **Canlı doğa** (`motor3d/canli.hpp`): çimen rüzgârda dalgalanır ve ayak altında yana yatar; kelebekler, gökte kuş sürüsü, ormanda ve gün batımında düşen yapraklar, denizde dalgalanan ve parlayan su. Hepsi kendiliğinden, sahneye ve saate göre gelir.
- **İkincil hareket:** kalkarken çöker, dururken basılır, söze başlarken dikleşir; üst beden hıza geç uyar ve yaylanarak durur.
- **Işık demetleri ve parlama:** güneş ya da ay kadraja yakınsa ağaçların arasından ışık süzülür; parlak yerler yumuşakça ışır.

## Senin kararların (sinemayı asıl bunlar yapar)
1. **Işık hikâyeyi anlatsın:** `bg="park"` neşe, `@sabah` başlangıç, `@gunbatimi` tehlike/veda/yolculuk, `@gece` gerilim ya da uyku, `@masal` hayal. Bir masalda en az 3 farklı ışık; duygu dönünce ışık da dönsün.
2. **Her replik bir hareket:** `do` içinde oyuncu ne yapıyorsa yaz; `say` kısa olsun (1-3 kelime).
3. **Vurgu için kamera:** repliğe `cam="genis"` (yer tanıtımı), `"yakin"` (duygu), `"takip"`, `"alcak"` (heybet, kötü karakter), `"kus"` (yukarıdan, kaçış, kaybolma); `zoom=1.6` daha yakın. Bir sahnede en çok iki elle kamera; gerisini yönetmene bırak.
   **Zemin ve ayaklar hep görünür (kullanıcı, 2026-12-31 ve 2027-01-01):** evde ve dışarıda yakın plan dışındaki her kadrajda herkes baştan ayağa görünür, halı ve döşeme altta kalır; kamerayı motor kendisi geri çeker (`yonetmen.js` `sigdir`). `yakin` yalnız duygu ve küçük eşya içindir, art arda iki replikte kullanma. `tools/kadraj.js` ölçer, bozuksa yayın durur.
   **Sevinç 2 zıplamadır** (kullanıcı, 2027-01-01): motor `act="happy"` için iki kez zıplatıp durdurur.
4. **Sessizlik:** büyük olaydan önceki replik kısa ve sakin olsun; olay (evin uçması gibi) kendi repliğinde geçsin.
5. **Derinlik:** `x` aralığını en az .14 bırak; öne `y` büyük, arkaya `y` küçük. Elle derinlik `z=` (-4 uzak, 1.8 yakın), yükseklik `yuk=`. Üst üste durma (Bremen kulesi): aynı `x`, her biri en az .08 azalan `y` (`.8 .6 .42 .26`); motor alttan üste sırtlarına dizer, sonradan `enter` ile gelen de tepeye çıkar.
6. **Üfleme:** `say="Huuuu!"` ya da `"Püüüf!"` rüzgâr çizgilerini kendisi çıkarır.
7. Araçlar `road`/`sehir`'de kendiliğinden yola oturur; yerinde `act="drive"` şehri arkadan akıtır.

## Denetim (göndermeden önce ZORUNLU)
`python3 tools/build.py <bölüm>` → `node tools/film_onizle.js <bölüm>/build/timeline_long.json /tmp/film.jpg 0-120 2 8` (120'şer saniye; Shorts için `timeline_short.json`).
Şeritte bak: konuşan görünüyor mu, biri kadrajda yarım mı, eşya oyuncuyu kapatıyor mu, ışık duyguya uyuyor mu. Balonlar için birkaç kare: `node engine/render.js <timeline> x --frame 42 --png /tmp/k.jpg`.
Tam video oturumda çizilmez (yayın makinesi çizer, uzun bölüm yaklaşık 1-1,5 saat). Bu yüzden (kullanıcı, 2026-12-24: önce denetçi) READY en geç **08:00 TR**'de gönderilmiş olmalı.
Sorun çıkarsa tek sahne için `show=dict(..., film=False)` eski katmanlı sahneyi kullanır.

## Araba sahnesi (denetçi bulguları, 2026-12-24)
- Araba giderken (`act="drive"`) sürücüye `act="idle"` ver: elleri direksiyonda durur. Sevinen çocuklardır.
- Arabaya binmemiş büyükte `otur=True` olmaz; kışın kışlığını `tools/mevsim.py` kendisi giydirir.
- Yolculuğun HER anında (yol, varış, duruş) yolcular görünür: `@araba_ici` + `otur=True, kemer=1`. `@araba` dışarıdan kapalıdır, içi görünmez; yalnız boş ya da park etmiş araba için kullan. İnme: önce içi görünen araba durur, sonra kişiler iner.
- Shorts ve uzun video 25 kare/sn'dir (film motoruyla aynı); değiştirme, yoksa görüntü sesten kayar.

## Mantık (kullanıcı, 2026-12-24; `tools/mantik_denetim.py` hata bulursa make_episode.py DURUR)
- **Boy:** hayvan ve insan araçtan küçüktür. Gerçek boylar (cm) `mantik_denetim.py` `CM` tablosundadır; yeni modeli oraya ekle. Araçla yan yana en büyük oran: kedi/çöp kamyonu 0,35, köpek/otobüs 0,48, Uras/araba 1,03. Kahraman küçük kalırsa boyu bozma, `shot` ile yaklaş.
- **Yolcu:** içinde biri olan araçta o kişi görünür (yukarıda "Araba sahnesi").
- **Yön ve temas:** `act="dig"` olan kepçe kuma bakar (`face="left"` ya da `"right"`, HER sahnede yeniden yaz: sahne değişince yön sıfırlanır) ve kepçesi kuma değecek kadar yakındır. Taşıma, itme, açma, dökme de nesnesine doğru yapılır.
- Bilerek yapılan istisna (oyuncak araba, masalda dev) için sahneye `mantik_gec="sebep"`; hatayı susturmak için kullanma.

## Yağmur

`show=dict(type="story", yagmur=True, ...)` baştan yağdırır; replikte `dict(yagmur=True)` o cümlede başlatır, `dict(yagmur=False)` dindirir (yumuşak geçiş). Yağmur söylenmeden önce yağmasın. İç mekânda (ev, araba içi) kullanma. Kapakta `thumbnail` içine `yagmur=True`.
