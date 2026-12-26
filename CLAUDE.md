# Pitişler otomasyonu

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

> **MANTIK HATASI YOK (kullanıcı, 2026-12-24; 24 Aralık videosunda üçü de yayına çıktı):** (1) **Boy:** hayvan ve insan araçtan küçüktür (kedi çöp kamyonundan büyük olamaz). (2) **Yolcu:** aile arabayla gelirken arabanın içinde görünür (`@araba_ici`), boş araba gelip içinden insan çıkmaz. (3) **Yön:** iş, nesnesine doğru yapılır (kepçe kuma bakar ve ona değer). `make_episode.py` bunları `tools/mantik_denetim.py` ile denetler, hata varsa DURUR; hatalı eski öykü yeni videonun arkasına eklenmez; denetçi ajan karede yeniden bakar (eski öyküler dahil). (4) **Eşya boyu:** kova, kutu gibi eşya videoda gerçek boyundadır, çocuktan büyük olmaz (yalnız kapakta büyütülebilir). (5) **Eşzaman:** anlatılan şey tam o cümlede ekranda olur; sonuç söylenmeden görünmez, söylenen renk ekrandaki renktir. Ayrıntı: sinema.md "Mantık".

> **KANAL PAKETİ (kullanıcı onayladı, 2026-12-24 itibarıyla GEÇERLİ; eski süre, etiket ve kapak yazısı kurallarının yerine geçer; dayanağı docs/KANAL_PAKET_ANALIZI.md):**
> 1. **Kapak köşesi:** sağ üstte Uras ile Ada'nın **yalnız kafaları**, maskot gibi, yüzleri izleyiciye dönük, 5 px beyaz konturlu; bitişik, Uras önde, altlarında yatay oval "Pitişler" logosu. **ONAYLI TASARIM KALIBI (kullanıcı, 2026-12-24: başlık, kapak ve maskot "yeni tasarım kalıbımız", tüm kapaklarda): kullanıcı istemeden DEĞİŞTİRME** (`engine/thumb.js` kendisi çizer, her mevsim AYNI, şapkasız: kullanıcı, 2026-12-25; mevsim yalnız kapak sahnesinde ve videoda görünür; `assets/maskot/`). O alana (x > .72, y < .38) kahraman ya da eşya koyma.
> 2. **Kapak yazısı:** en çok **3 kelime** ve velinin yazacağı bir **arama sorgusu** ("KEMER NASIL|TAKILIR?"). Süre etiketi başlıktan küçük kalır, kenar boşluğu dardır (kullanıcı, 2026-12-24: "%30 küçült, başlıktan çok dikkat çekiyor"; motor kendisi çizer, boyunu değiştirme) ve **yalnız dakikayı** yazar ("11 DAKİKA"); konu ya da soru sayısı YAZMAZ (kullanıcı, 2026-12-24). Sen yalnız `badge="{DK} DAKİKA"` yaz. Sol altta dursun (`badge_yer="sol"`; sağ altı YouTube'un süre yazısı kapatır), köşede genişliğin %28'i, yüksekliğin %18'i kadar yer boş kalsın.
> 3. **Kapak rengi canlı** (doygunluk en az ~0,54, kendiliğinden). Kapakta gerçek olay anı: `kare=dict(replik="c2s0l3", ek=.6, zoom=1.2, x=.4, y=.5)` filmden kare alır.
> 4. **Başlık en çok 62 karakter** (Shorts dahil): aranan cümle + olay + "| Pitişler". Uzunsa `make_episode.py` durur. Masal adı uzunsa sondaki "| Pitişler" düşer.
> 5. **Süre en az 6 dakika**, konuya göre uzar. Yeni öykünün uzunluğunu ElevenLabs kredisi belirler (dakikası ~400-550 kredi; bölüm sınırı aynı: 3.000, cuma 4.500).
> 6. **TEKRAR YOK (kullanıcı, 2026-12-26: "son videoların hepsinde kepçe, damperli kamyon var, çok tekrarlıyorsun"):** yeni öykü başta gelir; arkaya eski öykü ancak son 30 günde HİÇBİR videoda (kendi günü, pazar derlemesi, başka videonun arkası) görünmediyse eklenir. Uygun öykü yoksa hiçbir şey eklenmez, video kısa kalır: **kısa video, tekrardan iyidir**. Seçimi `make_episode.py` yapar, `arka`'ya elle öykü YAZMA. Kepçe, damperli kamyon, vinç gibi iş makineleri 30 gün boyunca yeni öyküde de kullanılmaz (`make_episode.py` durur). Konu seçerken son 14 günün konularına ve kahramanlarına bak, aynısını seçme. Arkaya öykü eklenmiyorsa video kısa bir vedayla biter. Pazar videosuna eklenmez.
> 7. **Tek tıkla abone** bağlantısı açıklamanın başındadır (kendiliğinden).
> 0. **DENETÇİ ONAYI OLMADAN YAYIN YOK:** video, Shorts ve kapak READY'den önce çizdirilir, `pitisler-denetci` ajanı (`.claude/agents/`) gerçek karelere bakar, tutarsızlıklar birlikte düzeltilir, onay yazılır, ondan sonra yayınlanır. Adımlar: docs/GUNLUK_GOREV.md "Denetçi".
> 8. **Mevsime uygun giyim ve tema:** senaryoda yine `@ada3 @uras3 @anne3 @baba3` yaz; kıyafeti `tools/mevsim.py` seçer (kış dışarısı: bere, atkı, bot; ev, okul ve araba içi: uzun kol). Kışın dış sahneye `bg="winter"` ya da `"park@kis"` ver; olayı da mevsimden seç (kar, yılbaşı, yağmur, plaj…).

> **BAŞLIK VE ZAMAN DAMGASI = ARAMA SORGUSU (kullanıcı, 2026-12-23):** Başlık konuyla birlikte seçilir ve velinin arama kutusuna yazma ihtimali en yüksek cümleyle başlar (`python3 tools/arama.py "konu"`; seçilen cümle `EP["arama"]`). Açıklamadaki bütün zaman damgaları da arama sorusu gibidir: "Arabada çocuklar nereye oturur?" (her bölümde `ara="...?"`).

> **GEÇERLİ KURAL:** Günlük bölümler **en az 6 dakika** (yukarıdaki KANAL PAKETİ) ve bölüm başına **en fazla 3.000 ElevenLabs kredisi** (cuma: en fazla 4.500); **anlatıcı ve öğretmen Anne'dir** (Baba destekleyici); **pazar derlemesinde yeni seslendirme yok** (Shorts'u hazır seslerden "Bil Bakalım" sorularıyla kendiliğinden kurulur). Pekiştirme soruları (4) videoda sürer; kapakta yalnız süre yazar. **Şarkı YOK** (kullanıcı, 2026-12-07 ve 2026-12-10). **Tüm videolarda (günlük, masal, Shorts) anlatılan her şey canlandırılır, tek resim gösterilmez; yer kalmazsa aile yerine yalnızca anlatıcı Anne köşede durur** (kullanıcı, 2026-12-07). **Olay arka planda canlandırılır**: hikâyede olan şey (saplanma, çekme, kazma…) tek resimle değil, araçların/hayvanların yolda gerçekten yaptığı bir sahneyle gösterilir (`show=dict(type="story", family=True, ...)`, ayrıntı docs/GUNLUK_GOREV.md). Sabah gelen otomatik mesaj ile bu belge çelişirse bu belge geçerlidir.

