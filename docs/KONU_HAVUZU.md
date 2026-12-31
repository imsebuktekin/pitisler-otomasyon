# Konu havuzu: çok izlenen çocuk videolarındaki somut olaylar/hikâyeler
Kural (2026-12-04): konu kategori değil, olaydır. Kaynak: YouTube Data API, TR, order=viewCount (2026-12-04 taraması).
Hikâyeler bizim karakterlerimizle ve özgün sözlerle anlatılır; başka kanalın karakteri, adı, şarkısı ya da görseli kullanılmaz.
Kullanılan konunun başına tarih yaz. Yeni taramadaki fikirleri ekle.

## Çok izlenen temalar (tarama: 2026-12-18; yt-dlp, YouTube arama, izlenmeye göre sıralı)
Kural (kullanıcı, 2026-12-18): yeni konular bu temalara yakın seçilir; **aynı tema farklı yorumlarla** tekrar sunulabilir
(aynı yorum 14 gün içinde tekrarlanmaz). Kaynağın karakteri, adı, şarkısı, sözü, görseli KOPYALANMAZ; yalnızca tema alınır.
Kullanılan yorumun sonuna `[kullanıldı: TARİH]` yaz. 14 günde bir yeniden tara.

**ÖNCELİK SIRASI (kullanıcı, 2026-12-18): bu taramadaki konuların HEPSİ eski havuzdan önce gelir; YARATICILIK konuları en önde.**
Yaratıcılık = çocuğun bir şey tasarladığı, yaptığı, karıştırdığı, icat ettiği, hayal ettiği konu (renk karıştırma, şekillerden
yapma, inşa etme, ritim/dans icat etme, atıktan oyuncak). Bölümün sonunda izleyen çocuğa da bir "sen de yap" önerisi verilir
(evdeki malzemeyle, güvenli). Sırayla kullan, kullanılanı `[kullanıldı: TARİH]` diye işaretle; listede atlanacaksa nedenini raporda yaz.
Eksik çizimler (önce `engine/heroes.js`'e eklenmeli): keçi, eşek, kuğu (domuz ve kurt 2026-12-22'de eklendi).

Cuma yaratıcılık sırası (10 dakikayı geçen uzun video; kullanıcı, 2026-12-18):
1. ★ Renkleri karıştıralım: boya kovaları devrilen kamyonlar yeni renkler buluyor (sarı+mavi=yeşil…) — renkler 1189M · listeler: yaratici, renkler
   **25 Aralık cuma için hazır (0 kredi):** kapak `.claude/skills/pitisler-gorsel/ornekler/renk_karistirma.json` (kullanıcıya örnek gösterildi, 2026-12-24; değiştirme isterse onu uygula), modeller `@boya_<renk>` dolu kova, `@dokuk_<renk>` devrilmiş kova, `@golet_<renk>` sıçrayan boya (kirmizi sari mavi yesil turuncu mor). Arama cümlesi: "renk karıştırma" (öneride 1.), ayrıca "renkler karışınca hangi renk olur". Etiketteki konu sayısı videodaki gerçek karışım sayısı olsun (`konu=`).
   **Kullanıcı (2026-12-24): "biraz komplike görünüyor; yayınlamadan önce tutarsızlıkları mutlaka denetle, anlatım ile görsel animasyon çakışmasın, en boy oranlarını da denetle." Bu yüzden SADE kur:**
   - Tek olay, tek mekân, üç karışım: sarı + mavi = yeşil, kırmızı + sarı = turuncu, kırmızı + mavi = mor. Her karışım aynı dört adımda: (1) iki dolu kova görünür, renkleri söylenir; (2) kovalar devrilir, boya akar; (3) boyalar birleşir, "Sence hangi renk olacak?" sorulur, **sonuç rengi daha görünmez**; (4) `@golet_<renk>` tam rengin adı söylenirken gelir (`enter` o replikte).
   - Bir cümle = bir hareket. İki kova art arda devrilecekse iki ayrı cümle yaz. Konuşmasız bölümde yeni bir şey öğretme, yalnız söylenmiş olayı sürdür.
   - Devrilme: `@boya_x` aynı replikte `exit`, `@dokuk_x` aynı `x`/`y`de `enter`; kova bir an bile iki tane görünmez ya da kaybolmaz. İki kovanın ağzı birbirine bakar (`@dokuk_` sağa akar; sağdakine `flip=True`).
   - Boy: kova yaklaşık 50 cm (kulpuyla), Uras 120, Ada 100. Uras `size` 520 iken `@boya_` en çok ~240, `@dokuk_` ~300. Kova küçük kalırsa kovayı büyütme, `shot` ile yaklaş. Kapaktaki büyük kova yalnız kapaktadır.
   - Çocuklar boyayı ağzına, yüzüne sürmez; döküleni birlikte temizlerler.
   - Denetçi en az İKİ tur bakar: ilk çizimde bütün sayfalara, düzeltmelerden sonra yeniden çizilen bütün sayfalara.
2. ★ Şekillerden araba ve ev yapalım: daire tekerlek, kare kabin, üçgen çatı — şekiller 169M · yaratici, sekiller, tasitlar
3. ★ Atıktan oyuncak: çöp kamyonu ayırıyor, kutulardan robot/araba yapıyoruz — geri dönüşüm 314M · yaratici, tasitlar
4. ★ Kepçe ile hayalimizdeki parkı kuralım: çocuklar çizer, makineler yapar — iş makineleri 688M · yaratici, tasitlar
5. ★ Gökkuşağını onaralım: yağmurdan sonra eksik renkleri buluyoruz — renkler 1189M (yorum 2) · yaratici, renkler
6. ★ Hayvanlarla dans icat edelim: her hayvan bir hareket, sonunda hep birlikte — hareket 246M/181M · yaratici, hayvanlar
7. ★ Sebzelerden yüzlü tabak yapalım (yemek + sanat) — yemek yeme 62M · yaratici, meyve_sebze
8. ★ Kendi kurabiyeni süsle (Zencefilli Kurabiye teması, 101M; hikâyesi masal günü anlatılmadıysa) · yaratici
9. ★ Karton kutudan roket yapıp gezegen turu — gezegenler 564M · yaratici

