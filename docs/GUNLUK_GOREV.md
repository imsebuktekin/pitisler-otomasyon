# Pitişler — Günlük Bölüm Görevi

> **KANAL PAKETİ (kullanıcı onayladı, 2026-12-24 itibarıyla GEÇERLİ; eski süre, etiket ve kapak yazısı kurallarının yerine geçer; dayanağı docs/KANAL_PAKET_ANALIZI.md):**
> 1. **Kapak köşesi:** sağ üstte Uras ile Ada'nın **yalnız kafaları** (maskot, Uras önde, her mevsim AYNI ve şapkasız (kullanıcı, 2026-12-25; mevsim yalnız kapak sahnesinde ve videoda), altlarında oval logo; tasarım kalıbı; `engine/thumb.js` kendisi çizer). O alana (x > .72, y < .38) kahraman ya da eşya koyma.
> 2. **Kapak yazısı:** en çok **3 kelime** ve velinin yazacağı bir **arama sorgusu** ("KEMER NASIL|TAKILIR?"). Süre etiketi başlıktan küçük kalır, kenar boşluğu dardır (kullanıcı, 2026-12-24: "%30 küçült, başlıktan çok dikkat çekiyor"; motor kendisi çizer, boyunu değiştirme) ve **yalnız dakikayı** yazar ("11 DAKİKA"); konu ya da soru sayısı YAZMAZ (kullanıcı, 2026-12-24). Sen yalnız `badge="{DK} DAKİKA"` yaz. Sol altta dursun (`badge_yer="sol"`; sağ altı YouTube'un süre yazısı kapatır), köşede genişliğin %28'i, yüksekliğin %18'i kadar yer boş kalsın.
> 3. **Kapak rengi canlı** (doygunluk en az ~0,54, kendiliğinden). Kapakta gerçek olay anı: `kare=dict(replik="c2s0l3", ek=.6, zoom=1.2, x=.4, y=.5)` filmden kare alır.
> 4. **Başlık en çok 62 karakter** (Shorts dahil): aranan cümle + olay + "| Pitişler". Uzunsa `make_episode.py` durur. Masal adı uzunsa sondaki "| Pitişler" düşer.
> 5. **Süre en az 6 dakika**, konuya göre uzar. Yeni öykünün uzunluğunu ElevenLabs kredisi belirler (dakikası ~400-550 kredi; bölüm sınırı aynı: 3.000, cuma 4.500).
> 6. **TEKRAR YOK (kullanıcı, 2026-12-26: "son videoların hepsinde kepçe, damperli kamyon var, çok tekrarlıyorsun"):** yeni öykü başta gelir; arkaya eski öykü ancak son 30 günde HİÇBİR videoda (kendi günü, pazar derlemesi, başka videonun arkası) görünmediyse eklenir. Uygun öykü yoksa hiçbir şey eklenmez, video kısa kalır: **kısa video, tekrardan iyidir**. Seçimi `make_episode.py` yapar, `arka`'ya elle öykü YAZMA. Kepçe, damperli kamyon, vinç gibi iş makineleri 30 gün boyunca yeni öyküde de kullanılmaz (`make_episode.py` durur). Konu seçerken son 14 günün konularına ve kahramanlarına bak, aynısını seçme. Arkaya öykü eklenmiyorsa video kısa bir vedayla biter. Pazar videosuna eklenmez.
> 7. **Tek tıkla abone** bağlantısı açıklamanın başındadır (kendiliğinden).
> 8. **Mevsime uygun giyim ve tema:** senaryoda yine `@ada3 @uras3 @anne3 @baba3` yaz; kıyafeti `tools/mevsim.py` seçer (kış dışarısı: bere, atkı, bot; ev, okul ve araba içi: uzun kol). Kışın dış sahneye `bg="winter"` ya da `"park@kis"` ver; olayı da mevsimden seç (kar, yılbaşı, yağmur, plaj…).

> **GEÇERLİ KURAL:** Günlük bölümler **en az 6 dakika** (yukarıdaki KANAL PAKETİ), bölüm başına **en fazla 3.000 ElevenLabs kredisi** (cuma: 4.500); pazar yeni seslendirme yok. Sabah mesajı bu belgeyle çelişirse bu belge geçerlidir.
>
> **AĞIRLIK RENKLERDE (kullanıcı, 2026-12-27: "çok tutulan renkler konusuna odaklan… videoları renklere bağla, hem kapak hem başlıklarda, çünkü en çok beğenilen konumuz o"):** haftalık program aynı kalır, ama her yeni video bir renk sorusuyla anlatılır; başlıkta ve kapakta renk görünür. Kurallar, hazır senaryolar ve kapaklar: **docs/RENK_SERISI.md** (bölüm yazmadan önce oku). Renk ortak temadır, TEKRAR YOK kuralını bozmaz: olay ve kahraman her videoda başkadır. Masalda aranan masal adı başta kalır.
>
> **HAFTALIK PROGRAM (kullanıcı, 2026-12-23 gecesi; 25 Aralık 2026'dan itibaren GEÇERLİ TEK PROGRAM, eski programların yerine geçer):**
> | Gün | Video | Saat |
> |---|---|---|
> | Pazartesi, salı, cumartesi | Öncelikli konular: pazartesi karton, salı sebze ya da balon, cumartesi **eğitici dikkat videosu** (hepsi YENİ bölüm) | 11:00 |
> | Çarşamba | Gezegenler sırayla → hepsi tek videoda → dinozorlar | 11:00 |
> | Perşembe | **2 video:** masal + **eğitici dikkat videosu** | 11:00 + 13:00 |
> | Cuma | Yaratıcılık (10 dakikadan uzun) | 11:00 |
> | Pazar | Derleme: pazartesi + salı + perşembe 13:00 + cumartesi (4 video) | 11:00 |
>
> **Her video için Shorts, 17:00.** **Eğitici dikkat videosu** = araba, yürüyen merdiven, okul, asansör gibi yerlerde çocuğun dikkat edeceği şeyler (docs/DIKKAT_VIDEOLARI.md). Tarih tarih konular: docs/KONU_HAVUZU.md "YAYIN TAKVİMİ". 24 Aralık'ta yalnız araba güvenliği bölümü yayınlanır (Shorts 18:00): hazır ve onaylı ilk üç bölüme DOKUNMA, devamını ve 4 soruyu `episodes/2026-12-24/source.py` başındaki talimata göre ekle, 95 saniyelik örneği tek başına yayınlama. Bu program ondan sonra başlar.
>
> **BAŞLIK VE ZAMAN DAMGASI = ARAMA SORGUSU (kullanıcı, 2026-12-23):** Başlık konuyla birlikte seçilir ve velinin arama kutusuna yazma ihtimali en yüksek cümleyle başlar (`python3 tools/arama.py "konu"`; seçilen cümle `EP["arama"]`). Açıklamadaki bütün zaman damgaları da arama sorusu gibidir: "Arabada çocuklar nereye oturur?" (her bölümde `ara="...?"`).

Bu görev her sabah otomatik çalışır. Gönderim yapılınca GitHub Actions videoyu oluşturur ve **uzun videoyu 11:00'de,
Shorts'u 17:00'de** (Türkiye saati) yayına alır. Denetim çizimi en geç **07:45**, onaylı READY en geç **09:15** ("Denetçi" bölümü).

- **HAFTALIK PROGRAM:** yukarıdaki tablo. Uygulaması:
  - **Pazartesi, salı, cumartesi, perşembe 13:00 ve çarşamba** = olay içinde öğretici video (yeni öykü en az 6 dk, arkasında eskiler) + sonda PEKİŞTİRME SORULARI (`badge="{DK} DAKİKA"`) + Shorts.
  - **Perşembe 11:00** = masal ("Masal günü" bölümü). **Cuma** = "Cuma: Yaratıcılık günü" bölümü.
  - **Perşembenin ikinci videosu ayrı klasördedir:** `episodes/<tarih>-2` (ör. `episodes/2027-01-07-2`), içinde `EP["date"]="2027-01-07"` ve `EP["saat"]=13`. Önce 11:00 videosunun READY'si
    (en geç 09:15), sonra ikincininki (en geç 10:30) gönderilir. İlki bitince ikincisinin çizimi kendiliğinden başlar. Yetişmesi için ikinci bölümün metnini çarşambadan yaz.
  - **Cumartesi artık derleme DEĞİL, yeni bölümdür.** Derleme yalnızca pazar: `python3 tools/make_compilation.py $D` pazartesi, salı, perşembe 13:00 ve cumartesiyi kendisi seçer, Shorts'unu da kurar.
- **Shorts "ilgili video":** YouTube'un programlama arayüzünde bu alan yok (2026-12-23'te bakıldı), Studio'da elle seçilir. Yayın betiği `docs/ILGILI_VIDEO.md`'ye hazır listeyi yazar
  (Shorts'un Studio bağlantısı + seçilecek uzun video). Sabah raporunda bu bağlantıyı ver. Shorts açıklamasının ilk bağlantısı zaten o uzun videodur.

## Kanal kimliği (değiştirme)
- **Fon müziği konsepte göre (kullanıcı onayı, 2026-12-23):** `tools/build.py` kendisi seçer: öğretici bölümler `bg_ogretici` (neşeli marimba), masallar `bg_masal`
  (oyunbaz piyano), cuma `bg_yaratici` (zıplayan piyano, akustik davul; onaylı), pazar derlemesinde her bölüm kendi gününün müziğiyle. Hepsi yalnızca **ACE-Step 1.5** ile
  üretildi (ücretsiz, MIT; betikler `tools/muzik/`); başka yerde müzik üretme. Tarz: çocuksu ama yenilik ve heyecan veren; belgesel ya da pop havası YOK. Sabah bölümünde yeni müzik üretilmez.
- **RİTİM: SESSİZ BOŞLUK YOK (kullanıcı, 2026-12-23):** **ONAYLANDI, 24 Aralık 2026'dan itibaren TÜM videolarda sabit (kullanıcı: "tempo, vurgu, tonlama, hız ve aralar gayet iyi, bunu koru"): hız 1,03 + cümle arası 0,79 sn (kullanıcı aynı gün önce %20, sonra %10 artırttı); kullanıcı istemeden DEĞİŞTİRME.** Örnek: `episodes/2026-12-24`.
  Anlatıcı hızı 1,03 kat (`SPEECH_TEMPO`; kullanıcı "çok iyi, hiç oynama" dedi, DEĞİŞTİRME; 1,4 ve 1,2 fazla hızlıydı, 1,14 %10 yavaşlatıldı).
  Her an ya anlatım ya müzik ya görsel hareket olur. `tools/build.py` kendiliğinden uygular: replik arası 0,79-1,00 sn, "?" ile biten
  ya da "sen de …" repliğinden sonra en çok 1,71 sn, bölüm geçişi 1,2-1,5 sn, açılış 4,5 sn; konuşma yokken fon müziği yükselir.
  4 sn'den kısa `pause` değerleri kısaltılır. 4 sn ve üstü `pause` yalnız konuşmasız HAREKET sahnesi içindir (cuma yapımı) ve o sürede
  sahnede sürekli bir şey olmalıdır; `wait=True` beklemeyi aynen korur, çok nadir kullan.
  Bu belgedeki eski süre hedefleri (7-8, 6-7 dk) ve "pause ile süre doldur" önerileri GEÇERSİZ: video en az 6 dakikadır.
  Daha uzun olsun istiyorsan kredi sınırı içinde daha çok olay ve cümle yaz. Cuma yine 10 dakikayı geçer.
- **ANLATICI VURGUSU (kullanıcı, 2026-12-23; onaylandı, TÜM KARAKTER SESLERİ için kalıcı):** Kimse düz okumaz, oynar: Anne, Baba, Ada, Uras, hayvanlar.
  Hız (1,03 kat, en çok 14,4 harf/sn), cümle araları ve vurgu düzeni her seste aynıdır. Her repliği yazarken "burada ne hissettiriyorum?" diye sor:
  - **Duygu etiketi** duygunun değiştiği yere yazılır, cümle içinde değişebilir: `[warmly]` sıcak anlatım, `[excited]` coşku, `[curious]`
    merak, `[whispers]` sır/gerilim, `[sad]` üzüntü, `[gasps]` şaşkınlık, `[playful]` oyun ve hayvan sesi, `[mischievously]` muzip fikir,
    `[shouting]` tek doruk kelime, `[deep voice]` kurt/ayı/aslan. Replikler hep aynı etiketle başlamasın.
  - **Vurgu:** `*kelime*` yaz (seslendirmeye BÜYÜK gider, ekranda normal görünür). Cümlede EN FAZLA bir kelime: yeni bilgi, sayı, sürpriz
    ya da güvenlik kuralı ("Kemerimizi *her* yolculukta takarız."). Repliklerin %30-60'ında olsun.
  - **Sayma basamak basamak yükselir:** `[whispers] Bir... [excited] iki... [shouting] *üç!*` Asla "Bir, iki, üç" diye düz okunmaz.
  - **Zıtlık:** büyük olaydan önce sesi alçalt (`[whispers]`, "..."), olayda yükselt. Hep coşkulu ses de tekdüzedir.
  - **Aktarılan söz:** kahraman kendi duygusuyla, sonra anlatıcıya dönüş: `[mischievously] Üst üste çıkalım! [warmly] demiş eşek.`
  - **Önemli/dikkat edilecek yer** (güvenlik, ders cümlesi): `[slowly]` + tek vurgu.
  - Sahnenin replikleri tek seferde birlikte üretilir (arada `[pause]`); model bağlamı duyar. Kesim: `tools/kes.py`, süreler
    `creative_get_flow_run_status` yanıtındaki `words` listesinden okunur (ücretli yazıya dökme gerekmez).
  - `make_episode.py` tekdüze kalan metinde uyarır; uyarı varken seslendirme yapma. Örnek: `episodes/2026-12-23/source.py`.
- **BİRLİKTE SEVİNME (kullanıcı, 2026-12-23):** "Hep birlikte" denince sahnedeki HERKES aynı anda sıçrar: `do`ya hepsini yaz
  (`{i: dict(act="happy") for i in range(4)}`). Üst üste duran kule kendiliğinden tek beden gibi zıplar. `bekle=1.6` hareketi sözdeki ana
  denk getirir ("üç!"), `sure=12` sevinci uzatır.
- **Araba içi ve emniyet kemeri:** `@araba_ici` (yandan kesit araba, sağa gider; `surus=True`, yolda giderken `act="drive"`) ve oturan hayvan:
  oyuncuya `otur=True` (başta takılıysa `kemer=1`), sözde `do={0: dict(kemer=1, bekle=.5, kemer_sn=2.0)}` kemeri çeker, toka yeşile döner. Ses: `"sfx": "klik", "sfx_at": 2.72`
  (`sfx_at`: replik başından kaç saniye sonra). Koltuk yerleri hazır: `episodes/2026-12-24/source.py` içindeki `ici()`; sayıları değiştirme. Dört ayaklı her hayvan oturabilir.
  Koltuktan koltuğa zıplama: `do={0: dict(act="happy", to=.325, dur=1.4, hop=1)}`.
- **"DEDİ / DEMİŞ" (kullanıcı, 2026-12-23):** Aktarılan her söz "demiş" (masal) ya da "dedi" (öğretici) ile bağlanır ve söyleyeni
  belli eder: "Üst üste dizilelim! demiş eşek.", "Kemerimi taktım! dedi Uras." İki noktayla bırakılmaz. Sözü kahraman kendi
  sesiyle söylüyorsa (Ada, Uras, Baba repliği) gerekmez. `make_episode.py` atlanan yerlerde uyarır.
  Cuma yaratıcılık videosu yine **10 dakikayı geçer** (konuşmasız yapım sahneleri ve "Sen de yap" beklemeleriyle uzatılır).
  Yazarken replikleri yavaşlatmak için uzatma; cevap beklemeleri (`pause`) değişmez.
- **SESLER (kullanıcı, 2026-12-23: "karakter ve hayvan sesleri gerçeğe yakın olsun", örnekleri "hepsi süper" diye onayladı):** `assets/sfx/` hayvanları artık gerçek kayıttır
  (inek, köpek, kedi, horoz, tavuk, kurbağa, aslan, koyun, at, ördek, baykuş, karga, kurt; kaynak `assets/sfx/KAYNAK.md`). 3B hayvan (`@inek`…) sahneye girince ya da
  konuşunca `build.py` sesini kendisi çalar. Yeni müzik ve müzikal efekt yalnızca **ACE-Step 1.5** ile üretilir (`tools/muzik/`); sabah bölümünde yeni efekt üretilmez, depodakiler kullanılır.
  Toplu sevinçte (2+ kahraman aynı replikte happy/cheer/jump/spin) yalnızca TEK kısa yumuşak alkış çalar; aynı anda en fazla 2 efekt
  (`tools/build.py` `thin_sfx`). Senaryoda aynı replikte her hayvana ayrı `snd=` verme.
- **VİDEO GİRİŞİ (kullanıcı kuralı, 2026-12-19):** Girişte kimse kendini tanıtmaz: **"Merhaba, ben İbrahim / ben Ada / ben Uras…"
  repliği YOK.** Videoyu Anne açar ve ilk cümle konuyu söyler: **"Merhaba çocuklar! Bugün … öğreneceğiz."** ya da
  **"Merhaba çocuklar! Bugün … yapacağız."** (masal günü: "Merhaba çocuklar! Bugün … masalını dinleyeceğiz."). Örnekler:
  "Merhaba çocuklar! Bugün otobüsle sayı saymayı öğreneceğiz.", "Merhaba çocuklar! Bugün renkleri karıştırıp yeni renkler yapacağız."
  Ardından doğrudan olaya geçilir (Baba, Ada, Uras ilk repliklerinde konuya katılır: "Bakın, bir korna sesi!"). Shorts girişte selam
  vermez, doğrudan soru/olayla başlar. `make_episode.py` kurala uymayan girişte uyarır.
- **Videoda ad yok, kısaca "Anne" ve "Baba" (kullanıcı, 2026-12-23: "baba İbrahim veya anne Demet diye tanıtması gereksiz olmuş").** Replikte, ekranda, başlıkta ve açıklamada "İbrahim" ya da "Demet" YAZMA; Anne de ona "Baba" der. `make_episode.py` bunu denetler.
- **Anlatıcı ve öğretmen ANNE'dir.** Olayı ve akışı çoğunlukla Anne anlatır: sahneyi açar, konuyu öğretir, izleyen çocuğa soruları sorar,
  özetler ve vedalaşır. Repliklerin yaklaşık %40-45'i Anne'nin olsun; Baba (İbrahim) en fazla %15-20, kısa ve destekleyici
  (şaka yapar, yardım eder, oyuna katılır). Kalanı Ada ve Uras.
- Karakterler: **Anne** (anlatıcı, öğretici), **Baba / İbrahim** (destekleyici; genç, sakalsız, gözlüksüz, koyu kabarık saçlı, beyaz polo tişört, kot, beyaz spor ayakkabı), **Ada** (kız), **Uras** (erkek).
- Yazı stili (kanalın ilk videolarındaki gibi): başlıklar Montserrat Black, her harf ayrı renk + kalın beyaz iç çizgi + koyu mor dış çizgi + sağ alta gölge (`engine/textstyle.js`); küçük yazılar Poppins Bold (`assets/fonts/fonts.json`). Yazı tipini değiştirirsen unicode-range değerlerini paketin kendi CSS listesinden al; ı (U+0131) latin dosyasındadır. Türkçe harfleri (ç ğ ı İ ö ş ü) mutlaka bir test karesinde kontrol et.
- Ses kimlikleri `tools/make_episode.py` içinde. Model: `eleven_v4`.
- Görsel stil: **`.claude/skills/pitisler-gorsel/SKILL.md`** (kullanıcı, 2026-12-22). Bölüm yazmadan önce oku; aşağıdaki eski çizim notlarıyla çelişirse yetenek geçerlidir.
- **Hayvanlar her videoda ve her kapakta 3D görünümlü vektör kahramandır** (kullanıcı, 2026-12-06: "bu 3d yeteneğini gelecekteki
  tüm video ve kapaklarda kullan"). `engine/heroes.js` 24 hayvan içerir: tavsan, kaplumbaga, baykus, sincap, kedi, kopek, inek, kuzu,
  aslan, fil, ayi, tilki, fare, at, civciv, ordek, horoz, kurbaga, ari, balik, karinca, karga (2026-12-15), tavuk (2026-12-18), domuz, kurt (2026-12-22). Bu hayvanların emojisi (🐶 🐱 🐄 🦁 🐘 🐰 …)
  sahnede, şarkı süslerinde, kapakta ve Shorts kapağında OTOMATİK olarak vektör kahramana çevrilir; istersen `"@kedi"` gibi açıkça
  yaz. Bölümde listede olmayan bir hayvan geçiyorsa o sabah `heroes.js`'e aynı stilde ekle (`quad()`/`bird()` şablonları, `EMAP`'e
  emojisini ekle) ve test kâğıdında bak. Araçlar `vehicles.js`'teki `@` çizimleridir; meyve, eşya, dekor emoji kalabilir.
- **Saçma görünen ya da saçma olan her şeyi sor(ma)dan kendin düzelt** (kullanıcı, 2026-12-06: "saçma olabilecek içerikleri sen
  düzelt"): başka hayvana benzeyen çizim, üst üste binen yazı/karakter, yanlış hayvan sesi, mantıksız replik, yanlış Türkçe harf,
  kapakta kesilen başlık gibi. Test karelerine ve kapağa bakarken bunları ara, düzelt, kullanıcıya yalnızca ne düzelttiğini kısaca
  yaz. (Ücretli üretim yine onaysız yapılmaz.)
- Hedef kitle 2-5 yaş, Türkçe. Tüm videolar "çocuklara özel" (made for kids).

## ElevenLabs kredi bütçesi (ÖNCE BUNU YAP)
Kredi sınırlı; ayın sonuna kadar yetmesi gerekiyor. Her sabah ilk iş:
1. `account_get_usage` çağır. `kalan = character_limit - character_count`. Yenilemeye kalan günleri
   `next_character_count_reset_unix`'ten hesapla, pazarları çıkar, perşembeyi iki say → `gun` (haftada 7 yeni video, en çok 22.500 kredi).
   **Kredi 30 Aralık 2026'da yenilendi (31 Aralık sabahı kalan ~121.000; sonraki yenileme 30 Ocak):** kısa bölüm dönemi bitti. 1 Ocak'tan itibaren yeni öykü yine en az 6 dk, bölüm başına en çok 3.000 kredi (cuma 4.500).
   `gunluk = kalan / gun`.
2. Moda karar ver ve raporda yaz:
   - **normal** (`gunluk ≥ 3.000`): `python3 tools/make_episode.py episodes/$D` (tüm sesler eleven_v4).
   - **tasarruf** (`1.500 ≤ gunluk < 3.000`): `python3 tools/make_episode.py episodes/$D --mod tasarruf`
     (2026-12-23'ten beri ses modeli aynıdır: herkes eleven_v4, 0,5 kredi/karakter; bu modda yalnız metni kısalt). Yeni şarkı ÜRETME.
   - **acil** (`gunluk < 1.500` ya da `kalan < 3.000`): yeni seslendirme YAPMA. Son 14 günden 8 dakikalık tekrar bölümü kur:
     `python3 tools/make_compilation.py $D --hedef 8 --gun 14`, başlığı "... | Tekrar Bölümü" olacak şekilde düzenle, Shorts yok.
     Raporda kredinin bittiğini açıkça yaz.
3. **Bölüm başına TOPLAM en fazla 3.000 kredi** (cuma yaratıcılık günü: 4.500, bkz. "Cuma: Yaratıcılık günü") (seslendirme + yazıya dökme). make_episode.py tahmini yazar:
   - Seslendirme ≤ 2.600 kredi. (`--yeni-sarki` KULLANILMAZ, madde 4.)
   Sınır aşılıyorsa replikleri kısalt; asla sınırı aşarak üretme.
   Süreyi ücretsiz kısımlarla doldur: ARKA PLANDA OLAY SAHNELERİ (araçlar/hayvanlar konuşmasız hareket ederken `pause` ile
   aksiyonu izlet), izleyiciye cevap beklemeleri (`pause`), sayma ve gösterim sahneleri.
   Yeni öykü hedefi en az 6 dakika; kredi yetmezse kısa kalır, eski öyküyle doldurulmaz (tekrar yok).
4. **Günlük bölümlerde ŞARKI YOK (kullanıcı, 2026-12-07, ikinci ve kesin uyarı):** "Şarkıları sırf yapmak için yapmışsın, kesik kesik, sözler ve şarkı
   tutmuyor. Düzgün yapamıyorsan bir daha yapma." Bu yüzden **günlük bölümlere şarkı sahnesi, şarkı daveti,
   "Sen de söyle", kütüphane şarkısı ve `--yeni-sarki` KONMAZ**. Önceden yazılmış bir `source.py`'de şarkı varsa çıkar.
   Hiçbir günde şarkı yok (cuma yaratıcılık günüdür, kullanıcı 2026-12-18). Aşağıda şarkıyla ilgili eski maddeler ASKIDADIR.
5. Ücretli yazıya dökmeyi (scribe) yalnızca yeni şarkılar ve sessizlikten bölünemeyen seslendirme grupları için kullan.
   Seslendirme grupları en fazla 10 repliktir; bu yüzden genellikle gerekmez.

## İçerik kuralları
0. **SPESİFİK KONU = ÇOK İZLENEN ÇOCUK VİDEOLARINDAKİ SOMUT OLAY/HİKÂYE (kullanıcı kuralı, 2026-12-04):**
   Kategori (renkler, sayılar, hayvanlar, taşıtlar, "tren türleri", "iş makineleri") **konu değildir**. Konu, çok izlenen çocuk
   videolarında tutan **somut bir olay ya da hikâyedir**: "Kamyon çamura saplandı, kepçe ve vinç kurtarıyor",
   "Çöp kamyonu sabah turunda, çöpleri ayırıyoruz", "Kepçe kumda saklı oyuncakları buluyor", "Horozumu kaçırdılar: kayıp horozu
   arıyoruz", "Kırmızı balık gölde". Kullanıcı 2026-12-04'te "tren türleri" bölümünü bu yüzden yetersiz buldu.
   **Nasıl bulunur (her gün, konu seçmeden önce):** YouTube Data API `search` (`order=viewCount`, `regionCode=TR`,
   `relevanceLanguage=tr`, `safeSearch=strict`, `type=video`) ile "çocuk çizgi film", "kepçe çizgi film", "çocuk şarkıları",
   "okul öncesi eğitici" ve o haftanın alanına uygun aramaları yap; `videos?part=statistics` ile izlenmeye göre sırala.
   En çok izlenen 30 videonun **başlığındaki olayı** çıkar (kim, neye ne oldu, nasıl çözüldü) ve onu kendi karakterlerimizle,
   özgün hikâye ve sözlerle anlat (başka kanalın karakterini, adını, şarkısını ya da görselini kopyalama).
   Seçtiğin konuyu ve dayandığın videoları (izlenme sayısıyla) raporda ve `docs/KONU_HAVUZU.md`'de yaz.
   **Öncelik taşıtlar ve hayvanlar** (kanalda en iyi çalışanlar); aynı **yorum** 14 gün içinde tekrar etmez (bkz. 0a).

0. **DERS OLAYIN İÇİNDE (kullanıcı, 2026-12-23):** öncelikli konu ve çarşamba bölümleri ilk 10-15 saniyede bir sorun ya da merakla açılır ("Eyvah, otobüsün tekeri patladı!"),
   ders bu sorunu çözerken geçer, sonunda sorun çözülür; 4 soru olaydan sorulur. Başlık olayla başlar, "… Öğreniyoruz" ikinci bölümde kalır. Tarihler: docs/KONU_HAVUZU.md "YAYIN TAKVİMİ".
0a. **ÇOK İZLENEN TEMALAR + FARKLI YORUM (kullanıcı kuralı, 2026-12-18):** Her yeni bölümün (öğretici gün, masal günü, Shorts)
   konusu, YouTube'daki çocuk kanallarında **çok izlenme alan videoların temalarına yakın** olmalı. Önce `docs/KONU_HAVUZU.md`
   "Çok izlenen temalar" bölümündeki **ÖNCELİK SIRASI**'nı izle (kullanıcı, 2026-12-18: bu taramadaki konuların hepsi eski
   havuzdan önce, **yaratıcılık konuları en önde**; bölüm sonunda çocuğa güvenli bir "sen de yap" önerisi); tablo 14 günden eskiyse yeniden tara (yt-dlp ya da API,
   izlenmeye göre sırala) ve tabloyu güncelle.
   **Aynı tema farklı yorumlarla tekrar sunulabilir:** ör. "kırmızı balık" teması bir gün renkler (balık renk değiştiren taşları
   topluyor), başka gün sayma (balık 5 kabarcık üflüyor), başka gün masal (balık gölde kaybolan yavru kurbağaya yol gösteriyor).
   Yeni yorum = farklı olay + farklı kazanım + farklı ortam/kahraman. **Aynı yorum** (aynı olay ve aynı ders) 14 gün içinde tekrar etmez.
   Kaynak videonun karakteri, adı, şarkısı, sözleri, görseli ve olay sırası KOPYALANMAZ; yalnızca tema alınır, hikâye bizimdir.
   Raporda "Tema: ... (kaynak: başlık, kanal, X M izlenme) · Bizim yorumumuz: ..." diye yaz.
   Önce "YAYIN TAKVİMİ"; orada konu yoksa tema tablosundaki öğretici temalardan (renkler, sayılar, şekiller, taşıtlar, hayvan sesleri,
   el yıkama, yemek, spor/hareket, gezegenler…). Perşembe masal: çok izlenen masallardan (aşağıdaki "Masal günü"). Cuma: KONU_HAVUZU'ndaki yaratıcılık sırası.
   Renk, sayı ve şekil gibi kavramlar hikâyenin **içinde** öğretilir ("Kepçe 3 kova çamur aldı, sayalım!").
   **Emojisi olmayan nesneler:** `engine/vehicles.js` içindeki çizimler emoji yerine "@ad" yazılarak kullanılır:
   `@kepce @ekskavator @vinc @damperli @cop @mikser @cekici @camur @camur_on @saplanan @kutu_mavi @kutu_sari @kutu_yesil @kum @otobus @roket @dunya @ay @mars @jupiter @saturn @merkur @venus @uranus @neptun @gunes @ev_saman @ev_tahta @ev_tugla` (uzay sahnesi için `bg="space"`: yıldızlı, ay yok; 2026-12-21). Gereken nesnenin çizimi yoksa
   önce `engine/vehicles.js`'e ekle (aynı sevimli düz stil, kabin camında yüz), kareyi çizip gözle kontrol et.
   Bölüm yapısı: önce nesne görünür, sonra Anne adını ve **ne yaptığını tek kelimeyle** söyler ("Kepçe kazar."); her kavram
   farklı sahnelerde EN AZ 3 kez tekrar edilir (olay sahnesi, tanıtım, bilmece); çocuğa tekrar etmesi için `pause`; tempo sakin.
1. **Önceden yazılmış bölüm:** `episodes/$D/source.py` zaten varsa (ör. 2026-12-07, 2026-12-08 masalı) konu seçme ve senaryo yazma adımlarını
   ATLA, senaryoyu aynen kullan (içinde şarkı varsa çıkar, madde 4); seslendir, kontrol et, gönder.
2. **İnsan sıcaklığında yaz (humanize):**
   - Gerçek bir aile gibi konuşsunlar. Kısa cümleler, şakalar, küçük yanılmalar ("Eldiveni ayağına mı giyiyorsun?"),
     şefkatli düzeltmeler, teşekkür etme, birbirini övme.
   - Çocukların replikleri kısa ve heyecanlı olsun. Anne ve Baba sakin ve sıcak.
   - Anne izleyen çocuğa doğrudan sorsun ("Sen de say!", "Sence hangisi?") ve `{"pause": 1.5-2.0}` ile cevap için beklesin.
   - Duygu etiketlerini kullan: `[excited]`, `[giggles]`, `[laughs]`, `[whispering]`, `[gasps]`, `[warm]`, `[proud]`,
     `[sleepy]`, `[curious]` vb. Her replikte bir tane yeterli.
   - Önceki bölümlere küçük göndermeler yap (örneğin kardan adam Pamuk).
3. **Yapı (yeni öykü en az 6 dk; kredi yetmezse 4-5 dk):**
   - 6-8 bölüm (chapter). Toplam 55-75 replik, 420-560 kelime (seslendirme ≤ ~2.600 kredi).
   - Şarkı YOK (madde 4).
   - **HER ŞEY CANLANDIRILIR, RESİM GÖSTERİLMEZ — TÜM VİDEOLAR (günlük bölüm, masal, Shorts; kullanıcı, 2026-12-07):**
     "Anlattığın konuyu canlandıran animasyonlar yap, sadece resim gösterme. Bu kural artık tüm videolar için geçerli."
     Anlatılan her şey ekranda OLUR: kepçe "kazar" deniyorsa kepçe kazar (`act="dig"`), vinç kaldırır (`act="lift"`), damperli boşaltır
     (`act="dump"`), çekici çeker (`tow` + `pull`), araç gider (`to`), hayvan koşar/zıplar/uyur. Bunun için tanıtım dahil bütün
     anlatım sahneleri `show=dict(type="story", ...)` ile yazılır; **`item`/`items` (tek resim/resim dizisi) KULLANILMAZ.**
     Yalnızca izleyiciye soru sorulan kısa anlar `choice` (bilmece) ve `count` (sayma) olabilir; onlar da kısa tutulur.
     **Aile:** `family=True` olay sahnesinde aile küçülüp kenarlara çekilir. Araçlar/hayvanlar kenarlara kadar kullanılıyorsa
     (x < .17 ya da x > .85) aile gösterilmez, **yalnızca anlatıcı Anne bir köşede** durur (otomatik; elle `family="anne"`,
     aileyi zorlamak için `family="all"`). "Videolarda ailenin tamamını göstermene gerek yok; alan kalmıyorsa sadece anlatıcı
     Anne köşede kalsın." (kullanıcı, 2026-12-07). Anne köşedeyken o taraftaki aracı x ≥ .2'ye koy ki üst üste binmesin.
     **Şarkısız:** video yalnızca olayı anlatır ve öğretir (madde 4).
   - **OLAY ARKA PLANDA CANLANIR (kullanıcı, 2026-12-07):** "Kamyon çamura saplandı diyorsun ama sadece saplanmış görseli
     gösteriyorsun; yoldaki saplanan kamyonu çeken bir kepçe animasyonu yapsaydın daha iyi olurdu. Arka planı daha proaktif kullan."
     Hikâyede bir şey OLUYORSA (saplanma, kurtarma, taşıma, kazma, yarış, kaybolma, bulma) onu tek resimle (`item`) gösterme:
     aynı arka planda (yol, inşaat, çiftlik) araçlar/hayvanlar o olayı GERÇEKTEN yapsın, aile ön planda küçülmüş hâlde izleyip konuşsun.
     `show=dict(type="story", family=True, actors=[...])` kullan (aile kenarlara çekilir, orta sahne olayındır). Her bölümde en az
     2 olay sahnesi olsun; olay ana konunun kendisidir. Örnek (çekici çamura saplanan kamyonu çeker, `Y=.86` yol hizası):
     ```python
     Y = .86
     dict(bg="road", cast=ALL, show=dict(type="story", family=True, actors=[
         dict(e="@camur", x=.3, y=Y, size=280),                          # 0 çamurun arkası
         dict(e="@damperli", x=.3, y=Y + .05, size=280, act="stuck"),     # 1 gömülü kamyon (y biraz aşağıda)
         dict(e="@camur_on", x=.3, y=Y, size=280),                       # 2 çamurun önü (tekerlekleri örter)
         dict(e="@cekici", x=1.3, y=Y, size=280, hidden=True, face="right")]), lines=[   # 3 ekran dışında
       ("uras", "[gasps] Eyvah! Kamyon çamura saplandı!", {"do": {1: dict(act="stuck", say="Vrrm vrrm!")}}),
       ("anne", "Bakın, çekici geliyor!", {"do": {3: dict(enter=1, to=.62, face="right")}}),   # geri geri yanaşır
       ("baba", "Halatı bağladık. Hadi çek!", {"do": {3: dict(tow=1, act="pull")}}),           # 3'ün kancası 1'in önüne
       ("anne", "[to the viewer] Sen de bağır: hadi çek!", {"pause": 2.0, "do": {3: dict(to=.84, act="pull"), 1: dict(to=.52, toy=Y)}}),
       ("ada", "[cheering] Kamyon kurtuldu!", {"cheer": True, "do": {1: dict(act="happy"), 3: dict(act="happy", untow=1)}}),
     ])
     ```
     Araç hareketleri: `dig` (kepçe/ekskavatör kazar), `collect` (çöp kamyonu arkadaki kutuyu kaldırıp boşaltır; `collect_mavi/_sari/_yesil` renkli kutu, kutu kamyonun ARKASINDA x−.14 olsun), `lift` (vinç kasayı kaldırır), `dump` (damperli toprağı boşaltır),
     `stuck` (tekerlek boşa döner, çamur sıçrar, duman), `pull` (zorlanır, duman), `to`/`toy` ile sürüş (tekerlek
     döner), `happy`/`cheer` (zıplar), `say` (konuşma balonu), `tow=j`/`untow=1` (halat). Araçların yönü kendiliğinden doğrudur;
     geri geri yanaşma için `face="right"`. Yatay sahnede orta boş alan x≈.18-.84; araç boyu 260-300. Kepçe de çekebilir
     (`@kepce`, sola bakar: kamyonun soluna koy). Gereken çizim yoksa `engine/vehicles.js`'e ekle. Göndermeden önce olay sahnesinin
     4 karesini (başta, ortada, sonda) çizip bak: araçlar yolun üstünde mi, halat doğru yerlere mi bağlı, aile olayı kapatıyor mu.
     Araç sesleri `assets/sfx/` içinde varsa (`engine_rev`, `engine_drive`, `mud`, `horn`, `amb_city`) kendiliğinden çalınır.
   - En az 2 soru/bilmece sahnesi (`choice`). Biri tek başına anlaşılır, 20-40 saniyelik olsun: bu **Shorts** olacak
     (`EP["short"]` → `chapter` ve `scenes`, ayrıca 2 satırlık `hook`).
   - Sayma (`count`), tanıtım (`items` ya da tek öğe `item` ve `fx` ses balonu) sahneleri ve bir "Bugün Neler Öğrendik?" kapanışı olsun.
4. **Kapak (tıklanma için en önemli şey):** `EP["thumbnail"]` alanları:
   - `title`: EN FAZLA 2 kısa satır, `|` ile ayrılır, satır başına en fazla 12 karakter, büyük harf. Merak uyandıran soru ya da ünlem
     (örnek: `"KEMİK|KİMİN?"`, `"KAR|YAĞDI!"`). Uzun cümle yok.
   - `hero`: tek büyük ana nesne emojisi (videonun asıl merak noktası; örnek `"🐶"`). `props`: en fazla 2 yardımcı emoji.
   - `hero_label`: ana nesnenin konuşma balonu; öğrenilen kelime ya da ses (ör. `"HAV HAV!"`, `"KIRMIZI!"`, `"3!"`). Uygunsa kullan.
   - `kids`: kapakta yakın planda görünecek 1-2 karakter (varsayılan `["uras","ada"]`).
   - `mood`: karakterler kapakta YA şaşkın (`"wow"`) YA çok mutlu (`"happy"`); kişi başına liste verilebilir, ör. `["wow","happy"]`
     (varsayılan: ilki şaşkın, ikincisi çok mutlu). Başka ifade kullanma.
   - `outfit`: kapakta kıyafet VİDEONUN KONSEPTİNE göre: `none` (normal kıyafet, başlıksız; varsayılan), `winter` (bere + atkı; YALNIZCA
     kış/kar konusu), `farmer` (hasır şapka; çiftlik/bahçe), `firefighter` (itfaiye kaskı), `chef` (aşçı şapkası; mutfak), `sleep`
     (pijama başlığı; uyku/gece), `builder` (baret; inşaat/iş makineleri), `party` (parti şapkası; doğum günü/yılbaşı).
     Verilmezse başlıktan tahmin edilir. Her kapakta bere OLMAZ.
   - `bg`: videonun ana sahnesinin arka planı (`farm`, `winter`, `park`, `road`, `home`, `sea`, `night`).
   - `badge`: süre ve içerik bilgisi, örnek `"{DK} DAKİKA • 15 HAYVAN"` (`{DK}` otomatik). Sağ altta BÜYÜK etiket olarak durur; kısa tut (en fazla ~28 karakter).
   İlkeler: büyük ve ifadeli yüzler, tek büyük nesne, az yazı, canlı sahne. Her gün farklı hero ve farklı ifade dene.
   Kapağı `node engine/thumb.js episodes/$D/episode.json /tmp/kapak.jpg` ile üretip kontrol et (Türkçe harfler, taşma).
   **Kapak yöntemi "TEK KARAKTER + TEK KELİME"** (kullanıcının örneği, 2026-12-04: Defne ile Tav Tav, "Ellerim Tombik Tombik"
   Shorts'u, 19 sn, 24 milyon izlenme; kanalın en çok izlenen Shorts'ları da aynı düzende). Shorts'ta kapak = ilk kare, uzun videoda
   haftada en az 1 kapakta dene ve sonucu `docs/HAFTALIK_NOTLAR.md`'de karşılaştır:
   - Ekranın ortasında **tek karakter**, boydan, kameraya bakıyor, iki eli açık el sallıyor ya da hareketi yapıyor; kocaman gözler.
   - Üstte **tek kelime** (en fazla 2): şarkının ya da hikâyenin akılda kalan sözcüğü ("TOMBİK", "VAH!", "FINDIK ADAM").
     Beyaz, kalın, yuvarlak harf; kalın koyu dış çizgi. Soru işareti yerine ünlem.
   - Arka plan **tek sıcak renk** (turuncu, pembe ya da turkuaz), üzerinde küçük tekrar eden desen (kalpler, yıldızlar) ve yumuşak bulut.
   - Başka nesne, rozet ya da yazı yok; köşede küçük yuvarlak logo.
   - Başlık bu kelimeyle başlar ve tekrar eden ses içerir; Shorts başlığında BÜYÜK harfli komut/nida kalıbı da olur:
     "🧼 Ellerim Köpük Köpük! ...", "🚨 SAĞ! SOL! ZIPLA! Hadi Yap! ..." (kanalın en çok izlenenleri: "SAĞA ESNE! SOLA ESNE!",
     "Sağ! Sol! DUR! Yapabilir misin?", "10 KÜÇÜK PENGUEN SAHNEDE!").
   - Örneğin etiketlerinde başka kanalların adları var (etiket doldurma): bunu YAPMA (Yasaklar, madde 7).
   - **Nasıl yapılır (engine/cover.js):** Shorts'ta HER GÜN `EP["short"]["cover"] = dict(who="ada", word="KAZAR!", color="#F7941D",
     pattern="heart", hero="@kepce")` yaz; videonun ilk 1 saniyesi bu kare olur (Shorts akışında kapak budur). `who`: ada/uras/anne/baba;
     `color`: #F7941D turuncu, #EC5C9A pembe, #2EC4B6 turkuaz, #3AA0F0 mavi, #8E5CE6 mor; `pattern`: heart/star; `hero` isteğe bağlı
     (emoji ya da "@ad"). Uzun videoda haftada 1 kez `thumbnail` içine `style="tek", word=..., who=..., color=..., pattern=..., hero_side=...`
     yaz (diğer günler normal kapak) ve haftalık incelemede iki düzenin tıklanma oranını karşılaştır.
   **Kapak yöntemi "DOĞRU ✓ / YANLIŞ ✗"** (kullanıcının örneği, 2026-12-04: Lion Family Türkçe "Yürüyen merdivende oynamayın";
   aynı kanalın güvenlik bölümleri 14M, 17M izlenme). Güvenlik ve davranış kuralı bölümlerinde KULLAN:
   - Ekran ortadan ikiye bölünür: solda yeşil ✓ dairesi ve kuralı doğru uygulayan mutlu karakter, sağda kırmızı ✗ dairesi ve
     yanlış yapan şaşkın/korkmuş karakter (korkutucu ya da yaralanma görüntüsü YOK, sadece "eyvah" ifadesi).
   - Arkada iki tarafı birleştiren tek büyük sahne nesnesi (kaydırak, merdiven, asansör, yol); altta yeşil ve kırmızı oklar; yazı yok.
   - Alanlar: `thumbnail=dict(style="dogru_yanlis", hero="🛝", bg="park", left=dict(who="uras", prop="🧍"), right=dict(who="ada", prop="💥"))`.
5. **Başlık (arama + tıklanma):** Kalıp aynı: `Konu + 1-2 emoji | kısa açılım | kategori`. Kurallar:
   - Önce anahtar kelime araştırması (kredisiz, 2 dakika): `yt-dlp --flat-playlist --print "%(view_count)s | %(title)s" "ytsearch20:<konu> çocuk"`
     → ebeveynlerin aradığı ifadeyi seç ("hayvanlar ne yer", "renkleri öğreniyorum" gibi). Yaratıcının değil, izleyicinin dilini kullan.
   - Anahtar kelime başlığın İLK 40-45 karakterinde olsun (telefonda başlık orada kesilir). Toplam EN ÇOK 62 karakter (kullanıcı, 2026-12-24).
   - Merak boşluğu açan soru ya da somut sayı işe yarar ("Kemik Kimin?", "5 Hayvan"). Vaat videoda karşılanmalı; abartı yok.
   - **Önerilen formül (MusBaby'nin en çok izlenen başlıklarından):** `Konu: somut kelimeler – sesler | Pitişler ile 2-5 Yaş Eğitim`
     örnek: `Hayvanları Tanıyalım 2: Koyun, Ördek, At – Mee, Vak Vak | Pitişler ile 2-5 Yaş Eğitim`. Aranan isimleri tek tek yaz;
     uzun başlıkta emoji en fazla 1 (ya da hiç).
6. **Açıklama:** `description` alanlarını doldur. YENİ: `hook` alanı = arama sonucunda görünen ilk cümle; anahtar kelime + videonun vaadi,
   en fazla ~120 karakter (örnek: "Hayvanlar ne yer? Kemik kimin, havuç kimin? Çiftlikte 6 hayvanı doyuruyoruz!").
   `method` alanı: 2-3 cümlelik "neden bu yöntem" paragrafı (ör. "Her hayvan önce görünür, sonra adı ve sesi birlikte söylenir;
   çocuğa sesi kendisi söylemesi için zaman bırakılır. Her kavram farklı örneklerle üç kez tekrar edilir."). Bilimsel iddia uydurma; genel
   kabul görmüş okul öncesi ilkelerini sade dille yaz. `parent_note` sonuna şu bilgiyi ekle: "Dünya Sağlık Örgütü 2-4 yaş için günde
   en fazla 1 saat ekran süresi öneriyor; en iyisi birlikte izleyip evde tekrar etmek."
   Şablonu `tools/publish.py` kurar: "Merhaba! <hook>", karşılama ve intro, emojili maddeler, ❓ satırı, bölümler (otomatik), ebeveyn notu,
   abone çağrısı, diğer videolara bağlantılar (otomatik), etiketler. Etiketler (`tags`): 2-3 birincil (tam arama ifadesi), 3-4 ikincil, 3-4 uzun kuyruk.
6b. **Oynatma listesi:** `EP["playlists"]` = videonun gireceği 1-3 konu listesi anahtarı (`config/playlists.json`: hayvanlar, tasitlar,
   sayilar, renkler, sekiller, vucut, meyve_sebze, aliskanliklar, duygular, kis). Yayın aracı uzun videoyu ve Shorts'u bu listelere,
   Shorts'u ayrıca "shorts" listesine, şarkılı bölümü "sarkilar"a, hafta sonu derlemelerini "derlemeler"e kendisi ekler. Yeni bir konu
   serisi başlarsa `config/playlists.json`'a yeni anahtar ekle (başlık + açıklama, `id` boş; ilk yayında oluşturulur).
   **Liste kuralları (kullanıcı yeniden hatırlattı, 2026-12-23: "her video bir listede mutlaka olsun"):** her video alakalı en az bir listede olur (yayın aracı sonunda `playlists.py audit` ile denetler); uygun liste
   yoksa yeni liste açılır; listeler uzun tutulur: derlemeler kaynak bölümlerin bütün konu listelerine eklenir, her uzun video ve
   derleme "Tüm Pitişler Bölümleri" listesine girer. Çok sayıda küçük liste açma; yeni konuyu önce var olan geniş bir listeye bağla.
   **Shorts başlığı** konu odaklı olsun: `<Konu sorusu> <emoji> <kısa açılım> | Pitişler #shorts` (ör. "Bu Kemik Kimin? 🦴🐶 Köpek mi, Kedi mi? | Pitişler #shorts").
   **ZAMAN DAMGALARI = GOOGLE ARAMASI (kullanıcı kuralı, 2026-12-19):** Açıklamadaki "⏱️ Bölümler" satırları, bir ebeveynin
   Google'a yazacağı arama cümlesine benzer. Her bölüme `ara="..."` alanı ekle (ekrandaki bölüm başlığı `title` aynı kalır;
   `publish.py` açıklamada `ara`'yı kullanır, yoksa `title`'a döner ve `make_episode.py` uyarır). Kalıp: soru biçimi, konu anahtar
   kelimesi + çoğu zaman "çocuklar için / çocuklara", 35-70 karakter, doğal Türkçe, soru işaretiyle biter. Örnekler:
   "Çocuklar için en faydalı besinler nelerdir?", "Çocuklara otobüs kuralları nasıl öğretilir?", "Hangi taşıt yolcu taşır?",
   "Tavşan ile Kaplumbağa masalının dersi nedir?", "Çocuklar renkleri nasıl öğrenir?", "Evde çocuklarla hangi etkinlik yapılır?".
   İlk bölüm (0:00) de soru olur (ör. "Çocuklarla sayı saymak nasıl eğlenceli olur?"); clickbait ya da yanlış vaat yok, bölümün gerçek içeriği.
7. **Yasaklar:** Başka kanalların ya da markaların karakterlerini, adlarını ve metinlerini kullanma (PAW Patrol, Maşa vb.).
   Korkutucu, tehlikeli ya da yanlış bilgi verme. Sahte izlenme ve abone yöntemleri yok.

## Pekiştirme soruları (masal ve cuma dışındaki bütün yeni bölümler) — kullanıcı, 2026-12-10
"Öğretici videoların sonuna öğretmeyi pekiştiren sorular ekle ve bu soruların sayısını video kapağındaki süre etiketine ekle."
- Son bölümden ("Bugün Neler Öğrendik?") HEMEN ÖNCE ayrı bir bölüm: `title="Hadi Bakalım: N Soru!"`, `emoji="🧠"`.
  Kapanış ve veda bunun ardından gelir.
- **3-5 soru** (varsayılan 4); yalnızca o videoda öğretilenleri sorar (yeni bilgi yok). Her soru ayrı bir `choice` sahnesi:
  Anne sorar (`pause` 3.0) → Anne fısıldar "Üç... iki... bir..." (`pause` 0.6) → bir çocuk cevaplar (`"answer": True`) →
  Anne över ve doğru cevabı tekrar eder ("Bravo! Kâğıt, mavi kutuya."). İlk sahnede Anne "Şimdi sıra sende! Sana N soru
  soracağım. Hazır mısın?" der; son sahnede "N soruyu da bildin. Aferin sana!" (`cheer`). Soru türlerini karıştır: eşleştirme,
  sayma (`2️⃣ 3️⃣ 4️⃣`), doğru davranış (ör. "Yere mi, çöp kutusuna mı?"). 2-3 seçenek; doğru cevap her zaman ilk sırada olmasın.
- **Yürüyen merdiven / yüksek yer:** oyuncular `yol` (0 alt basamak, 1 üst, >1 üst platform) ile yürür; `to`/`yukari` kullanılmaz. Üste çıkan sonraki sahnelerde de `yol` ile yukarıda başlar (örnek: `episodes/2027-01-02/sahne.py`). Denetim: "YÜKSEKLİK" / "MERDİVEN".
- **Geri sayım (kullanıcı, 2027-01-02):** replik tam olarak "Üç... iki... bir..." (İspanyolca "Tres... dos... uno...") olur, ses üretilmez; `build.py` `assets/sayim/` kaydını koyar, rakam ve tık sese kilitlenir. Cevaptan önce bu replik yoksa `mantik_denetim.py` durur.
- **Kredi tasarrufu:** videoda aynen geçen bir replik soruda da kullanılacaksa (geri sayım, aynı soru, aynı cevap) yeni ses ÜRETME;
  `audio/<eski id>.mp3`'yi yeni replik kimliğine kopyala (metin birebir aynı olmalı). Örnek: `episodes/2026-12-10/source.py`
  (8 yeni replik, ~425 kredi).
- **Kapak:** süre etiketine soru sayısını yaz: `badge="{DK} DAKİKA"` (sayı bölümdeki soru sahnesi sayısıyla aynı olmalı).
  Açıklamaya bir madde ekle: "🧠 Videonun sonunda 4 pekiştirme sorusu: cevabı 3-2-1'den önce söyle!"
- Bu bölüm yeni öykü süresinin İÇİNDEdir (~1-1,5 dk); süre aşılırsa diğer bölümlerden kısalt.

## Cuma: Yaratıcılık günü — kullanıcı, 2026-12-18
- **Süre: 10 dakikayı GEÇMELİ** (hedef 10,5-12 dk; 10:00'ın altı kabul edilmez). Kapak etiketi `badge="{DK} DAKİKA • YARAT"`.
- **Kredi:** bölüm başına en fazla **4.500** (`EP["yaratici"] = True` olunca `make_episode.py` seslendirme sınırını 4.300 yapar).
  Sabah kredi hesabında cuma için 4.500 ayır; `gunluk` buna yetmiyorsa önce yaratıcılık sahnelerini uzatıp konuşmayı kısalt,
  yine yetmiyorsa raporda yaz (10 dakikanın altına inme; gerekirse pazartesi-çarşamba bölümleri tasarruf moduna geçer).
- **Konu:** `docs/KONU_HAVUZU.md` "Cuma yaratıcılık sırası"ndan sıradaki (çok izlenen temalara yakın). Çocuk bir şey tasarlar,
  karıştırır, yapar, icat eder ya da hayal eder: renk karıştırma, şekillerden araç/ev, atıktan oyuncak, park tasarlama, dans icadı…
- **Yapı (süreyi ücretsiz kısımlar uzatır):** Anne açar → sorun/hayal (ör. "parkımız boş, ne yapalım?") → Ada ve Uras fikir söyler →
  3-4 "yapım" bölümü: her birinde nesne sahnede ADIM ADIM oluşur (parçalar uçarak gelir, renkler karışır, makineler inşa eder;
  konuşmasız `pause` + araç/ses efektleriyle 20-40 sn) → izleyen çocuğa "Sen olsan hangi rengi seçerdin?" gibi açık uçlu sorular
  (cevap beklemesi) → **"Sen de yap!" etkinliği**: evdeki güvenli malzemeyle (kâğıt, boya kalemi, karton kutu, oyun hamuru) adım adım,
  her adımdan sonra 10-15 sn bekleme, ekranda sayaç → sergi/kutlama sahnesi → kısa özet ve veda. Makas, sıcak, küçük yutulabilir parça yok.
- Anne anlatıcı ve öğretmen, aile sahnede; her şey canlandırılır, tek resim yok; şarkı yok (ritim ve ses efektleri serbest).
- **Oynatma listesi:** `EP["yaratici"] = True` → otomatik olarak **"Yaratıcı Videolar"** (anahtar `yaratici`) listesine girer; konusuna uyan
  başka liste varsa onu da ekle (ör. renk karıştırma → `EP["playlists"] = ["yaratici", "renkler"]`, şekillerden araba → `["yaratici", "sekiller", "tasitlar"]`).
- Shorts: en renkli yapım anından 30-45 sn ("Sence ne olacak? 3-2-1!").
- Pazar derlemesine GİRMEZ.

## Masal günü (perşembe 11:00; kullanıcı, 2026-12-23)
- **MASAL STRATEJİSİ (kullanıcı onayladı, 2026-12-23):** masalı `docs/KONU_HAVUZU.md` "Masal takvimi"nden al; önce `docs/MASAL_STRATEJISI.md` oku.
- **Kapak:** masalın tek "olay anı"; 1-3 büyük yüz; duygular zıt (korkan `act="korku"` ile gülen `act="happy"`). Başlıkta yalnız masalın adı. Ana kahraman sağ sütunda
  (x > .59, `ayak=.93`, size 560-860), ikinci kahraman sol orta bantta (`ayak=.825`, size ≤ 450). Hazır 7 örnek: `episodes/2026-12-08, 09, 11, 15, 16, 18, 22` `thumbnail`.
- **Shorts:** masalın en gerilimli anı soruyla biter ("Kurt evi üfleyebilecek mi?"), cevabı uzun videodadır; açıklamadaki ilk bağlantı o masaldır (kendiliğinden).
- **Masalda da her cümle canlandırılır, resim gösterilmez** (kullanıcı, 2026-12-07; tüm videolar için geçerli kural, yukarıda
  "HER ŞEY CANLANDIRILIR"): kahramanlar anlatılan şeyi sahnede yapar; bilmece dışında `item`/`items`/`text` sahnesi yok.
**Kaynaklar (konu seçimi için; her sabah birine bak, kullanılan masalı `docs/KONU_HAVUZU.md` "Masallar" bölümünde işaretle):**
- https://www.masal.org/kategori/cocuk-masallari/ (ayrıca ezop-masallari, la-fontaine-masallari, keloglan-masallari, turk-masallari, kelile-ve-dimne-hikayeleri)
- https://www.uykumasallari.com/ (2 yaş masalları, hayvan masalları, kısa çocuk masalları; Cloudflare var: `node` + Playwright ile aç)
- https://ebeveynakademisi.trtcocuk.net.tr/etkinlik?kategori=masallar (liste sayfası tarayıcıda boş gelebilir; gelmezse diğer ikisini kullan)
Sayfaları Playwright ile aç (ör. `h2 a, h3 a, article a` bağlantılarının metinleri). Ağ izni ortamda tanımlı.

**Telif kuralı:** Ezop, La Fontaine, Kelile ve Dimne, Keloğlan, Nasreddin Hoca ve Anadolu halk masalları herkesindir: olay örgüsünü
**kendi cümlelerimizle** yeniden anlat. Sitelerin yazarlarına ait modern masallardan (ör. uykumasallari.com'daki "Ellerini Yıkamayı
Unutan Ayı") yalnızca **temayı** al (el yıkama, paylaşma, cesaret); olay örgüsünü, cümleleri ve kahraman adlarını KOPYALAMA, kendi
hikâyemizi yaz. Sitelerin metnini hiçbir yere yapıştırma.

**Seçim:** 2-5 yaşa uygun, hayvan ya da taşıt kahramanlı, tek olaylı, korkutmayan, sonu mutlu, tek açık dersi olan masal
(paylaşma, yardımlaşma, sabır, dürüstlük, el yıkama, korkuyu yenme). Önce YouTube'da **en çok izlenen** klasik masallar
(`docs/KONU_HAVUZU.md` "Çok izlenen temalar" tablosu, kullanıcı 2026-12-18), sonra havuzdaki diğer klasik hayvan masalları.
Aynı masal farklı yorumla yeniden anlatılabilir (başka kahraman, başka ortam, başka ders; ör. Tavşan ile Kaplumbağa'yı
taşıtlarla: hızlı yarış arabası ile sabırlı traktör), aynı yorum 14 gün içinde tekrarlanmaz.
Şiddetli/korkutucu kısımları yumuşat (kurt kimseyi yemez, kaçar ya da arkadaş olur).

**MASALLAR ÖNEMLİ (kullanıcı, 2026-12-06): özenli yaz, masalı ANNE anlatsın (sesi), akıcı olsun.**

**Örnek alınan masal videoları (kullanıcı, 2026-12-06):** Adisebaba Masal "Ağustos Böceği ile Karınca" (3D, 608 bin izlenme) ve
"Fındıkkıran" (2D). İkisinden öğrenilenler (içerik, karakter, çizim KOPYALANMAZ; yalnızca teknik):
- **Anlatıcı ekranda görünmez.** Video doğrudan masalın dünyasında açılır (orman/köy genel planı + masalın adı), sonda da masalın
  dünyasında kapanır. Ses sıcak, tek bir kadın anlatıcı (bizde Anne'nin sesi); kahramanların konuşmaları ses rengi değişerek.
- **Her 3-6 saniyede plan değişir:** konuşan ya da hareket eden kahramana yakın plan, olay anlatılırken geniş plan, yavaş yaklaşma
  ve kaydırma. Bizde motor bunu kendisi yapar (render.js `storyCamera`): `actor` ya da `do` içinde hareket eden kahramana yakın plan
  (yürüyeni takip eder), diğer cümlelerde geniş plan. Replikte `"cam": "wide"` geniş planı zorlar, `"zoom": 1.5` daha yakın çeker.
  Her sahnede yakın ve geniş planlar karışık olsun; tek planda 3 replikten fazla kalma.
- **Zengin ses tasarımı:** ayak sesleri, hayvan sesleri, ortam sesi (kuş cıvıltısı, rüzgâr), sihir pırıltısı, alkış. Bizde sesler
  kalıcı kütüphanede: `assets/sfx/` (rabbit_hop, turtle_steps, run, snore, cheer, magic, boing, splash,
  owl, cow, sheep, dog, cat, rooster, duck, lion, frog, bee, horse, chicks; ortam: amb_forest, amb_winter). Motor (build.py
  `story_sfx`) hareketlere göre sesi kendisi koyar: run → koşu/tavşan zıplaması, yavaş walk (🐢🐘🐻) → ağır adım, sleep → horlama,
  cheer → alkış, happy/spin → sihir, jump → boing; hayvan sahneye girince (`enter`) ya da konuşunca (`say`/`actor`) kendi sesi.
  Elle eklemek için replikte `"sfx": "owl"` ya da `do` içinde `snd="frog"`. Ortam sesi sahnenin `bg`'sine göre otomatik
  (park/farm/forest/night → orman, winter → kış rüzgârı). Kütüphanede olmayan bir ses gerekirse ElevenLabs'te ÜRETME
  (kullanıcı, 2026-12-23: sesler ACE-Step'ten); sabah bölümünde depodakilerle yetin, eksik sesi raporda yaz.
- **İfadeli kahramanlar:** sevinç, şaşkınlık, üzüntü, yorgunluk her an görünür (`happy`, `surprise` yerine `jump`, `sad`, `tired`).
- **Kapak = masalın en önemli anı + masalın adı büyük ve süslü** (aşağıda).

**ANLATILAN HER ŞEY SAHNEDE GÖRÜNÜR (kullanıcı, 2026-12-23; tüm videolar):** Her cümleyi yazarken sor: "Bu cümledeki nesneler ekranda mı?"
- Elde tutulan, çalınan, taşınan nesne ayrı oyuncudur ve kahramana bağlanır: `dict(e="@trompet", size=150, hidden=True, tut=0)` → 0 numaralı oyuncunun önünde durur,
  onunla yürür ve zıplar. `do` içinde `tut=2` başkasına verir, `tut=-1` bırakır. Aile iki eliyle tutar. Yer ayarı (kahramanın boyuna oranla): `tut_ileri` (hayvan .42, aile .21), `tut_yuk` (nesnenin ortası; hayvan .48, aile .55), `tut_yan=1` (yan çevirir).
- Nesne tanıtıldığı sahnede bir görünüp kaybolmaz: sonraki sahnelerde hâlâ kullanılıyorsa hepsinde vardır (Bremen'in sonunda dört dost çalarken çalgılar da ellerinde olmalıydı).
- **Mantık denetimi (kullanıcı, 2026-12-24):** `make_episode.py` boy oranı, boş gelen araçtan inen yolcu ve ters yöne kazan kepçede de DURUR (`tools/mantik_denetim.py`; sinema.md "Mantık"). `gorsel_yok="Baba arabanın içinde"` geçerli gerekçe değildir.
- Eski öyküde mantık hatası varsa arkaya alınmaz (`Arkaya alınmadı` satırı); uygun öykü kalmazsa video yalnız yeni öyküyle (en az 6 dk) yayınlanır, hatalı öyküyü elle `arka`'ya YAZMA.
- `make_episode.py` eksik nesnede DURUR. Yanlış alarmsa (benzetme, soru) replikte `"gorsel_yok": "sebep"` yaz. Denetim yalnız `tools/nesne_denetim.py` `SOZLUK`'teki
  sözcükleri tanır: yeni bir nesne anlatıyorsan sözlüğe de ekle ve film şeridine bakarak gözünle doğrula.

**AİLE VE HAYVAN DENGESİ (kullanıcı, 2026-12-23):** 3B aile `@anne3 @baba3 @ada3 @uras3`, hayvanlarla aynı hareketleri yapar (idle, talk, walk, run, happy, sad, sleep; `otur=True`, `kemer`, `hop`).
- Sabah `config/kadro.json`'a bak: `aile` ve `hayvan` yüzdesi haftanın sahne ağırlığıdır (veri azken 50/50). `EP["kadro"]` = "aile", "hayvan" ya da "karma" yaz.
- Başlangıç düzeni: pazartesi aile, salı hayvanlar ya da karma, çarşamba gezegenler (Ada ve Uras izler, sorar), perşembe hayvan masalı + 13:00 aile, cuma karma, cumartesi aile (aile yapar, hayvanlar katılır).
  Ağırlık değişirse önce salı ve cuma o tarafa kayar; az beğenilen taraf haftada en az %30 kalır.
- **Gerçek boylar (kullanıcı, 2026-12-23): Baba 180, Anne 165, Uras 120, Ada 100 cm.** Motor bu oranı film, araba, kapak ve soru ekranlarında kendisi korur
  (`engine/sprites.js` `boyla`): sahnedeki en büyük `size` ölçeği belirler, ötekiler ona göre ayarlanır. Açık alanda Baba'ya 560, kesit arabada 460 (`yuk=1.035`; çocuklar `yuk=1.09`) yaz.
- Anne sahnedeyken anlatım repliğine `"actor": <Anne'nin numarası>` yaz: ağzı onun sesiyle oynar. Yazılı kahraman sözünde `say` o kahramandadır.

**KİTAP YOK, CANLANDIRMA VAR (kullanıcı, 2026-12-06):** Masal anlatılırken kitap sayfası çevrilmez, kitap gösterilmez. Masal,
kahramanların sahnede o an anlatılanı **yaparak** oynadığı bir canlandırma animasyonudur.

**Zorunlu ayarlar:** `EP["masal"] = True` (bölüm geçişi kısa "masal başlığı" kartıdır: sahnenin arka planı + bölüm emojisi + başlık;
anlatım replikleri arası boşluk kısalır). `EP["playlists"] = ["masallar", ...]`. **Bütün yayınlanan masallar (uzun, Shorts ve cumartesi masal videosu) tek listede: "Çocuk Masalları"** (anahtar `masallar`; kullanıcı, 2026-12-10). `playlists.py` masal bölümlerini bu listeye kendisi ekler; pazar karışık videosu girmez. Örnek: `episodes/2026-12-08/source.py`.

**Anlatıcı = Anne'nin SESİ (görüntüde yok):**
- Masal repliklerinin tamamına yakını Anne (`"anne"`); Ada/Uras/İbrahim masal videosunda kullanılmaz (gerekirse tahmin sorusunda
  tek kısa tepki). Kahramanların konuşmalarını da Anne seslendirir, ses rengini etiketle değiştirir: aslan `[deep voice]`,
  fare `[squeaky]`, kaplumbağa `[slowly]`, tavşan `[quickly]`, tilki `[sly]`; anlatırken `[warm]`, `[softly]`, heyecanlı anda
  `[excited]`, `[whispers]`.
- Masal dili: geçmiş zaman "-mış" ("Bir varmış, bir yokmuş... Ormanda hızlı mı hızlı bir tavşan yaşarmış."), tekerlemeler ("Az gitmiş,
  uz gitmiş, dere tepe düz gitmiş"), bağlaçlar ("Derken", "O sırada", "Ertesi sabah", "Sonunda"). Her replik tam bir cümle, 8-20 kelime;
  arka arkaya 3-6 Anne repliği tek sahnede akar.
- **Akışı bölme:** Masalın ortasında ders verme, kelime öğretme, sayma yaptırma YOK. İzleyiciye tahmin sorusu (`choice`) tüm masalda
  **en fazla 2** kez ve yalnızca merak noktalarında; `pause` sadece bu sorularda.
- Olay örgüsü tam ve mantıklı: başlangıç (kahraman ve yeri), sorun, 2-3 olay, doruk, mutlu son ("Gökten üç elma düşmüş"). Atlanan
  adım olmasın. Şiddet ve korku yumuşatılır. Sonda Anne dersi tek cümleyle söyler ve izleyiciye söyletir.

**Görseller (canlandırma):**
- **Kahramanlar emoji DEĞİL, vektör çizgi film karakteridir** (`engine/heroes.js`, kullanıcı 2026-12-06: "kapaktaki gibi kaliteli
  animasyon"): gölgeli/3D görünümlü, büyük parlak gözlü, göz kırpan, konuşurken ağzı açılan, yürürken bacakları, uyurken kulakları
  hareket eden karakterler. Hazır olanlar: yukarıdaki 21 hayvan (`actors=[dict(e="@tavsan", ...)]`; sağa
  bakar). **Masalın kahramanı listede yoksa o sabah `heroes.js`'e aynı stilde çiz** (radyal degrade gövde, koyu mor kontur, parlak
  büyük göz `eye()`, `mouth()`, act'e göre hareket eden parça; ~60-100 satır), 5 durumda (idle, run, happy, sleep, sad) test kâğıdı
  çıkarıp bak, sonra kullan. Ağaç, bayrak, ev gibi dekorlar emoji kalabilir. Sahneye ışık huzmeleri, ön plan çalıları ve kenar
  kararması motor tarafından otomatik eklenir.
- **Masal sahneleri 3B film olarak çekilir** (kullanıcı, 2026-12-22): `.claude/skills/pitisler-gorsel/kurallar/sinema.md`. Bir masalda en az 3 farklı ışık (`park`, `park@gunbatimi`, `park@gece` gibi); göndermeden önce `tools/film_onizle.js` şeridi.
- Her masal sahnesi `show=dict(type="story", sign="🏁 Yarış Yolu", actors=[dict(e="🐇", x=.2, y=.7, size=300), ...])`. Açılış ve
  kapanış sahneleri de `story` (aile/oturma odası sahnesi YOK).
  Sahne dekoru da aktördür (ağaç 🌳, bayrak 🏁, ev 🏠). Görünmeyecek olan `hidden=True`; sahneye giriş/çıkış `enter=1` / `exit=1`.
  Motor kahramanı gittiği yöne kendisi çevirir, gerekirse `face="right"`/`"left"`.
- **HER anlatım cümlesi bir hareket taşır:** replik bayrağı `{"do": {sıra: dict(act=..., to=x, toy=y, say="...")}}`. Anne "tavşan
  koşmuş" derken tavşan `act="run", to=.6` ile o replik süresince koşar (kamera takip eder, koşu sesi çalar); "uyumuş" derken `sleep`
  (horlama). act'ler: idle, walk, run, fly, jump, happy, cheer, sad, shake, tired, sleep, hide, wave, spin. `say` kahramanın başında
  kısa konuşma balonu (en çok 3-4 kelime). Konuşan kahramana `actor=<sıra>` (zıplayarak konuşur, kamera ona yaklaşır).
  Hareketsiz geçen anlatım cümlesi olmasın.
- Anlatıcı Anne çizilmez (gerekirse `show["narrator"]=True` ile köşede küçük görünür; varsayılan kapalı).
- Kahramanlar birbirinin ve dekorun üstüne binmesin (x aralığı ≥ .12); bitişte kazanan bayrağın ötesinde, diğerleri yanında.
- Bir kahraman videonun her yerinde AYNI emoji/çizimle gösterilir; kapakta da aynısı.
- Arka plan masalın yerine göre (park, farm, night, sea, winter). Bölüm adları masal cümlesi gibi: "Tavşan Uyuyakaldı" + bölüm emojisi.

**Kapak (masal) = masalın en önemli anı, etkileyici ve olayı özetleyen (kullanıcı, 2026-12-06):**
`thumbnail=dict(style="masal", title="TAVŞAN İLE|KAPLUMBAĞA", bg="park", badge="{DK} DAKİKA • MASAL", scene=[...])`.
- Kapaktaki kahramanlar da `@` vektör karakterleri (keskin kalır, 600'den büyük olabilir: ana kahraman ~550-650).
- `title` = masalın adı (1-2 satır, `|` ile böl); motor onu sol üstte ZEMİNSİZ, kabartma renkli büyük harflerle yazar (tabela kalktı, kullanıcı 2026-12-22)
- `scene` = masalın doruk anı tek karede: kahramanlar + 1-2 dekor, her biri `dict(e, x, y, size, act, flip)` (x,y 0-1; yakındaki
  büyük ~450-560, uzaktaki küçük ~170-300; emoji en fazla 600). `act` kahramanın o andaki hâli: run 💨, sleep 💤, happy ✨, cheer 🎉,
  sad 💧, tired 💦, think ❓, surprise ❗, love 💖. Ana kahraman sağda-ortada en büyük; sol üst başlığa, süre etiketinin köşesi (`badge_yer="sol"` ile sol alt, yoksa sağ alt) etikete
  yer bırak. Örnek: tavşan ağacın altında 💤 uyurken kaplumbağa ✨ bitiş bayrağına varıyor, baykuş 🎉 alkışlıyor.
- Anlatıcı ve aile kapakta YOK. Kitap YOK.

**Yapı (yeni öykü en az 6 dk, aynı bütçe):**
1. Açılış (15-25 sn): masalın dünyası geniş planda, kahramanlar sahneye girer (hayvan sesleriyle), Anne'nin sesi: "Merhaba çocuklar! Bugün …
   masalını dinleyeceğiz. Bir varmış, bir yokmuş..." (giriş kuralı, kullanıcı 2026-12-19)
2. Masal 4-6 bölümde (her biri 40-90 sn), bölümler arası kısa masal başlığı kartı.
3. Kapanış (30-50 sn): kahramanlar barışır/sevinir, Anne dersi söyler, izleyiciye söyletir, "Gökten üç elma düşmüş".
4. Masal günü yeni şarkı üretilmez.
   **Süre/bütçe:** 3.000 kredi ile masal ~4-5 dk olur; tüm kredi anlatıma gider (VOICE_CAP yerine toplam 3.000 sınırı). Süre için
   kural dışına çıkma; kullanıcı masal günü için ek kredi onaylarsa bu satır güncellenir.
5. Shorts: masalın en heyecanlı 20-40 sn'lik anı ya da tahmin sorusu (`hook` ör. "TAVŞAN MI|KAPLUMBAĞA MI?"); Shorts kapağı `cover.hero` = ana kahraman.

**Göndermeden önce kalite kontrolü (masal):** masalın bütün metnini sırayla yazdır ve baştan sona oku: mantık, zaman (-mış), akış,
eksik olay yok, hep Anne'nin sesi. Kapak (`node engine/thumb.js`) ve en az 4 kare (bölüm kartı, iki masal sahnesi, final) ve bir Shorts karesi aç; kahramanların doğru yöne baktığını,
üst üste binmediğini, hareketin anlatılanla aynı olduğunu, yakın/geniş planların değiştiğini gözle kontrol et; `build/mix_long.wav`'da
1-2 yerde efekt seslerinin konuşmayı bastırmadığını dinle (ffmpeg ile kesit al).
- **Başlık (kullanıcı, 2026-12-23):** `<Masalın YouTube'da aranan adı> Masalı <emoji> | Çizgi Film Masal | Pitişler` (ör. "Ağustos Böceği ile Karınca Masalı 🐜🎵 | Çizgi Film Masal | Pitişler"). "3D" YAZILMAZ. `make_episode.py` denetler. Etiketlere "çizgi film masal, çocuk masalları, masal dinle, uyku masalı, hayvan masalları, okul öncesi" ekle.

## MiniBebe'den öğrenilen teknikler (kullanıcı, 2026-12-06; 1,39 milyon abone, 931 milyon izlenme)
Kanalın 486 videosu izlenmeye göre incelendi. Uygula (karakterlerini, şarkı adlarını, sözlerini KOPYALAMA):
- **Kapak = dev, yüzü olan tek kahraman.** En çok izlenen 16 kapağın 14'ünde hiç yazı yok: kareyi dolduran, iri gözlü, gülümseyen,
  izleyiciye bakan tek hayvan/nesne (horoz, ördekler, tren, araba, aslan, meyveler). Bizde: `EP["thumbnail"]["style"]="dev"` +
  `hero` (yüzü olan emoji ya da `@` çizim) + en fazla tek kısa satır `title`; sayma konularında `group=3..5` (aynı kahramandan birkaç tane,
  "5 küçük ördek" etkisi). Süre/konu rozeti kalır (kullanıcı kuralı), logo sol altta. Haftada en az 2 uzun videoda bu stili kullan;
  "tek" (Shorts) ve "dogru_yanlis" (güvenlik) stilleri aynen sürer.
- **Canlı, sade arka plan** (yeşil çayır, mavi deniz, gece mavisi); kahraman ile arka plan arasında güçlü renk farkı.
- **Konu = tanıdık tek nesne + öğrenme kazanımı:** "Beş Küçük Ördek – Sayı Saymayı Öğreniyorum", "Parmak Ailesi ile Renkleri Öğreniyorum",
  "Kırmızı Balık ile Renkleri Öğreniyorum", "Çuf Çuf Tren Şarkısı", "Meyveleri Öğreniyoruz", "Temiz Ol Şarkısı – Ellerini Yıka".
  Bizde: konu seçerken tek sevimli kahraman (ördek, balık, tren, araba, aslan, meyve) + tek kazanım (sayılar, renkler, sesler, temizlik)
  birleştir; kahraman hikâyenin ve şarkının merkezinde olsun.
- **Başlık kalıbı:** `<Kahraman/şarkı adı> <emoji> – <Öğreniyorum/Öğreniyoruz kazanımı> | Pitişler`. "Öğreniyorum", "Şarkısı", "Masalı"
  gibi arama kelimeleri başlıkta geçsin.
- **Kısa ve tekrar eden şarkılar** (2-3 dk), sayma şarkıları, "... Seviyorsan Alkışla" türü katılımlı şarkılar, uyku/ninni içerikleri
  (uzun oynatma). Masal günlerinde uyku masalı tonunu kullan (sakin, akşam/gece arka planı uygun).
- **Shorts:** tek kahraman + emojili kısa başlık ("Kırmızı Araba Nerdesin? 🚗 #Shorts").
- **Tutarlı marka:** her kapakta aynı köşede logo.

## Abone ol animasyonu (kullanıcı, 2026-12-06) — otomatik
`tools/build.py` ve `engine/render.js` her uzun videoda **açılışta** (1. sn) ve **konu tanıtımında** (ilk sahne), Shorts'ta kapak karesinden
hemen sonra sol üstte (Shorts'ta ortada) küçük "ABONE OL 🔔" + 👍 düğmesi ve basan parmak animasyonu gösterir; sesli (tık, zil, ding).
Senaryoya bir şey eklemen gerekmez; Anne açılışta "Abone olmayı unutma!" demek ZORUNDA değil.

## Adımlar
1. `cd pitisler-otomasyon && git pull`. `D=$(TZ=Europe/Istanbul date +%F)`. `episodes/$D` zaten `READY` ise dur.
   Dünkü bölümde `published.json` yoksa raporda belirt.
2. **Trend araştırması** (10 dakikayı geçme):
   - `yt-dlp --flat-playlist --print "%(view_count)s | %(title)s | %(channel)s" "ytsearch30:<sorgu>"`. Sorgular:
     "çocuk şarkıları", "eğitici çizgi film", "okul öncesi", "taşıtlar ve sesleri", "hayvan sesleri çocuk" ve o güne özel bir konu.
   - Gerekirse WebSearch ile yaklaşan özel günlere bak (yılbaşı, 23 Nisan, bayramlar, mevsim geçişleri).
   - Seçtiğin konuyu ve nedenini rapora yaz.
3. `episodes/$D/source.py` dosyasını yaz. Biçim için `episodes/2026-11-30/source.py` örneğini izle (o bölüm 16 dakikaydı; yeni bölümler onun yaklaşık yarısı uzunlukta olmalı).
   Sahne türleri: `item`, `items`, `count`, `choice`, `text`, `snowman`, `song`.
   Arka planlar: `sunburst`, `home`, `park`, `road`, `farm`, `night`, `sea`, `winter`. `snow: True` kar ekler.
3b. **Görseller (kullanıcı, 2026-12-22):** sahnedeki hayvan/araç/eşyaları `assets/sprites3d/katalog.json` ile karşılaştır.
   Eksik varsa `motor3d/`'ye modelini ekle, `python3 motor3d/uret.py kaydet <ad>` ile üret, kontrol et, commit et (kredisiz; adımlar
   `.claude/skills/pitisler-gorsel/SKILL.md` "Yeni model ekleme"). Ücretli görsel üretimi yapma. Her sahnenin bir karesine bak.
4. `python3 tools/make_episode.py episodes/$D`, ardından `python3 tools/voice_batch.py prompts episodes/$D`.
5. **Seslendirme (ElevenLabs bağlayıcısı):** günün adıyla bir flow aç (`creative_create_flow`). Her
   `build/voice_<ad>.txt` için `creative_generate_speech` çağır: `model_id` = `build/voice_models.json`'daki değer (eleven_v4 ya da tasarrufta eleven_flash_v2_5), `voice_id` karaktere göre
   (`tools/make_episode.py` → `VOICES`), `generations_count=1`, `prompt` = dosyanın içeriği. Hepsini başlat, sonra
   `creative_get_flow_run_status` ile bekle. Her sonucu `curl -sf -o episodes/$D/build/voice_<ad>.mp3 "<content_url>"` ile indir.
   Bir üretimi asla aynı içerikle ikinci kez başlatma (kredi harcar).
6. `python3 tools/voice_batch.py split episodes/$D`. Sessizliklerle bölünemeyen bir grup ("TEK TEK ÜRETİLECEK") çıkarsa
   tahmine dayalı kesme YAPMA. Yazıya dökerek böl:
   - `creative_attach_reference_file` ile o grubun ses URL'sini aynı flow'a ekle,
   - `creative_transcribe_audio` (`eleven_scribe_v1`, `connect_from` = eklenen düğüm) çalıştır,
   - sonuçtaki `words_download_url`'yi `episodes/$D/build/words_<ad>.json` olarak indir,
   - `python3 tools/split_by_transcript.py episodes/$D <ad> episodes/$D/build/words_<ad>.json`.
   Bu da başarısız olursa yalnızca bulunamayan replikleri tek tek üret (`voice_jobs.json`'daki `prompt`).
   Son kontrol: her replik dosyasının süresi metin uzunluğuyla uyumlu olmalı (çok kısa ya da çok uzun olan yok).
7. **Şarkı: ASKIDA (madde 4), bu adımı UYGULAMA.** Eski yöntem: `creative_generate_in_flow` → `node_type="music"`, `model_id="eleven_music_v2_5"`, `generations_count=1`.
   Prompt'ta türü, tempoyu, enstrümanları, aile vokalini (yukarıdaki kural) ve sözleri yaz. İndir: `episodes/$D/audio/song.mp3`.
   **Şarkıyı yazıya dök** (karakterlerin ağız hareketi ve karaoke için zorunlu): şarkı URL'sini `creative_attach_reference_file`
   ile flow'a ekle → `creative_transcribe_audio` (`eleven_scribe_v1`) → `words_download_url`'yi
   `episodes/$D/audio/song.words.json` olarak indir (bu dosya depoya gönderilir).
8. **Kontrol:** `python3 tools/build.py episodes/$D`. Toplam süre en az 6:00 (yalnız yeni öykü; eski öykü ancak tekrar olmuyorsa eklenir). Kredi bütçesini aşmadan sahne ekle ya da çıkar.
   İki kare kontrol et: `node engine/render.js episodes/$D/build/timeline_long.json x --frame 120 --png /tmp/k.jpg`.
9. **Denetçi, sonra gönder:** aşağıdaki "Denetçi" adımlarını bitir, onay yazılınca `touch episodes/$D/READY`, `git add episodes/$D` (build klasörü hariç), commit ve push.
   Gönderim, GitHub Actions'taki "Bölümü üret ve yayınla" iş akışını başlatır.
10. **Rapor:** Konu ve gerekçesi, başlık, süre, Shorts başlığı, harcanan yaklaşık kredi ve sorunlar (kısa, Türkçe).

## Denetçi (zorunlu; kullanıcı, 2026-12-24: "yayınlanmadan birlikte kontrol edin, tutarsız yerleri düzeltin, ondan sonra yayınla")
Onaysız bölüm yayınlanmaz: `publish.yml`, `episodes/<bölüm>/DENETIM.json` yoksa ya da bölüm onaydan sonra değiştiyse durur. Pazar videosu ve perşembenin ikinci videosu da denetlenir.
1. **Önce kendin bak:** `node tools/film_onizle.js` şeridi ve kapak. Görünen yanlışları düzelt.
2. **Çizdir (en geç 07:45):** `date > episodes/$B/DENETLE`, `git add episodes/$B`, commit iletisi **`[denetle] $B`** (köşeli yazı şart, son commit olsun), push. Yalnız çizilir, YouTube'a gitmez (8 makine, yaklaşık 30-45 dk).
3. **Kareleri al:** iş bitince `git fetch origin denetim && mkdir -p /tmp/denetim && git archive FETCH_HEAD $B | tar -x -C /tmp/denetim`.
4. **Denetçi ajanı çağır** (kullanıcı istedi, her bölümde izinli): Agent aracı, `subagent_type="pitisler-denetci"`; listede yoksa `general-purpose` ajana "`.claude/agents/pitisler-denetci.md` dosyasını oku ve aynen uygula" de. Bölüm klasörünü ve `/tmp/denetim/$B` yolunu ver.
5. **Birlikte düzeltin:** bulguların hepsini `source.py`'de (ya da motorda) düzelt, `make_episode.py` + `build.py`, değişen sahneyi `film_onizle.js` ile çizip aynı ajana göster. Hikâye ya da birden çok sahne değiştiyse 2. adımı yinele. Ses yeniden üretilmeden çözülebiliyorsa üretme.
6. **Onay:** hepsi en az 8 ve `KARAR: ONAY` olunca `python3 tools/denetci.py onay episodes/$B --puan hikaye=..,gorsel=..,hareket=..,kapak=..,ses=.. --duzeltilen "..."`. Puanı ajan verir, sen uydurma.
7. **Sonra** `READY` (en geç **09:15**; perşembenin ikincisi 10:30). Çizilen sahneler önbellekten gelir, kısa sürer. Son videoda ölçüm HATA bulursa yükleme yapılmaz: iş akışını izle, düzelt, yeniden gönder.

- **Yetişmezse geç yayınla, denetimsiz yayınlama (kullanıcı, 2026-12-24: "mutlaka denetle ondan sonra yayınla").** Onay 09:15'e yetişmezse video o gün daha geç bir saate kalır; puan yükseltilerek ya da adım atlanarak saat kurtarılmaz. Raporda yaz.
- `mantik_denetim.py` ayrıca eşya boyunu, renk karışımını ve söylenen rengin ekranda olduğunu denetler (HATA); cümledeki hareketi yapan yoksa UYARI yazar: her uyarıyı sahnede düzelt ya da neden doğru olduğunu denetçiye söyle.

## Pazar: Derleme (0 kredi)
- **Mantık (kullanıcı, 2026-12-24):** `make_compilation.py` sonunda HATA yazarsa (27 Aralık'ta 22 ve 24 Aralık sahneleri için yazacak) sahneyi yalnız pazar videosunun `episode.json`'ında düzelt; ses aynı kalır. `tools/denetci.py onay` hata varken onay yazmaz.
- **KURAL (kullanıcı, 2026-12-05):** Hafta sonu videolarının başlığında, kapağında, açıklamasında ve etiketlerinde "derleme",
  "tekrar", "bir arada" gibi ifadeler YAZILMAZ; yalnızca içerik yazılır (ör. "Kar Yağdı! • Hayvanlar Ne Yer? • Taşıtlar ve Sesleri |
  20 Dakika Eğitici Çizgi Film | Pitişler", kapakta "KAR YAĞDI! / HAYVANLAR!", etiket "20 DAKİKA"). `make_compilation.py` bunu
  kendisi yapar; elle başlık yazarsan da bu kurala uy.
PAZAR yeni bölüm ÜRETME (cumartesi yeni bölüm günüdür). Pazar sadece şunları yap:
1. `D=$(TZ=Europe/Istanbul date +%F)`; `episodes/$D` zaten `READY` ise dur.
2. `python3 tools/make_compilation.py $D` — o haftanın **pazartesi + salı + perşembe 13:00 + cumartesi** videolarını
   bölümlerini baştan sona birleştirir (aradaki vedalar ve tekrar eden şarkılar çıkarılır, sesler kopyalanır, kredi harcanmaz).
   Eksik gün varsa uyarı verir; o günü atlar. Hiç bölüm yoksa raporla ve dur.
3. `python3 tools/build.py episodes/$D` → süreyi raporla (kaynak bölümlere göre değişir; kısaltmaya çalışma).
4. `episode.json`'daki başlığı ve kapağı gözden geçir: başlıkta konular emojisiz ve kısa, `{DK}` yayında gerçek süreyle dolar. Başlığı arama sorgusu kuralına göre elle yaz. Shorts kendiliğinden kurulur (her videodan bir soru).
   Kapağı `node engine/thumb.js episodes/$D/episode.json /tmp/kapak.jpg` ile kontrol et. **Kapak hafta içi kapaklardan biriyle aynı kalmasın (kullanıcı, 2026-12-27: "dün ve bugünkü kapak aynı olmuş"; `denetci.py onay` aynıysa durur):** son günün konusunu değil haftanın başka bir konusunu öne al, yazıyı ve mekânı değiştir; bölümlerin kahramanlarını tek sahnede, çakışmadan yan yana koy.
5. "Denetçi" adımları, sonra `touch episodes/$D/READY`, `git add episodes/$D` (build hariç), commit, push. Rapor: derlemeye giren bölümler ve süre.

## Ölçüm disiplini ve haftalık inceleme (youtube-data-skills paketinden uyarlandı)
- Aynı anda yalnızca TEK şeyi değiştir (ör. kapak stili ya da başlık kalıbı) ve 2-4 hafta izle. Kanalın en çok izlenen videolarının
  başlığına ve kapağına dokunma; algoritmanın testini sıfırlar.
- **Pazar**, derlemeyi gönderdikten sonra (kredisiz, 10 dakikayı geçme): son 7 günün en çok izlenen Türkçe çocuk videolarını
  `yt-dlp` ile bul, ilk 10'unun kapağını `https://i.ytimg.com/vi/<id>/mqdefault.jpg` ile indirip incele: yüz/ifade, yazı miktarı, renk,
  nesne, kompozisyon. Kendi son 7 günlük kapaklarımızla karşılaştır; 3 maddelik öğrenimi `docs/HAFTALIK_NOTLAR.md`'ye tarihle ekle ve
  gelecek haftanın kapak/başlık seçimlerinde uygula. Kanal kuralları (stil, karakterler, süre, kredi) değişmez.
- Çocuklara özel videolarda yorumlar kapalıdır; yorum analizi yapılmaz.

## Kapanış ekranı (2026-12-03'ten itibaren)
- Her uzun video ve Shorts, Ada'nın sesiyle "Pitişler'e abone olmayı ve beğenmeyi unutmayın! Hoşça kalın!" diyerek biter.
- Ses hazır dosyadır: `assets/outro/ada_abone.mp3` (+ `ada_abone.json` zamanlamaları). `tools/build.py` otomatik ekler; **yeniden seslendirme yapma, kredi harcama**.
- Ekranda: büyük Ada, el sallayan aile, "ABONE OL" (basılınca "ABONE OLUNDU ✓") ve "BEĞEN" düğmeleri, el işareti, konfeti.
- "Yarın 11:00'de yeni bölüm" yazısı/sözü **kullanılmaz** (senaryoda da kapanışa böyle bir cümle ekleme).
