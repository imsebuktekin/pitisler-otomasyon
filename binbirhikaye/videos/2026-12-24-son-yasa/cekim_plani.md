# SON YASA: yönetmenlik planı

Senaryo: `senaryo_12dk.md` · Kurallar: `.claude/skills/belgesel-sinema/SKILL.md`
Anlatım metni değişmedi. Bu dosya yalnızca nasıl çekileceğini ve kurgulanacağını belirler.

## Renk dili
- **Kırmızı:** kural. Lamba, fener, yüzüğün ipi. Başka hiçbir yerde baskın kırmızı kullanılmaz.
- **Altın:** umut ve birliktelik (kutlama, vadi).
- **Soğuk mavi-yeşil:** düzenin çöküşü.
- **Parlak mavi:** ölümcül çekicilik (Liste ekranı, Goiânia tozu). İkisi bilerek aynı tondadır.
- **Yeşil:** son sahneye kadar öne çıkarılmaz, yeşil ışığa saklanır. Vadinin yeşili soluk tutulur.

## Bölümler
| Bölüm | Ana teknik | Geçiş (sonrakine) | Ses |
|---|---|---|---|
| 1 Kırmızı ışık | Vinçle açılış, sönen lambaya yavaş yaklaşma | Film adından siyaha kesme | Lamba sönünce müzik de kesilir |
| 2 Kutlama | El kamerası, uçuşan kâğıtlar, hızlı kurgu; sonda sabit kapı planı | Kilit sesi önden | Coşku birden susar, iki kilit sesi kalır |
| 3 Şişe | Şişeye ayrıntı planı, 1937'de donuk renk | Kaşık → kaşık eşlemesi | Saat tıkırtısı |
| 4 Kapı | Uzun koridorda sabit kamera, ışıklar sırayla söner | Son ışıkla siyaha kesme, 1 sn karanlık | Su sesi karanlıkta sürer |
| 5 Fotoğraf | Yabancı çift alt açıdan, Kerem göz hizasında, Elif merdivende üst açıdan | Kapanan kapı kadrajı örter | Müzik yok, yalnızca oda sesi |
| 6 Liste | Yüzlerde ekran ışığı; ekrandan karşı pencereye odak kaydırma | Perdenin kapanmasıyla örtme | Tek pes darbe: "ona bakıyor" |
| 7 Gerçek olaylar | Belgesel el kamerası, yer ve yıl yazısı | Bisiklet tekeri → arabanın tekeri eşlemesi | Kalabalık uğultusu |
| 8 Mavi ışık | Karanlıkta mavi parıltıya yavaş yaklaşma, mühendise sabit plan | Gösterge ışığı → kulenin ışığı eşlemesi | Alçak elektrik uğultusu |
| 9 İmza | Kuyrukta çok genel plan, imzada ayrıntı planı, giden arabadan geri çekilme | Kalan sesle geçiş: üç vuruş sürer | Üç vuruş dışında sessizlik |
| 10 Fener | 1. bölümle **aynı kadraj**, fener lambanın durduğu yerde | Fener söner, siyaha kesme | Müzik, ekran aydınlanınca geri döner |
| 11 İlk yasa | Altın ışık, 7 yaş → yetişkin Elif eşlemesi (beyaz tutam aynı yerde) | Taşa vuran parmağın sesi önden | Müziğin karakteri değişir, ilk sıcak ezgi |
| 12 Yeşil ışık | Kamera arka koltuktaki Elif'e döner; araba gidince 1. bölümün kadrajı, ters yönde vinç | Lamba yeniden kırmızı, sonra ışık kadrajı doldurur | Son saniyeler sessiz |

## Vurucu anlar: yazı, çizgi, toz ve kırmızı ışık
Kullanıcı isteği (26 Aralık 2026): ikinci introdaki efektler uzun filmde de anlatımın vurucu yerlerinde kullanılacak. Araç: `intro2.py`.