Eski öğretici sıra (yayın takvimi bitince):
1. Roketle gezegen turu — 564M (cuma 9. madde kullanıldıysa farklı yorum: gezegenleri büyükten küçüğe dizelim) [kullanıldı: 2026-12-21]
2. **ARABAYA BİNERKEN GÜVENLİK (kullanıcı isteği, 2026-12-21; sıradaki öğretici: 2026-12-24 perşembe)** [İLK ÜÇ BÖLÜM HAZIR (kaldırım, arkaya binme, kemer): `episodes/2026-12-24/source.py`, sesleri de üretildi; aynen koru, devamını yaz] — çok izlenen taşıt + güvenli
   davranış temaları (taşıtlar 688M, "Lion Family: yürüyen merdivende oynamayın" tipi güvenlik videoları). Aile arabayla parka/dedeye gidiyor;
   Uras önce yanlış yapar, Anne nazikçe doğrusunu gösterir. Her önlem canlandırılır ve "Sen de söyle!" ile tekrar edilir:
   - Arabaya kaldırım tarafından binilir ve inilir, yol tarafındaki kapı açılmaz; otoparkta büyüğün elini tutarak yürünür.
   - Çocuklar her zaman ARKA koltukta oturur; küçükler çocuk koltuğunda, büyüyünce yükseltici minderde.
   - Emniyet kemeri her yolculukta, kısa yolda da takılır: "Klik!" sesi gelene kadar; kemer omuzdan ve kalçadan geçer, koltuk altından değil.
   - Araba hareket ederken kemer çözülmez, ayağa kalkılmaz, koltuklar arasında dolaşılmaz.
   - Baş, el ve kol camdan dışarı çıkarılmaz; cam düğmeleri ve kapı kolu oyuncak değildir (çocuk kilidi).
   - Şoförün dikkati dağıtılmaz: bağırma, top atma yok; sert oyuncaklar çantada durur.
   - Araba tam durunca, büyük "tamam" deyince inilir; çocuk arabada asla yalnız bırakılmaz ve yalnız kalmaz.
   **Kullanıcı, 2026-12-23: Bremen bölümünün tarzında yap** — sahneler `show type="story"` 3B film, akıcı masal anlatımı,
   cümleler peş peşe (sessiz boşluk yok), aktarılan sözlerde "dedi" ("Kemerimi taktım! dedi tavşan."). Aile 2B olduğu için olayı 3B hayvanlar ve araba canlandırsın.
   Pekiştirme soruları (4): "Çocuklar nerede oturur?", "Kemer takınca hangi ses gelir?", "Elimizi camdan çıkarır mıyız?", "Hangi kapıdan ineriz?"
   Listeler: aliskanliklar, tasitlar. Kapak: kemer takan gülümseyen Uras, "KLİK! KEMER TAKILDI". Gerekirse araba içi arka planı ve
   kemer/çocuk koltuğu çizimleri `engine/`'e eklenir (ücretsiz). Korkutucu kaza sahnesi YOK; yalnızca doğru davranış gösterilir.
**RENK SERİSİ (kullanıcı, 2026-12-27: "ağırlık renklerde olsun, hem kapak hem başlıklarda"):** takvimdeki konular renge bağlandı. Kurallar, 28 Aralık - 4 Ocak senaryoları ve hazır kapaklar: **docs/RENK_SERISI.md** (önce onu oku).
   Cuma (yaratıcılık, 10 dk üstü; yukarıdaki cuma sırasından önce gelir): 1 Ocak **Gökkuşağı Renkleri** 🌈 Renkler Nereye Kayboldu? · 8 Ocak **Şekiller ve Renkler** 🔺 Renkli Şekillerden Ev Yapalım! · 15 Ocak **Renkli Hayvanlar** 🐘 Mavi Boyaya Kim Bastı? · 22 Ocak **Renkli Kurabiye** Süsleme 🍪 Hangi Renk Şeker? · 29 Ocak **Sebzeler ve Renkler** ile Yüz Yapalım 🥕