> **MASAL STRATEJİSİ (kullanıcı onayladı, 2026-12-23; 24 Aralık 2026'dan itibaren):** docs/MASAL_STRATEJISI.md bağlayıcıdır. Kısaca: masal sırası `docs/KONU_HAVUZU.md` takviminden; masal başlığı `<Masalın aranan adı> Masalı <emoji> | Çizgi Film Masal | Pitişler` (**"3D" YAZILMAZ**, kullanıcı); kapakta tek olay anı, 1-3 büyük yüz, zıt duygular; 3-4 haftada bir sevilen kahramana özgün yeni macera; Shorts masalın en heyecanlı anı; süreyi uzatmak için dolgu yok.

> **KONSEPT: DERS OLAYIN İÇİNDE (kullanıcı, 2026-12-23; docs/OGRETICI_EGLENDIRICI.md):** Öğretici ve eğlendirici videolar eşit izleniyor; öne çıkan, bir olay anlatan video. Öncelikli konu ve çarşamba bölümleri ders anlatmaz, bir **sorunla başlar**, kahramanlar çözerken çocuk öğrenir; başlık ve kapak dersi değil olayı söyler ("Otobüs Geldi! Kim Biniyor?" gibi). Gezegenler ve dinozorlar çarşamba yayınlanır; 11 Mart'ta karşılaştırılıp tutan konudan devam edilir.

> **RİTİM: SESSİZ BOŞLUK YOK (kullanıcı, 2026-12-23):** **ONAYLANDI, 24 Aralık 2026'dan itibaren TÜM videolarda sabit (kullanıcı: "tempo, vurgu, tonlama, hız ve aralar gayet iyi, bunu koru"): hız 1,03 + cümle arası 0,79 sn (kullanıcı aynı gün önce %20, sonra %10 artırttı); kullanıcı istemeden DEĞİŞTİRME.** Anlatıcı hızı 1,03 kat (kullanıcı 1,2'yi "jet gibi" buldu, 1,14'ü de %10 yavaşlattı; 1,03 için "çok iyi, hiç oynama" dedi: DEĞİŞTİRME). Her an ya anlatım ya müzik ya görsel hareket vardır. `tools/build.py` bunu kendisi yapar: replik arası 0,79-1,00 sn, soru sonrası en çok 1,71 sn, bölüm geçişi 1,2 sn, boşlukta müzik yükselir. Süreyi `pause` ile DOLDURMA, uzun olsun istiyorsan daha çok olay ve cümle yaz. Cuma yapım sahnesi gibi bilerek konuşmasız hareket: `pause` 4 sn ve üstü, o sürede sahnede sürekli hareket olmalı.

> **ANLATICI VURGUSU (kullanıcı, 2026-12-23: "ses çok tekdüze, profesyonel anlatıcı gibi olsun"):** Bremen'deki (2026-12-23) anlatım onaylandı ve KALICIDIR: "hız, tempo ve vurgular hep böyle olsun, tüm karakter sesleri için". Anne, Baba, Ada, Uras ve hayvanların HEPSİ `eleven_v4` ile, duygu etiketi ve `*vurgu*` ile konuşur; tempo ayarları değişmez (hızlı/ucuz model KULLANILMAZ; aynı fiyat). Kurallar: docs/GUNLUK_GOREV.md "Anlatıcı vurgusu".

> **ANLATILAN HER ŞEY SAHNEDE GÖRÜNÜR (kullanıcı, 2026-12-23: "senaryoda bir objeden bahsediyorsan görsel olarak da olmasına dikkat et"; Bremen'de eşek trompet çalıyordu ama trompet yoktu):** Metinde adı geçen her nesne, hayvan ve araç o replikte ekranda olmalı; çalınan, taşınan, tutulan nesne kahramanın ELİNDE durur (`tut=<oyuncu no>`) ve sahne değişse de onunla kalır. `make_episode.py` bunu denetler (`tools/nesne_denetim.py`) ve eksik varsa durur. Listede olmayan nesneyi `SOZLUK`'e ekle; modeli yoksa önce `motor3d/`'ye ekle ya da cümleyi değiştir.

> **AİLE VE HAYVANLAR DENGELİ (kullanıcı, 2026-12-23):** Anne, Baba, Ada ve Uras'ın 3B modelleri var: `@anne3 @baba3 @ada3 @uras3`; **gerçek boyları Baba 180, Anne 165, Uras 120, Ada 100 cm; video, araba, kapak, her yerde bu oran korunur (motor kendisi yapar, bozma)**; hayvanlarla aynı hareketleri yapar (yürür, koşar, zıplar, konuşur, oturur, kemer takar). Hafta içinde aile ve hayvanlar dengeli kullanılır; ağırlık `config/kadro.json`'dadır (beğeni oranına göre kendisi hesaplanır). Ayrıntı: docs/GUNLUK_GOREV.md "Aile ve hayvan dengesi".

> **KAPAKTA ÇAKIŞMA YOK (kullanıcı, 2026-12-23):** Kapaktaki karakterler birbirinin üstüne binmez, başlığın ya da etiketin arkasında kalmaz; aralarında boşlukla durur (hazır düzen: `.claude/skills/pitisler-gorsel/ornekler/aile_kapak.json`). `engine/thumb.js` "UYARI kapak" yazarsa düzeltmeden READY gönderme.

> **"DEDİ / DEMİŞ" KURALI (kullanıcı, 2026-12-23):** Anlatıcı bir kahramanın sözünü aktarınca cümleyi "demiş" ya da "dedi" ile bağlar: "Üst üste dizilelim! demiş eşek." Masalda "demiş", öğretici videoda "dedi". Sözü iki noktayla bırakma ("Eşek bir fikir bulmuş: Üst üste çıkalım!" YANLIŞ).

> **GÖRSEL YETENEK (kullanıcı, 2026-12-22; 23 Aralık 2026'dan itibaren TÜM video, Shorts ve kapaklar):** Görsel, arka plan ve hareketler **`.claude/skills/pitisler-gorsel/SKILL.md`** yeteneğiyle yapılır; bölüm yazmadan ÖNCE oku. Hayvan, araç, eşya ve mekânlar depodaki kredisiz 3B motordan gelir (`assets/sprites3d/katalog.json`, `assets/arka/`); aile onaylı 2B çizimlerdir ve `assets/sprites/` altındaki canlandırılmış karelerle oynar. **Ücretli görsel üretimi YOK**: katalogda olmayan hayvan/araç/mekân `motor3d/`'ye model olarak eklenir. Her şey bir kez üretilir, depodan kullanılır. Ayrıntı: docs/GORSEL_KUTUPHANE.md.

> **SİNEMA (kullanıcı, 2026-12-22; 23 Aralık 2026'dan itibaren):** Videolar çizgi film gibi akıcı ve sinematik olmalı. `show type="story"` sahneleri gerçek 3B film olarak çekilir; bölüm yazmadan önce **`.claude/skills/pitisler-gorsel/kurallar/sinema.md`** oku, ışığı duyguya göre seç (`bg="park@gunbatimi"`), göndermeden önce `tools/film_onizle.js` şeridine bak. Yayın makinesinde çizim 1-1,5 saat sürer: denetim çizimi en geç 07:45, READY en geç 09:15 TR.

> **KAPAK BAŞLIĞI VE ANNE SESİ (kullanıcı, 2026-12-22):** Kapaktaki kahverengi tabela KALKTI; başlık zeminsiz, büyük, kabartma renkli harflerle sol üstte durur (`engine/thumb.js`, kendiliğinden). Anne'nin sesi ElevenLabs'te yenilendi; ses kimliği aynı (`dUbpJ5qw9ZFmjWPvD77r`, "Demet"), yeni üretilen tüm Anne replikleri yeni sesle çıkar. Eski bölümlerin hazır kayıtları (derlemelerde) eski sesle kalır.

> **SESLER VE MÜZİK (kullanıcı, 2026-12-23):** 24 Aralık'tan itibaren tüm videolarda onaylanan sesler çalar; `tools/build.py` günün müziğini (öğretici, masal, yaratıcı) ve hayvan seslerini kendisi seçer. Yeni müzik ve efekt yalnızca **ACE-Step 1.5** ile üretilir (`tools/muzik/`), başka yerde üretilmez. Koşu, ağır adım, sihir ve zıplama sesleri de ACE-Step'tendir (onaylı). Onaylanan hayvan sesleri gerçek CC0 kayıttır (`assets/sfx/KAYNAK.md`). Konuşma sesleri ElevenLabs'te kalır.

> **ADLAR (kullanıcı, 2026-12-23):** Videoda, başlıkta ve açıklamada "Baba İbrahim" ya da "Anne Demet" denmez; kısaca **"Baba"** ve **"Anne"**.

> **VİDEO GİRİŞİ (kullanıcı, 2026-12-19):** "Merhaba, ben İbrahim/Ada/Uras" gibi tanıtma replikleri YOK; Anne açar: "Merhaba çocuklar! Bugün … öğreneceğiz / yapacağız." (masal: "… masalını dinleyeceğiz").

Bu depo, Pitişler YouTube kanalı (çocuklar için Türkçe eğitici çizgi film) için günlük video üretim hattıdır.

- Günlük bölüm görevi: **docs/GUNLUK_GOREV.md** dosyasını oku ve adım adım uygula.
- Bölüm biçimi örneği: `episodes/2026-11-30/source.py`.
- Görsel yetenek: `.claude/skills/pitisler-gorsel/`; 3B model motoru: `motor3d/`.
- Video motoru: `engine/` (Node + Playwright, SVG kareler → ffmpeg). Ses ve zamanlama: `tools/build.py`.
- Yayın: `.github/workflows/publish.yml` (`episodes/<tarih>/READY` gönderildiğinde çalışır) ve `tools/publish.py`.
- Kimlik bilgileri depoya ASLA yazılmaz; GitHub Actions gizli değerlerindedir (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN).
- Tüm metinler ve iletişim Türkçe.