**Kurallar**
- Bölüm başına en çok bir büyük an (6. bölümde iki). Vuruş azaldıkça güçlenir.
- Yazı, sözcük söylenirken ya da hemen ardından gelir. Vuruştan önce müzik 0,25-0,75 sn kesilir, sonra en az 1 sn konuşulmaz.
- Anlamlar sabit: **krem yazı** = yürürlükteki kural, **kırmızı çizgi** = silinme, **toz** = kaybolan güvence, **kırmızı ışık** = kuralın kendisi.
- Toz 11. bölüme kadar hep dağılır, orada ilk kez **birleşir**. Bütün filmin karşılığı bu andır.

| Bölüm | Cümle | Ekranda | Tam ekran |
|---|---|---|---|
| 1 | bütün bölüm | İkinci intro olduğu gibi | hazır |
| 2 | "Cezalar, izinler, yasaklar" | Üç sözcük meydanın üstünde sırayla çizilir, tozu uçuşan kâğıtlara karışır | - |
| 3 | "İçinde ne olduğunu söylemek, artık kimsenin görevi değil" | Şişenin etiketindeki yazı çizilip toza dönüşür, etiket boş kalır | - |
| 4 | "Kimse dönmüyor" | Siyahta tek kırmızı ışık, titrer ve söner | 3 sn |
| 5 | "Biz de öyle" | Nüfus kaydı: ADI ELİF, BABASI KEREM. Yalnızca KEREM çizilir ve dağılır | 5 sn |
| 6a | "Öldürmeyeceksin" | ÖLDÜRME. geri gelir; bu kez **tamamen sessiz** çizilir | 5 sn |
| 6b | "Ve kendi adını görüyor" | İntrodaki yasa sayfasının aynısı, bu kez satırlarda kural yerine isim ve fiyat; ortada KEREM kalır | 10 sn |
| 7 | "Yalnızca... on altı saat" | 16 SAAT, siyahta, arkasında cılız siren | 4 sn |
| 8 | "Işık saçan hiçbir şeye dokunma" | DOKUNMA. karanlıkta; harfleri mavi parıltı aydınlatır | - |
| 9 | "küçük satırın üstünü çizip imzalıyor" | Sözleşmenin küçük satırı; kırmızı çizgiyi bu kez **Kerem** çeker | 8 sn |
| 10 | "Listeye yeni bir isim ekleniyor" | Fener söner. Listede KEREM, bu kez yanında fiyat sütunu boş | 4 sn |
| 11 | "Hiç kimsenin adına, fiyat biçilemez" | Filmde silinen bütün kuralların tozu geri gelir ve taşın üstünde bu cümleyi yazar | 8 sn |
| 12 | "Komşunuz... ne yapardı?" | İntronun açılışı tersine: lamba büyür, kadrajı doldurur, sönmeden siyaha kesilir | 6 sn |

Tam ekran anların toplamı 53 sn. Bu saniyeler kodla üretildiği için video kredisi istemez.

## Senaryonun yapı ölçümü
Oranlar anlatımın karakter sayısına göredir.
- **İkinci dönüş yerinde:** Kerem'in imzası %62-73.
- **Doruk yerinde:** fener sahnesi %73-83.
- **Dikkat:** 7. ve 8. bölümlerde (%45-62) ağırlık gerçek olaylarda, Kerem ile Elif az görünüyor. Çözüm: 7. bölümün başına, ortasına ve 8. bölümde Goiânia'dan sonraya 3-4 saniyelik Kerem-Elif planları (yolda yürüyüş, boş binada uyku, parıltıya uzanan eli tutma). Metin aynı kalır, anlatım bu planların üstünden sürer.

## Üretim sırası
1. Kerem, küçük Elif, 12 yaş ve yetişkin Elif için karakter görselleri, kullanıcı onayı.
2. En zor geçişin denemesi: 11. bölümdeki beyaz tutam eşlemesi. Çalışmazsa sert kesmeye dönülür.
3. Bölüm bölüm üretim, her bölümde ritim ve kare denetimi.
4. Hobbes alıntısının kaynağı üretimden önce doğrulanacak.