**YAYIN TAKVİMİ (kullanıcı, 2026-12-23; aşağıdaki bütün eski sıralardan ÖNCE gelir).** Pazartesi, salı, perşembe 13:00 ve cumartesi. Pazartesi karton, salı sebze ya da balon, **perşembe 13:00 ve cumartesi EĞİTİCİ DİKKAT VİDEOSU** (kuralları ve tam liste: docs/DIKKAT_VIDEOLARI.md).
   Neden bu dört konu: docs/BUYUK_KANALLAR.md. Olaylar bizimdir, kaynak videolar kopyalanmaz. Karton kesmeyi büyükler yapar. Başlıklar YouTube arama önerilerine göre seçildi (2026-12-23); o sabah `tools/arama.py` ile bir kez daha bak, kalın kısım `EP["arama"]`'dır, sonuna " | Pitişler" gelir; toplam en çok 62 karakter (kullanıcı, 2026-12-24).
   > **SIRA KAYDI (kullanıcı, 2026-12-31: "yayınlayamadığımız eski gönderileri sıraya koy, diğer konuları da sırasıyla kaydır"):** 29 Aralık (Renkli Balonlar) ve 30 Aralık (Merkür ve Venüs) bölümleri çıkmadı. Salı ve çarşamba sırası birer hafta kaydı, öbür günler aynı kaldı. **Kural:** bir gün video çıkmazsa konusu atlanmaz, aynı günün gelecek haftasına geçer ve o günün sırası bir hafta kayar; bu tabloyu, RENK_SERISI.md tarihini, `renk_<tarih>.json` adını ve gezegenlerde `config/seriler.json`'ı birlikte güncelle, sabah raporunda söyle.

   | Tarih | Konu | Başlık |
   |---|---|---|
   | 26 Aralık cmt | Kartondan ev yapıyoruz: yağmur yağınca ne oldu? (`@karton_kutu @karton_ev`) | **Kartondan Ev Yapımı** 🏠 Yağmur Yağınca Ne Oldu? |
   | 28 Aralık pzt | Sebzeler ve renkleri: Uras yeşili sevmiyor (senaryo hazır) | **Sebzeler ve Renkler** 🥦 Uras Yeşili Neden Sevmiyor? |
   | 31 Aralık per 13:00 | Yılbaşı ağacı: süslerin renk sırası (kullanıcının isteği; aşağıda hazır; 11:00'de masal) | **Yılbaşı Ağacı Süsleme** 🎄 Sırada Hangi Renk Var? |
   | 2 Ocak cmt | DİKKAT: yürüyen merdiven, kenardaki sarı çizgi | **Yürüyen Merdiven** 🛗 Sarı Çizgiye Basma! |
   | 4 Ocak pzt | Karton arabaları boyayıp yarışıyoruz (`@karton_araba_<renk>`) | **Renkli Arabalar** 🏎️ Hangi Renk Kazanacak? |
   | 5 Ocak sal | Balonlar uçtu, rengiyle aranıyor (senaryo hazır) | **Renkli Balonlar** 🎈 Kırmızı Balon Nereye Uçtu? |
   | 7 Ocak per 13:00 | DİKKAT: mağazada kaybolma; görevliye kıyafetinin rengi söylenir (Ada'nın beresi mor) | **Kaybolan Çocuk** 🛍️ Mor Bereli Ada Nerede? |
   | 9 Ocak cmt | DİKKAT: okul servisi (`@otobus` sarıdır) | **Okul Servisi** 🚌 Dikkat, Sarı Servis Geliyor! |
   | 11 Ocak pzt | Kartondan kale: her kapı bir renk, doğru rengi söyleyene açılır | **Kartondan Kale Yapımı** 🏰 Hangi Renk Kapı Açılacak? |
   | 12 Ocak sal | Evde kırmızı avı: ipuçlarıyla kırmızı eşyalar bulunur, sonuncusu Uras'ın beresi (sebze DEĞİL: 28 Aralık'ta vardı) | **Renkleri Öğreniyorum** 🔴 Evde Kırmızı Avı! |
   | 14 Ocak per 13:00 | DİKKAT: karşıdan karşıya geçme (trafik ışığı modeli eklenecek) | **Trafik Işıkları** 🚦 Kırmızıda Dur, Yeşilde Geç! |
   | 16 Ocak cmt | DİKKAT: asansör, düğmelerin renkleri (asansör modeli eklenecek) | **Asansör** Çizgi Film 🛗 Kırmızı Düğmeye Basma! |
   | 18 Ocak pzt | Kartondan roket: üç renkli roket, geri sayımı rengi bilinen kazanır | **Kartondan Roket Yapımı** 🚀 Hangi Renk Uçacak? |
   | 19 Ocak sal | Sebze çorbası: her sebze girince tencerenin rengi değişir mi? (`@tencere`; 28 Aralık'taki olay tekrarlanmaz) | **Sebze Çorbası** 🍲 Çorba Hangi Renk Oldu? |
   | 21 Ocak per 13:00 | DİKKAT: tanımadığın biri kırmızı kutuda hediye verirse (yumuşak anlatım) | **Yabancılarla Konuşmamalıyız** 🎁 Kırmızı Kutu Kimin? |
   | 23 Ocak cmt | DİKKAT: okul kuralları, yeşil kart doğru, kırmızı kart yanlış (okul modeli eklenecek) | **Okul Kuralları** 🎒 Yeşil Kart mı, Kırmızı Kart mı? |
   | 26 Ocak sal | Balonları renklerine göre sayıyoruz | **Uçan Balonlar** 🎈 Kaç Kırmızı, Kaç Mavi? |
   | 28 Ocak per 13:00 | DİKKAT: oyun parkı (kaydırak, salıncak modeli eklenecek) | **Oyun Parkı** 🛝 Renkli Kaydırakta Sıra Kimde? |
   | 30 Ocak cmt | DİKKAT: mutfakta sıcak; ocağın kırmızı ışığı "sıcak" demektir (ocak modeli eklenecek) | **Dikkat Et, Sıcak!** 🍲 Kırmızı Işık Yanıyor! |
   Şubat dikkat sırası: metro ve tren, deprem, yemek yerken, priz ve ilaç, yangın, bisiklet, araba 2, döner kapı. Haziran: havuz ve deniz, havaalanı. 25 Ocak pazartesi: kartondan yeni olay. 2 Şubat salı: sebzeden yeni olay.
   Yedek: hangi balon patladı, sebzeler ve renkleri.
   Sonrası: izlenmesi en iyi iki temadan yeni yorumlar, sonra aşağıdaki eski sıra.

   **ÇARŞAMBA (sırası değişmez):**
   Başlık (renk serisi, 2026-12-27): 6 Ocak "**Gezegenlerin Renkleri** 🪐 Merkür Gri, Venüs Sarı! | Pitişler" · 13 Ocak "🌍 Dünya Mavi, Mars Kırmızı!" · 20 Ocak "🪐 Jüpiter ve Satürn Ne Renk?" · 27 Ocak "🔵 En Mavi Gezegen Hangisi?" (Uranüs mavi-yeşil, Neptün mavi). Her gezegen rengini de söyler; birleşik video "**Gezegenler Çocuklar İçin** 🪐 Konuşan Gezegenler"; dinozorlar "**Dinozor Çizgi Filmi** 🦖 …".
   | Tarih | Bölüm |
   |---|---|
   | 6 Ocak | Konuşan Gezegenler 1: Merkür ve Venüs. Güneş: "Gezegenlerim, sıraya geçin!" Merkür en yakın, en küçük, en hızlı; Venüs en sıcak ve çok parlak |
   | 13 Ocak | Konuşan Gezegenler 2: Dünya ve Mars. Su, canlılar ve arkadaşı Ay; Mars paslı tozu yüzünden kırmızı |
   | 20 Ocak | Konuşan Gezegenler 3: Jüpiter ve Satürn. Jüpiter en büyük, dev kırmızı lekesi bir fırtına; Satürn'ün halkası sayısız buz ve kaya |
   | 27 Ocak | Konuşan Gezegenler 4: Uranüs ve Neptün. Uranüs yan yatmış döner; Neptün en uzak, çok rüzgârlı. Sonda sekizi sıraya geçer |
   | 3 Şubat | **Konuşan Gezegenler: sekizi tek videoda** |
   | 10, 17, 24 Şubat, 3 Mart | T-Rex · Triceratops (üç boynuz saymaca) · Uzun boyunlu dinozor (uzun/kısa) · Dinozor yumurtası |
   - **26 Aralık karton ev (örnek kapak 24 Aralık'ta kullanıcıya gösterildi):** `.claude/skills/pitisler-gorsel/ornekler/karton_ev_kapak.json` (süreyi videodan yaz). Olay kapakta görünür: ev yağmurda, Ada üzgün, Uras'ın bir fikri var. **Yağmur artık motorda var:** kapakta `yagmur=True`; videoda `show` içinde `yagmur=True` (baştan yağar) ya da replikte `yagmur=True` / `yagmur=False` (o cümlede başlar / diner). "Yağmur yağıyor" denen replikte yağmur yoksa nesne denetimi durdurur. Mekân `park@kis` (kar değil yağmur; `winter` verme). Karton evi videoda gerçek boyda tut: çocuklar içine girebilir, yani evin boyu Uras'tan biraz büyük; kapakta evin küçük durması arkada olduğundandır.
   - Modeller HAZIR (2026-12-23): karton, sebze (yüzlü, konuşur), balon, yürüyen merdiven, 8 gezegen. Örnek görseller ve kapaklar: `docs/ornekler/`. Yürüyen merdivende basamaklar yan camın arkasında kalıyor: binen kahramanın görünmesini `tools/film_onizle.js` ile denetle.
   - **SIRA DEĞİŞMEZ (kullanıcı, 2026-12-23: "gezegen listesini sıraya koy ve sırayla kendilerini anlatsınlar"):** Merkür, Venüs, Dünya, Mars, Jüpiter, Satürn, Uranüs, Neptün (Güneş'e yakınlık). Her gezegen aynı düzenle gelir: sahneye girer,
     "Ben Merkür'üm! Güneş'e en yakın benim!" diye kendi sesiyle 4-6 kısa cümle konuşur, bir numarasını yapar, sıradakini çağırır. Her bölümün başında önceki gezegenler sırayla bir kez sayılır. Her gezegenin kısmı ayrı `chapter` olsun.
   - **Dizi bitince tek video: "Konuşan Gezegenler" (kullanıcı, 2026-12-23): 3 Şubat çarşamba.** `python3 tools/make_compilation.py 2027-02-03 --seri gezegenler`: dört bölümü sırayla birleştirir, yeni ses gerekmez; başlık ve kapak `config/seriler.json`'da hazır. "Derleme" sözü yazılmaz.
   - Anne açar ("Merhaba çocuklar! Bugün Merkür ile Venüs'ü tanıyacağız."), sonra gezegen kendini anlatır (tanıtma yasağı yalnızca aile içindir). Sonda 4 soru. Şarkı yok, kredi sınırı aynı.
   - `bg="space"`; `@gunes @ay @merkur @venus @dunya @mars @jupiter @saturn @uranus @neptun` konuşur (`act="talk"`), sevinir (`happy`), üzülür (`sad`). Kapak: koyu uzay, TEK dev gezegen yüzü, en çok 2 kelime, `act="happy"` ya da `act="korku"`.
   - Bilgiler gerçek olmalı; emin olmadığın sayıyı yazma. MiniYo'nun sözü, melodisi, çizimi kullanılmaz (docs/MINIYO_ANALIZI.md).
   - Dinozor modelleri henüz YOK; 10 Şubat'tan önce `motor3d/`'ye eklenir.
   - Karar: 18 Mart (sıra kaydığı için; son dinozor bölümünün 14. günü 17 Mart), `python3 tools/seri_karsilastir.py` (her bölümün 14. gün izlenmesi). %20'den az fark beraberliktir.
**31 ARALIK 2026 PERŞEMBE 13:00 = YILBAŞI HAZIRLIĞI (kullanıcı isteği, 2026-12-23; tarih sabit; klasör `episodes/2026-12-31-2`)**
   Evde ağaç süsleme ve yılbaşı hazırlığı. Öğretici bölüm + 4 soru, 3B aile oynar (Anne anlatır), `bg="home"`, kurabiye için `mutfak`, dışarısı `winter`.
   Akış önerisi (her adım sahnede yapılır, eşya elde ya da ortada görünür):
   - Süs kutusu açılır: içinden neler çıktı? Renkler (kırmızı, sarı, mavi süs).
   - Ağaç birlikte süslenir: `@cam_agaci` → `@yilbasi_agaci1` → `@yilbasi_agaci2` → `@yilbasi_agaci` (önceki `exit`, yenisi aynı yerde `enter`). Süsleri sayma ve sırayla dizme (kırmızı, sarı, kırmızı, sarı… sırada ne var?).
   - Uras üst dala yetişemez, Baba yardım eder: yüksek yere büyük uzanır. Işığın fişini yalnızca büyükler takar.
   - Yıldız en tepeye: yukarıda / aşağıda / yanında kavramları.
   - Kurabiye süsleme (eller yıkanır, fırını büyükler açar), hediyeyi kendi elimizle hazırlama ve paylaşma, dağınıklığı birlikte toplama.
   - Kardan adam; akşam geriye sayma 10'dan 1'e (`@saat`) ve "Mutlu yıllar!" sevinci, hepsi aynı anda zıplar.
   Pekiştirme soruları (4): "Ağacın tepesine ne taktık?", "Sırada hangi renk süs var?", "Işığın fişini kim takar?", "Birden önce hangi sayı var?" (geri sayım: 3, 2, …?)
   Eşyalar HAZIR (2026-12-23, ücretsiz çizildi, denendi): `@yilbasi_agaci1 @yilbasi_agaci2 @yilbasi_agaci @sus_kirmizi @sus_sari @sus_mavi @yildiz @hediye @isik_dizisi @sus_kutusu @kurabiye @kardan_adam @saat`.
   Denenen yerleşim: ağaç `x=.62,y=.74,size=640,z=-1.2`; elde süs `size=70,tut=<oyuncu no>`; kutu `size=170`; hediye `size=130`.
   Kapak: süslü ağaç + sevinçli Ada ve Uras, başlık "YILBAŞI AĞACI|SÜSLEME", `outfit="party"`, "{DK} DAKİKA". Aranan sözler: yılbaşı ağacı süsleme, yılbaşı hazırlığı, yeni yıl çocuk videosu.
   Listeler: aliskanliklar. Noel Baba ve dinî içerik yok; konu ailece yeni yılı karşılama.
3. Kırmızı balığın renkli taşları / 5 kabarcık — 838M
4. Kayıp oyuncak araba: altında, üstünde, arkasında — 152M/298M
5. Çiftlikte saklambaç: sesinden bil — 523M/197M
6. Traktörle tohum sayma — 288M/123M
7. İtfaiye ağaçtaki kediyi kurtarıyor — 688M
8. Hayvan baş harfleri · Hayvanlar ne yer · El yıkama · Gölgeden hayvan bilmece

**MASAL TAKVİMİ (kullanıcı onayladı, 2026-12-23; aşağıdaki eski sıradan ÖNCE gelir):** çok bilinen ama aramada ilk 10'u zayıf masallar önce.
| Tarih | Masal | Not |
|---|---|---|
| 31 Aralık perşembe 11:00 | Zencefilli Kurabiye Adam | Renk: sarı civciv, pembe domuz, turuncu tilki (RENK_SERISI.md). Mevsimi. `@kurabiye_adam` HAZIR (koşar, zıplar, konuşur). Kaçar, kovalanır, sonunda arkadaş olur; yenmez |
| 7 Ocak perşembe 11:00 | Ağustos Böceği ile Karınca | Renk: yeşil ağustos böceği. `@agustos` ve `@gitar` (`tut=`) HAZIR, `@karinca` var. Emek ve müzik birlikte |
| 14 Ocak perşembe 11:00 | Üç Küçük Domuzcuk Kardan Ev Yapıyor (başlık: "Üç Küçük Domuzcuk Masalı ⛄ Kardan Ev | Renk: bembeyaz ev. Çizgi Film Masal") | KENDİ SERİMİZ, 1. özgün macera (kış) |
| 21 Ocak perşembe 11:00 | Altın Yumurtlayan Tavuk | Renk: altın sarısı yumurta. `@tavuk`; altın yumurta modeli eklenecek |
| 28 Ocak perşembe 11:00 | Karga ile Tilki | Renk: siyah karga, turuncu tilki. `@karga @tilki`; peynir modeli eklenecek |
| 4 Şubat perşembe 11:00 | Çizmeli Kedi | `@kedi`; çizme ve şapka gerekir |
| 11 Şubat perşembe 11:00 | Sihirli Fasulye | aşağıdaki 4. madde |
| 18 Şubat perşembe 11:00 | İki İnatçı Keçi | `@keci @kopru` hazır |
Sonrası: Çirkin Ördek Yavrusu, Kurt ve 7 Küçük Oğlak, Üç Ayı, Kırmızı Başlıklı Kız. 3-4 haftada bir kendi serimiz: en çok izlenen masalın kahramanına yeni macera.
Mevsim masalı, gününden 2-3 hafta önce yayınlanır. 20 Ocak'ta ölçüm yap (docs/MASAL_STRATEJISI.md) ve sırayı sonuca göre güncelle.

Masal günü (perşembe) sırası:
1. ★ Üç Küçük Domuzcuk: her domuzcuk kendi evini tasarlar, kepçe ve mikserle sağlamını birlikte yaparlar — 42M [kullanıldı: 2026-12-22]
2. ★ Bremen Mızıkacıları: dört dost evdeki eşyalardan çalgı yapıp bando kurar (şarkısız; ritim ve sesler) — 14M [kullanıldı: 2026-12-23]
3. ★ Zencefilli Kurabiye Adam: çocukların süslediği kurabiye fırından kaçar, kovalamaca, sonunda arkadaş olur (yenmez) — 101M
4. ★ Sihirli Fasulye: ekilen fasulye bulutlara uzanır, yukarıda hayal ülkesi (Jack ve Fasulye Sırığı teması) — 34M
5. ★ Ağustos Böceği ile Karınca (yaratıcı yorum): böceğin müziği kışın herkesi neşelendirir, emek ve sanat birlikte — 14M
6. Çirkin Ördek Yavrusu: farklı olan yavru kuğu — 22M
7. İki İnatçı Keçi: dar köprüde yaratıcı çözüm, sırayla geçmek — 371M
8. Kurt ve 7 Küçük Oğlak: kapıyı yabancıya açmamak (kurt kibar komşu olur) — 56M
9. Holle Anne: yardımseverlik — 19M
(★ = yaratıcılık)

**Masal temaları (perşembe):**
| Tema (kaynak izlenme) | Bizim yorum fikirleri |
|---|---|
| Zencefilli Kurabiye Adam (101M, 86M, 32M) | Fırından kaçan kurabiye taşıt yarışına karışır, sonunda herkesle paylaşılır (kimse yenmez) · Kaçan top/balon kovalamacası |
| Kurt ve 7 Küçük Oğlak (56M, 39M) | Yabancıya kapıyı açmayan oğlaklar; kurt kibar komşu olur · "Şifreyi bilen girer" güvenlik dersi |
| Üç Küçük Domuzcuk (42M) | Kepçe ve mikserle sağlam ev yapan domuzcuklar · Rüzgârlı günde kardan ev |
| Çirkin Ördek Yavrusu (22M, 13M) | Farklı olan yavru kuğu; herkes kendine özel · Farklı renkli minik tren vagonu |
| Küçük Kırmızı Tavuk (21M) | [kullanıldı: 2026-12-18] · Başka yorum: kamyonlar birlikte yol yapar, açılışta hep birlikte |
| Ağustos Böceği ile Karınca (14M) | Kışa hazırlık; sonunda paylaşma · Sincabın fındık deposu |
| Bremen Mızıkacıları (14M) | Dört hayvan dostu birlikte bando kurar (şarkısız: ritim ve sesler) |
| İki İnatçı Keçi (371M, çizgi film) | Köprüde karşılaşan iki keçi sırayla geçmeyi öğrenir · İki kamyon dar köprüde |
| Pinokyo / Jack ve Fasulye Sırığı (33M, 34M) | Doğruyu söyleyince burnu değil fidan büyür (dürüstlük) · Sihirli fasulye: bitki büyütme |
| Holle Anne / Tembel Kız (19M, 16M) | Çalışkanlık ve yardımseverlik: yardım eden hayvana altın yaprak yağar |

**Öğretici ve yaratıcılık temaları (pazartesi, salı, çarşamba, cuma):**
| Tema (kaynak izlenme) | Bizim yorum fikirleri |
|---|---|
| Renkler (parmak ailesi 1189M) | Boya kovaları devrilen kamyonlar: renkleri karıştır · Yağmurdan sonra gökkuşağı tamiri |
| Kırmızı balık (838M) | Balığın renkli taş toplaması (renkler) · 5 kabarcık sayma · Akvaryum temizliği |
| İş makineleri / itfaiye / polis (688M, 179M, 120M) | İtfaiye ağaçtaki kediyi kurtarır · Polis arabası trafik ışıklarını öğretir · Kepçe şehir parkını kurar |
| Gezegenler (564M) | Uzay roketiyle gezegen turu: sırayla 8 gezegen, büyük-küçük karşılaştırması |
| Çiftlik hayvanları ve sesleri (523M, 197M, 130M) | Çiftlikte saklambaç: hangi hayvan saklandı, sesinden bil · Sabah çiftlik işleri |
| Otobüsün tekerlekleri (464M) | Okul otobüsü güzergâhı: duraklar, sıra bekleme, kemer [kullanıldı: 2026-12-17 otobüs] |
| Çöp kamyonu / geri dönüşüm (314M) | Renkli kutulara ayırma (renk + sınıflama) · Parktaki çöpler |
| Sayılar 1-10 / 1-20 (288M, 131M, 44M) | Traktör tarlaya tohum ekiyor (sayma) · On küçük penguen kaydıraktan iniyor (geri sayma) |
| Spor ve hareket (246M, 181M) | Hayvanlarla sabah sporu: zıpla, eğil, dön (izleyen çocuk katılır) |
| Kayıp nesne araması (Horozumu Kaçırdılar 298M, Kırmızı Araba Nerdesin 152M) | Kayıp oyuncak arabayı ipuçlarıyla bulma (yer bildiren sözcükler: altında, üstünde, arkasında) |
| Şekiller (169M) | Şekillerden araba ve ev yapma · Yol tabelalarındaki şekiller |
| Alfabe (138M) | Hayvan baş harfleri: A-arı, B-balık… (haftada bir harf grubu) |
| Hayvanlar ne yer (118M) | Hayvanat bahçesinde yemek saati (eşleştirme sorusu) |
| El yıkama, yemek yeme (73M, 62M) | Kirli elle mikrop dansı, sabun köpüğü · Sebzelerden yüzlü tabak |
| Bilmece: hangi hayvanım (50M) | Gölge ve sesten hayvan bilme (pekiştirme sorularıyla uyumlu) |

## Taşıtlar (öncelik)
- [x] 2026-12-07 Kamyon Çamura Saplandı! Kepçe, Vinç ve Çekici Kurtarıyor — kaynak: "Rescue the truck from the pit with excavator and crane truck" 294M, "Ekskavatör ... Şehirdeki Süper Oyunlar" 180M
- [x] 2026-12-10 Çöp Kamyonu Sabah Turunda: Çöpleri Ayırıyoruz (geri dönüşüm) — "Bir çöp kamyonu atıkları geri dönüştürür" 315M; ayrıca "Çöp kamyonu Hikayeler" 8,8M, "Çöp Hazinesi Avı" 7M
- [x] 2026-12-14 Kepçe Kumda Saklı Oyuncakları Buluyor — "Kids Playing with JCB to Uncover Hidden Toys from Sand" 169M
- [ ] Traktör Bahçede Hasat Yapıyor: Meyve ve Sebze Topluyoruz — "Harvesting Fruits and Vegetables with Tractors" 320M
- [ ] Traktör Kayıp Sayıları Buluyor (sayılar hikâye içinde) — "Oliver Rides a Tractor and Finds Lost Numbers" 124M
- [x] Otobüs Duraktan Durağa: Kim Biniyor, Kim İniyor? — "Otobüsün Tekerleği" 463M, "Bak Otobüs Geliyor" 152M [kullanıldı: 2026-12-17]
- [ ] Kırmızı Araba Kayboldu, Nerede? — "Kırmızı Araba Nerdesin" 149M
- [ ] İtfaiye, Polis ve Ambulans Aynı Gün Yardıma Koşuyor — "Excavator, Tractor, Fire Trucks & Police Cars for Kids" 687M

## Hayvanlar (öncelik)
- [ ] Horozumu Kaçırdılar! Çiftlikte Kayıp Horozu Arıyoruz — "Horozumu Kaçırdılar" 298M + 105M
- [ ] Kırmızı Balık Gölde: Balık Nerede Yaşar, Ne Yer? — "Kırmızı Balık" 832M, "Kırmızı Balık Gölde" 303M
- [ ] Çiftlikte Yavrular Kayboldu: Hangi Yavru Hangi Annenin? — "Tonton Dede'nin Çiftliği'nde hayvanlar ve yavruları" 141M
- [ ] Beş Küçük Ördek Gezmeye Gitti (sayılar hikâye içinde) — "Beş Küçük Ördek" 125M
- [ ] Arı Vız Vız: Arı Çiçekten Çiçeğe Bal Topluyor — "Arı Vız Vız" 300M + 216M
- [ ] Köprüde Karşılaşan İki Keçi: Sırayla Geçmeyi Öğreniyoruz — "Bir Köprüde Karşılaşmış İki İnatçı Keçi" 371M
- [ ] Kirpinin Ormanda Macerası — "Kirpinin Macerası" 239M

## Kullanıcının örneği (2026-12-04): Defne ile Tav Tav "Ellerim Tombik Tombik" (Shorts, 24M) ve aynı kanalın en çok izlenenleri
Ortak özellik: tek akılda kalan söz + vücutla yapılan hareket + temizlik/rutin ya da dans; 15-30 sn Shorts ve uzun videoda şarkı bölümü.
- [ ] Ellerim Köpük Köpük! Temizlik Şarkısı: eller, dişler, saçlar, tırnaklar (kendi sözlerimiz, kendi ezgimiz) — "Ellerim Tombik Tombik" 24M
- [ ] SAĞ! SOL! ZIPLA! DUR! Hareket Oyunu (Shorts serisi, Anne komut verir, çocuklar yapar) — "Sağa Esne! Sola Esne!" 1,6M, "Sağ! Sol! DUR!" 278K
- [ ] Sessiz Ol, Aslan Uyuyor! Tıp! (sus oyunu) — "Aslan Baba Geliyor! Kaplan Anne Geliyor! Tıp!" 1,7M
- [ ] On Küçük Penguen Sahnede: Hep Birlikte Sayalım — "10 Küçük Penguen Sahnede" 937K
- [ ] Mutluysan Zıpla! Duygular Hareket Şarkısı — "MUTLU! MUTLU! MUTLU!" 284K

## Kullanıcının örneği (2026-12-04): Lion Family Türkçe "Yürüyen merdivende oynamayın" ve benzerleri
Ortak özellik: gündelik bir yerde bir karakter kuralı bozar, komik ama zararsız bir "eyvah" yaşanır, Anne doğrusunu gösterir,
sonunda herkes kuralı birlikte uygular. Kapak: DOĞRU ✓ / YANLIŞ ✗ bölünmüş ekran. Haftada 2 bölüm bu türdendir (kullanıcı, 2026-12-23); güncel liste docs/DIKKAT_VIDEOLARI.md, aşağıdaki eski liste yalnız fikir içindir.
Kaynak izlenmeler: "Yürüyen Merdivende Dikkatli Olun" 14M, "Kısa bacaklar ve uzun bacaklar" 17M, "Parkta Kaza!" 4,6M,
"Bir otobüste dört bebek" 5,5M, "Bir yavru köpeği kurtarmak" 5,3M, "Asansördeki dört unsur" 1,2M, "Okuldaki ilk gün" 3M.
- [ ] Yürüyen Merdivende Oynamayız! Tutunur, Sırayla Bineriz (@yuruyen_merdiven çizimi gerekir)
- [ ] Asansörde Kurallar: Düğmeye Büyükler Basar, Kapıdan Uzak Dururuz (🛗)
- [ ] Parkta Kaydırak Sırası: İtişmeyiz, Sırayla Kayarız (🛝)
- [ ] Otobüste Oturur, Tutunuruz: Dört Arkadaş Otobüste (🚌)
- [ ] Karşıdan Karşıya Geçerken: Dur, Bak, Dinle, Elini Ver (🚦)
- [ ] Havuz Kenarında Koşmayız: Kaygan Zemin (🏊)
- [ ] Mutfakta Ocak Sıcak, Dokunmayız! (🍳)
- [ ] Kapı Arasına Parmak Sıkışmasın (🚪)
- [ ] Markette Kaybolursam Ne Yaparım? (🛒)
- [ ] Kısa Bacaklar, Uzun Bacaklar: Büyük-Küçük Karşılaştırma (zıtlar hikâyesi)
- [ ] Hastalandım: Doktora Gidiyoruz, İlacı Büyükler Verir (🩺)
- [ ] Yavru Köpeği Kurtarıyoruz: Büyüklerden Yardım İsteriz (🐶)

## Diğer (haftada en fazla 2)
- [ ] Gezegenlere Yolculuk: Roketle Uzaya Çıkıyoruz — "Gezegenler" 562M
- [ ] Zıtlar Parkta: Büyük-Küçük, Hızlı-Yavaş (Türkçe) — "Zıt Kelimeler" serisi 1,2 milyar
- [ ] Anne Karnım Acıktı: Kahvaltıda Ne Var? — "Anne Karnım Acıktı" 160M, "Anne Bu Ne? Kahvaltı" 132M
- [ ] Sağlıklı Dişler ve Çürük Dişler: Diş Neden Ağrır? — "Sağlıklı Dişler ve Çürük Dişler" 113M
- [ ] Ce-ee! Saklambaç Oynuyoruz: Bebek Nerede? — "Ce-eee Şarkısı" 141M
- [ ] Zıpla, Koş, Dön: Hareket ve Spor Günü — "ZIPLA! Spor Şarkısı" 242M

## Masallar (perşembe; kullanıcı, 2026-12-23)
Kaynaklar: masal.org (çocuk/Ezop/La Fontaine/Keloğlan/Türk masalları), uykumasallari.com (2 yaş, hayvan, kısa masallar),
TRT Çocuk Ebeveyn Akademisi masallar. **Klasik masallar** (herkesin): olay örgüsünü kendi sözlerimizle anlat.
**Site yazarlarının modern masalları:** yalnızca tema; kendi hikâyemizi yaz. Kullanılanı `[kullanıldı: TARİH]` diye işaretle.

Klasik (öncelik; 2-5 yaş, hayvan kahramanlı):
- Tavşan ile Kaplumbağa (Ezop) — acele eden değil, vazgeçmeyen kazanır. 🐇🐢 · arka plan: park [kullanıldı: 2026-12-08]
- Ağustos Böceği ile Karınca (La Fontaine) — kışa hazırlık, çalışkanlık, sonunda paylaşma (yumuşak son). 🦗🐜 · winter/park
- Aslan ile Fare (Ezop) — küçük dost da büyük yardım eder. 🦁🐭 [kullanıldı: 2026-12-09]
- Güvercin ile Karınca (La Fontaine; masal.org) — iyilik iyilik getirir. 🕊️🐜 · park
- Tilki ile Üzümler (Ezop; masal.org) — ulaşamadığımıza "ekşi" demeyelim, yeniden deneyelim (yumuşak ders). 🦊🍇 [kullanıldı: 2026-12-11]
- Açgözlü Köpek (Ezop; masal.org) — sudaki yansıma; elindekinin kıymetini bil. 🐶🦴 · sea/park
- Karga ile Testi (Ezop) — akıl ve sabırla çözüm (taş taş su yükselir; sayma ile birleşir). 🐦‍⬛🫙 [kullanıldı: 2026-12-15]
- Geveze Kaplumbağa (Kelile ve Dimne; masal.org) — dinlemek de önemlidir (düşme yumuşatılır, göle "pat" diye iner). 🐢🦆
- Kuruyan Gölün Kurbağaları (masal.org) — birlikte düşünüp karar verelim. 🐸
- Karınca ile Fil (masal.org) — küçük-büyük dostluğu. 🐜🐘
- Akıllı Tavşan / Zalim Aslan ile Bilge Tavşan (Kelile ve Dimne) — akıl güçten iyidir (aslan suya bakar, kimse yenmez). 🐇🦁
- Fil Kralı ile Fare Kralı (Ezop; masal.org) — küçüklere yardım. 🐘🐭
- Kurt ile Turna (La Fontaine; masal.org) — teşekkür etmeyi bilmek (kurt kibar olmayı öğrenir). 🐺🦩
- Pelikan Kuşu ile Kurt (masal.org) — yardımlaşma. 🦩🐺
- Keloğlan ile Sihirli Sofra (masal.org) — paylaşma; Keloğlan bizim çizimimizle değil, anlatıcı Anne'nin kitabındaki resimle (emoji 👦🍲).
- Gökten Düşen Üç Elma / Akıllı Çoban / Kıymetli Tuz (Türk masalları; masal.org) — 4-5 yaş, sade anlat.
- Üç Küçük Domuzcuk (halk masalı) — sağlam ev (kurt üfler, kaçar; inşaat makineleriyle birleşebilir). 🐷🐺🧱
- Kırmızı Tavuk (halk masalı) — işe yardım eden ekmeği paylaşır. 🐔🌾🍞 [kullanıldı: 2026-12-18; sonu yumuşatıldı: özür + paylaşma]
- Kocaman Şalgam (halk masalı) — hep birlikte çekince çıkar (sayma + yardımlaşma). 🥕👵🐶🐱🐭 [kullanıldı: 2026-12-16, "Kocaman Havuç" adıyla, hayvan kahramanlarla]

Tema (modern site masallarından yalnızca fikir; uykumasallari.com 2 yaş listesi):
- El yıkamayı unutan hayvan (ayı/timsah) → kendi hikâyemiz: Uras'ın oyuncak ayısı ve sabun köpükleri.
- Kışa hazırlanan karıncalar · Son kurabiyeyi paylaşan kedi · Kuruyan ağaca su taşıyan fil · Denizi temizleyen yunus ·
  Yardımsever sincap · Herkese eşit davranan zürafa · Uyuyamayan zürafa (uyku masalı) · Minik tırtılın renkleri · Korkuyla arkadaş olma.

## MiniBebe incelemesi (2026-12-06): çok izlenen konu kalıpları
Tanıdık tek kahraman + tek kazanım. Bizim karakterlerimiz ve sözlerimizle:
- Beş küçük ördek → sayma (5'ten geriye) · Kırmızı balık → renkler · Parmak ailesi → renkler/aile · Çuf çuf tren → taşıt sesi ·
  Meyveler/sebzeler (yüzlü meyveler) → adlar ve renkler · Temiz ol → el yıkama/diş fırçalama · Dedemin çiftliği → hayvan sesleri ·
  "...seviyorsan alkışla" → katılımlı oyun şarkısı · Ninni/uyku → akşam bölümü ve masal.

