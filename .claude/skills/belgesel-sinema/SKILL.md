---
name: belgesel-sinema
description: Binbir Hikaye için sinematik belgesel, efsane, tarih ve korku videosu planlarken, çekim istemi yazarken, kurgularken, seslendirirken veya bitmiş videoyu denetlerken kullan. Film yapısı, plan ölçekleri, kamera hareketi, ışık, geçiş, ses ve kalite kontrolünü kapsar.
---

# Belgesel sinema rehberi

Kaynaklar: **[C]** Cinetic (github.com/Leonxlnx/cinetic, MIT, © 2026 Leonxlnx) rehberlerinden uyarlandı. **[S]** genel sinema bilgisidir, Cinetic'te yoktur.
Cinetic ürün tanıtım filmleri için yazılmıştır. Özgün metinler `kaynak/` klasöründe, çalışan araçlar `../cinetic-studio/scripts/` içindedir. Çeliştikleri yerde **bu dosya geçerlidir**.

## 1. Yapı
Önce beş satır yaz [C]: **Kim** (izleyicinin ilk saniyeden izlediği tek kişi) · **Ne istiyor, bedeli ne** (giderek kötüleşen tek bir görüntü) · **Dönüş** · **Adımlar** (her biri öncekinin sonucu) · **Karşılık** (açılıştaki görüntü değişmiş olarak geri gelir).

- Filmi tek cümlede "ama", "bu yüzden" ile anlat. "Ve" ile bağlanan bir listeye dönüşüyorsa yapıyı yeniden kur. [C]
- İlk dönüş %20-30, ikinci dönüş %55-70, doruk %80-88. [C] Bunlar başlangıç noktasıdır, hikâye haklıysa kayabilir.
- Dönüş **gösterilir**, yalnızca anlatılmaz. [C]
- Ana karakter uzun süre kaybolmasın. Gerçek olay bölümlerinin arasına karakterden kısa bir plan koy. [S]
- Yinelenen simge: aynı nesne en az üç kez, her seferinde başka anlamla döner (ör. kırmızı ışık). [C]
- Gerçek olay ile kurgu ekranda ayrılır (yer ve yıl yazısı). Kaynağı doğrulanmayan bilgi anlatıma girmez.

## 2. Plan ölçeği ve açı [S]
| Plan | Ne zaman | İstem karşılığı |
|---|---|---|
| Çok genel | Yer, yalnızlık, ölçek | extreme wide shot, tiny figure |
| Genel | Kişi ve çevresi | wide shot, full body |
| Orta | Eylem, konuşma | medium shot, waist up |
| Yakın | Karar, korku | close-up, face fills frame |
| Ayrıntı | İpucu, simge | extreme close-up, macro |

- Yan yana iki planın ölçeği belirgin biçimde değişsin; benzer iki plan sıçrama gibi görünür.
- Alt açı güç verir, üst açı küçültür, göz hizası eşitler, omuz üstü izleniyor duygusu yaratır.
- 180 derece kuralı: iki kişi arasında kamera hep aynı tarafta kalır. Bakış yönleri tutarlı olsun.
- Geniş açı (24 mm) mekânı ve tedirginliği, 50 mm doğallığı, uzun odak (85 mm ve üstü) yalıtılmışlığı verir.
- Korkuda boş alan bırak: kadrajın boş tarafı izleyiciye tehdidi bekletir. Tehdidi geç ve eksik göster.

## 3. Kamera
- **Klip başına tek hareket.** Yapay zekâ videosunda iki hareket birden isteme. [S]
- Tutulan planda bile hafif bir hareket olsun, ama yönü ortada tersine dönmesin. [C]
- Yaklaşma bir karara ya da korkuya, uzaklaşma ölçeği ve sonucu göstermeye yarar. [C]
- Önce bütünü, sonra ayrıntıyı göster; ikisinde ortak bir işaret bulunsun. [C]
- Sallanan el kamerası yalnızca kaos ve kovalamaca için. (Cinetic tümden yasaklar; belgeselde bilinçli istisna.) [S]
- Üst üste üç benzer yaklaşma koyma. [C]

| Hareket | Etki | İstem karşılığı |
|---|---|---|
| Yavaş yaklaşma | gerilim, karar | very slow dolly push-in |
| Geri çekilme | yalnızlık, ölçek | slow pull-back reveal |
| Yana kayma | gözlem, kalabalık | slow lateral tracking shot |
| Vinç | açılış, kapanış | slow crane up / crane down |
| Havadan süzülme | şehir, kader | slow aerial glide forward |
| Odak kaydırma | asıl önemli olanı gösterme | rack focus from foreground to background |
| Sabit | tanıklık, dehşet | locked-off static shot |

## 4. Işık ve renk
- Her sahnede ışığın kaynağı belli olsun: pencere, fener, trafik lambası. [S]
- Renk anlam taşır ve film boyunca aynı anlamda kalır [C]: ör. soğuk mavi = düzen çöktü, altın = umut, kırmızı = kural.
- Işık ve renk düzeni yalnızca hikâye yer ya da durum değiştirince değişir. [C]
- Bütün klipler aynı renk düzeltmesinden geçer; siyahlar tamamen ezilmez. [C]

## 5. İstem kalıbı (AI video) [S]
`One continuous cinematic documentary shot, photorealistic, 35mm film. [ölçek ve açı] of [özne, sabit karakter tarifi]. [tek eylem]. [yer, saat, hava]. [ışık kaynağı ve renk]. [tek kamera hareketi]. No text. Audio: [ortam sesi], no music, no voices.`

- Karakter tarifini her klipte **kelimesi kelimesine** yinele, onaylı karakter görselini referans ver.
- Olmaması gerekenleri açık yaz ("no other cars"). Gerçek kişi adı ya da yüzü kullanma.
- Kesişen klipler için: ilkinin son karesinde ve ikincinin ilk karesinde aynı nesneyi aynı yere yerleştir.

## 6. Geçişler
Her geçiş ya izlenen nesneyi taşır ya da vuruşa denk gelen sert kesmedir. [C]

| Geçiş | Nasıl | Kullanım |
|---|---|---|
| Eşleme kesmesi | aynı nesne ya da biçim, aynı yer, boy farkı en çok %10 [C] | zaman atlaması |
| Neden-sonuç | eylemde bitir, sonucuyla başla [C] | olay zinciri |
| Hareket üstünde kesme | iki plan aynı yönde hareketliyken kes [C] | hız |
| Örtme | öndeki nesne kadrajı kaplarken değiştir [C] | gizli kesme |
| Ses önden (J kesme) | yeni sahnenin sesi görüntüden 0,3-1 sn önce [S] | merak, akıcılık |
| Ses kalır (L kesme) | eski ses yeni görüntüde sürer [S] | yankı, yas |
| Siyaha kesme | 0,5-1,5 sn tam karanlık [S] | dehşet, bölüm sonu |

Aynı tür geçişi üst üste üç kez kullanma. [C] Süslü efekt yerine temiz kesmeyi yeğle.

## 7. Ritim
- Hızlı ve yavaş bölümleri dönüşümlü kur; doruktan ve açıklamadan hemen önce kısa bir durak bırak. [C]
- Belgesel başlangıç ölçüsü: sıradan plan 4-7 sn, duygusal plan 7-10 sn, kaos 0,7-2 sn. [S]
- Cinetic'in 1-2 saniyelik vuruşları reklam içindir; anlatımlı belgeselde kullanma.
- Artan liste sıkışarak hızlanır (ör. 9, 7, 5, 4, 3 kare), eşit aralıkla yürümez. [C]
- Fısıltılı ya da ağır cümleden sonra 0,8-1,5 sn konuşmasız bırak. [S]

## 8. Ses
- Sıra: önce anlatım, sonra müzik, sonra yalnızca gerekli efektler. İkisi çatışırsa birini çıkar. [C]
- Müzik anlatımın 8-12 dB altında. [C] Bütün film yaklaşık -14 LUFS, tepe -1 dBTP altı. [C]
- Büyük vuruştan önce müzik 0,25-0,75 sn kesilir; asıl vuruş müziğin geri dönüşüdür. [C]
- Efektin **en güçlü anı** kareye denk gelir, dosyanın başı değil. [C]
- Hikâyenin dönüşünde müziğin karakteri değişsin. Film boyunca aynı yoğunlukta kalmasın. [C]
- Pes darbe ve yükselen gerilim sesi filmde en çok 3-4 kez. (Cinetic yasaklar; belgesel ve korkuda ölçülü istisna.) [S]
- Müzik önerisi: `sound.py suggest music --prefer "dark cinematic strings tension"`. CC BY parçada eser, sanatçı ve lisans bağlantısı YouTube açıklamasına yazılır. Kullanmadan önce lisansı kaynağından doğrula.

## 9. Denetim
Araçlar `numpy opencv-python-headless` ister (yazı araçları ayrıca `skia-python uharfbuzz scipy`). Çıktıları geçici klasöre yaz.

```sh
A=.claude/skills/cinetic-studio/scripts
python $A/tempo.py film.mp4 --out pace.json --tail 3                       # durgun bölümler
python $A/review.py film.mp4 --web --fps 24 --size 1920x1080 --out rapor   # renk etiketi, ses, çift kare, parlama
python $A/study.py film.mp4 --out hareket.json                              # yinelenen yaklaşmalar
```

1. Ritim aracının işaretlediği bölümleri **izle**; bilinçli durak ise bırak. Ölçüm not değildir. [C]
2. Sesi kapatıp izle: hikâye anlaşılıyor mu? Sonra telefon boyutunda izle. [C]
3. Her geçişin iki yanından üçer kareye bak: sıçrama, fazladan nesne, bozuk el ya da yazı var mı?
4. Karakterin simgeleri her planda doğru mu?
5. Renk etiketi bt709 olmalı. Denetimi bitmiş dosyada yap ve bulduğun sorunu düzeltip yeniden denetle. [C]

## 10. Hazır efektler (kodla, kredisiz)
Çalışan örnek: `binbirhikaye/videos/2026-12-24-son-yasa/intro2.py`. Kullanıcı bu efektleri beğendi ve uzun filmde de vurucu anlarda istedi (örnek yerleşim: aynı klasörde `cekim_plani.md`).

| Efekt | İşlev | Ne zaman |
|---|---|---|
| Parlayan kırmızı mercek, titreyerek yanma ve sönme | `mercek`, `titre` | açılış, simge, film adındaki harf |
| Çizimden gerçek görüntüye uzaklaşma | `kare` içinde 1. sahne, `iz` | simgeyi sahneye bağlama |
| Derinlikte asılı yazılar, kamera çekilince sayfaya dönüşme | `kur`, `kurallar`, `kamz` | "sayısız", "herkes", listeler |
| Üstü çizilip toza dönüşme | `toz`, `son_kural` | silinme, kayıp, ölüm |
| Tozun birleşip yazı olması | `film_adi`, `noktalar` | film adı, sonuç cümlesi |
| Kâğıtların kadrajı örtmesi | `kagit` | karanlıktan kalabalığa geçiş |
| Kodla üretilen ses: röle, uğultu, kalem çizgisi, nabız, pes darbe | `ses` | lisans derdi olmayan geçici ya da kalıcı ses |

- Kurulum: `apt-get update && apt-get install -y libegl1`, sonra `pip install numpy opencv-python-headless skia-python fonttools brotli`.
- Akış: `hazirla` → `kare 3,12.5` (deneme kareleri) → `video` → `ses` → `birlestir` → 9. bölümdeki denetim. 33 sn film 4 çekirdekte yaklaşık 80 sn'de işlenir.
- Skia katmanı düz alfa verir; renk bindirirken alfayla çarpılmazsa harfler tırtıklı olur (`ust`).
- Ağır çekimde kare yinelenmesin diye önce `minterpolate` ile ara kare üret.
- Klipler (`klip/*.mp4`) ve bitmiş videolar depoda **yoktur**, yalnızca kod ve metin saklanır.
