# RENK SERİSİ (kullanıcı, 2026-12-27)
> Kullanıcı: "Yeni videolarda çok tutulan renkler konusuna odaklanan senaryo ve başlıklar yap. Sıradaki gündemleri buna göre yorumla." ve "Ağırlık bu konuda olsun, videoları renklere bağla, hem kapak hem başlıklarda. Çünkü en çok beğenilen konumuz o."

**Neden:** 3 Aralık renkler Shorts'u 11.943 izlenme (kanalın 1.'si). 25 Aralık Renk Karıştırma ilk gününde 1.338 (uzun videolarda 2.). YouTube'da Türkçe renk videoları: 129M, 96M, 77M, 60M. Çoğu şarkıdır; bizde şarkı yok, renk olayın içinde öğretilir. (Ölçüm: 2026-12-26.)

## Kurallar
1. Haftalık program, gezegen sırası ve masal sırası DEĞİŞMEZ; her konu bir renk sorusuyla anlatılır. **Başlıkta ve kapakta renk görünür:** renk adı, "renk" sözü ya da kapakta 3-4 canlı renkli kahraman.
2. **Renk olayı çözer:** rengi bilen sorunu çözer. "Bu kırmızı, bu mavi" diye liste okunmaz.
3. **Tekrar yok:** renk temadır, olay ve kahraman her videoda başkadır. Başlıklar aynı kalıpla başlamaz ("Renkleri Öğreniyorum" ayda en çok 2 kez; gezegen dizisi dışında).
4. **Söylenen renk = ekrandaki renk**, tam o sözcükte. Renk adı söylenince nesne bir hareket yapar (zıplar, büyür, gelir). Videoda en çok 4 ana renk (gökkuşağı hariç).
5. Başlık kapakta olanı söyler; videoda olmayan renk ya da olay vaat edilmez. Güvenlik videosunda önce kural, renk onun işaretidir.
6. Dört sorunun en az ikisi renk sorusudur. Her videoda bir kez izleyene: "Senin üstünde bu renk var mı? Göster!"
7. Shorts: tek renk sorusu + sürpriz cevap.
8. Kapaklar hazır: `.claude/skills/pitisler-gorsel/ornekler/renk_<tarih>.json` (hepsi birlikte: `docs/ornekler/kapak_renk_haftasi.jpg`). `EP["thumbnail"]` olarak aynen al; kıyafeti `mevsim.py` seçer.
9. 18 Mart karşılaştırmasında renk başlıklı videoların 14. gün izlenmesine de bak; tutmuyorsa kullanıcıya söyle.

Yeni modeller (hazır): `@gokkusagi` ve `@gokkusagi0`…`@gokkusagi6` (dıştan içe ilk N renk geri gelmiş), `@karton_araba_kirmizi/_sari/_mavi/_yesil`; `@yuruyen_merdiven` kenar şeridi artık sarı.

---
# SENARYOLAR (28 Aralık - 6 Ocak; 29 ve 30 Aralık bölümleri 5 ve 6 Ocak'a geçti)
Repliklerin düzeni `episodes/2026-12-26/source.py` gibidir; kamera ve `do` hareketlerini bölüm yazarken ekle. **Kredi 30 Aralık'ta yenilendi:** yeni bölümler yine en az 6 dk, en çok 3.000 kredi (cuma 4.500). Metin kısaysa dolgu cümleyle değil, aynı olayın yeni sahnesiyle uzat.

## 28 Aralık pzt · Sebzeler ve Renkler 🥦 Uras Yeşili Neden Sevmiyor? | Pitişler
`arama="sebzeler ve renkler"` · kapak SEBZELER|VE RENKLER · mekân `mutfak` · `@uras3 @anne3 @brokoli @domates @sebze_havuc @patlican @tencere`
Sebzeler konuşur, yenirken gösterilmez: tencereye "havuza atlar gibi" girerler (`exit`), sonra yalnız `@tencere` görünür.

**1. Yeşil Olmaz!** (`ara="Çocuklar neden sebze yemek istemez?"`)
- anne: [warmly] Merhaba çocuklar! [excited] Bugün sebzelerle *renkleri* öğreneceğiz!
- anne: [curious] Mutfakta çorba pişecek. Ama Uras kollarını kavuşturmuş.
- uras: [sad] Ben *yeşil* yemem!
- anne: [gasps] Bunu duyan brokoli zıpladı! [sad] Beni neden sevmiyorsun? dedi brokoli.
- anne: [softly] Uras hiç yeşil sebze *denememişti* ki...

**2. Renkler Yardıma Koşuyor** (`ara="Hangi sebze hangi renktir?"`) (her sebze adıyla `enter`)
- anne: [playful] Arkadaşlar, bana yardım edin! dedi brokoli.
- anne: [excited] Tıp tıp tıp! *Kırmızı* domates yuvarlana yuvarlana geldi.
- anne: [happy] Hop hop hop! *Turuncu* havuç zıplaya zıplaya geldi.
- anne: [whispers] Peki bu kim? [excited] *Mor* patlıcan!
- anne: [curious] Kırmızı, turuncu, mor... Hangi renk *eksik*?
- uras: [curious] Yeşil mi?
- anne: [happy] Evet! Yeşil olmazsa takım tamamlanmaz! dedi domates.

**3. Renk Saklambacı** (`ara="Sebzelerle renkler nasıl öğrenilir?"`) (üçü `exit`, sırayla `enter`)
- anne: [mischievously] Sebzeler Uras'la bir oyun oynadı: saklambaç!
- anne: [curious] Kırmızı sebze, neredesin? [excited] Domates hop diye çıktı!
- anne: [curious] Turuncu sebze, neredesin? [playful] Havuç kıkırdayarak çıktı.
- anne: [whispers] Mor sebze, neredesin? [excited] İşte patlıcan!
- anne: [warmly] Senin üstünde bu renklerden biri var mı? *Göster!*

**4. Rengârenk Çorba** (`ara="Çocuğa brokoli nasıl sevdirilir?"`)
- anne: [happy] Şimdi çorba zamanı. Kırmızı domates tencereye *atladı!* (domates `exit`)
- anne: [playful] Turuncu havuç da atladı. Mor patlıcan da! (sırayla, iki ayrı `bekle`)
- anne: [sad] Brokoli kenarda tek başına kaldı.
- uras: [softly] Gel brokoli, sen de gel!
- anne: [excited] Brokoli sevinçle havalandı ve... *hop!* Tencereye girdi.
- anne: [curious] Uras bir kaşık aldı. Durdu, düşündü... (Uras `sad`→`idle`)
- uras: [excited] Mmm! Yeşil *çok güzelmiş!*
- anne: [warmly] Tadına bakmadan bilemeyiz. Bir kaşık *denemek* yeter.

**5. Dört soru:** Domates ne renk? (kırmızı/mavi) · Turuncu sebze hangisi? (patlıcan/havuç) · Brokoli ne renk? (yeşil/mor) · Yeni bir yemeği ne yaparız? (tadına bakarız/kaçarız)
**Shorts:** "Yeşil yemem!" → "Yeşil çok güzelmiş!" Başlık: *Uras Yeşil Yemem Dedi! 🥦 Sonra Ne Oldu? #shorts*

## 31 Aralık per 11:00 · Zencefilli Kurabiye Adam Masalı 🍪 Turuncu Tilki Geliyor!
`arama="zencefilli kurabiye adam masalı"` · kapak KURABİYE|ADAM · `winter` · `@kurabiye_adam @civciv @domuz @inek @tilki @kopru`
Masal aslına uygun kalır; onu kovalayan her hayvan **rengiyle** gelir ve sıra her seferinde baştan sayılır (birikmeli tekrar, çocuk eşlik eder):
1. Kahverengi kurabiye fırından atlar: "Koş koş, yakalayamazsın! Ben Kurabiye Adam'ım!" (`mutfak`)
2. Yolda *sarı* civciv, sonra *pembe* domuz, sonra *beyaz* inek peşine düşer. Her seferinde: "Arkasında kim var? Sarı civciv, pembe domuz…" (söylenen zıplar)
3. Dere kenarı. Çalıların arasında bir şey kıpırdar: *turuncu* bir kuyruk! Turuncu tilki tatlı tatlı konuşur: "Seni karşıya geçireyim."
4. En heyecanlı an: tilki ağzını açar. Kurabiye Adam atlar, köprüden kaçar (yenmez, ıslanmaz).
5. Sarı, pembe ve beyaz arkadaşları köprüde bekliyordur: "Biz seninle oynamak istiyorduk!" Tilki özür diler, birlikte kar topu oynarlar. Ders: herkesin tatlı sözüne hemen inanılmaz.

## 31 Aralık per 13:00 · Yılbaşı Ağacı Süsleme 🎄 Sırada Hangi Renk Var? | Pitişler
`arama="yılbaşı ağacı süsleme"` · kapak RENKLİ|YILBAŞI AĞACI · `home` · ayrıntı ve eşyalar: KONU_HAVUZU "31 ARALIK"
1. **Süs Kutusu:** kutudan *kırmızı*, *sarı*, *mavi* süs çıkar, renkler karışmıştır.
2. **Renk Sırası:** kırmızı, sarı, mavi, kırmızı, sarı… "Sırada hangi *renk* var?" (izleyen söyler, süs elde gelir)
3. **Uras Yanlış Taktı:** iki kırmızı yan yana gelir; Ada fark eder, birlikte düzeltirler. Üst dala Baba uzanır.
4. **Sarı Yıldız Nerede?** Ağacın tepesi boş. Sarı bir ışık… yıldız kutunun arkasındadır. Işığın fişini yalnız büyükler takar.
5. 10'dan geriye sayma, "Mutlu yıllar!" (süsler renk renk parlar). **Sorular:** Sırada hangi renk var? · Yıldız ne renk? · Işığın fişini kim takar? · Birden önce hangi sayı var?

## 1 Ocak cuma · Gökkuşağı Renkleri 🌈 Renkler Nereye Kayboldu? | Pitişler (en az 10 dk, 4.500 kredi)
`arama="gökkuşağı renkleri"` · kapak GÖKKUŞAĞI|RENKLERİ · `park@kis` · `EP["yaratici"]=True` · `@gokkusagi0` → `@gokkusagi1` … `@gokkusagi6` → `@gokkusagi` (önceki `exit`, yenisi aynı yerde `enter`, tam renk adında)
1. **Renksiz Gökkuşağı:** yağmur yağar, diner, güneş çıkar. Ama gökkuşağı bembeyaz! Ada: "Renkler nereye gitti?" Uras: "Bulalım!"
2. **Yedi renk, yedi küçük buluş.** Çocuklar aynı renkte bir şey bulup gösterince renk "hop" diye yerine döner. Her birinde olay başkadır, sıra DEĞİŞMEZ:
   *kırmızı* domates yuvarlanıp kaçar · *turuncu* havuç karda burun olmuştur, kardan adam ödünç verir · *sarı* civciv saklanmıştır · *yeşil* kurbağa zıplaya zıplaya gelir · *mavi* kutudan (`@kutu_mavi`) tıkırtı gelir, arkasından kedi çıkar (balon DEĞİL: 5 Ocak'ın konusu) · *lacivert* gece göğüdür: Baba "Gökyüzü gece ne renk olur?" der, sahne kısa süre `night` olur · *mor* Ada'nın kendi beresidir (en son ve en komik an: "Başında!")
3. Her buluştan sonra baştan sayılır: "Kırmızı, turuncu, sarı…" (birikmeli; söylenen kuşak o ana kadar gelmiş olur)
4. **Tamam!** Yedi renk parlar, herkes altında zıplar. Kısa bilgi: "Gökkuşağı, güneş ışığı yağmur damlalarından geçince görünür."
5. **Sen de yap:** pamuk ve renkli kâğıt şeritlerle gökkuşağı (makası büyükler kullanır). **Sorular:** En üstteki renk? · Turuncudan sonra hangi renk? · Mor nerede saklıydı? · Gökkuşağı ne zaman çıkar?

## 2 Ocak cmt · Yürüyen Merdiven 🛗 Sarı Çizgiye Basma! | Pitişler
`arama="yürüyen merdiven"` · kapak SARI ÇİZGİYE|BASMA! · `@yuruyen_merdiven` · listeye `dikkat`
1. Aile alışveriş merkezine gelir. Uras koşar. Anne: "*Dikkat!* Önce el ele."
2. **Sarı çizgi kuralı:** kenardaki *sarı* çizgi "buraya basma" der. Ayaklar ortada. Uras ayağını sarıya yaklaştırır, Anne durdurur, doğrusunu yapar.
3. Renk oyunu: merdiven boyunca sarı olan başka ne var? (ekranda gerçekten görünen sarılar)
4. Sonda dikkatle adım atılır; oturulmaz, ters yöne koşulmaz, bağcık bağlıdır. Tehlikede *kırmızı* durdurma düğmesine yalnız büyükler basar (düğme gösterilmeyecekse bu cümleyi yazma).
**Sorular:** Kenardaki çizgi ne renk? · Sarı çizgiye basar mıyız? · Kimin elini tutarız? · Merdivende koşulur mu?

## 4 Ocak pzt · Renkli Arabalar 🏎️ Hangi Renk Kazanacak? | Pitişler
`arama="renkli arabalar"` (ayrıca "renkli arabalar çizgi film") · kapak RENKLİ|ARABALAR · `@karton_araba` → boyanınca `@karton_araba_kirmizi/_sari/_mavi`
1. Baba karton kutulardan üç araba yapar (kesmeyi büyükler yapar), hepsi kahverengidir. "Hangisi kimin? Karıştı!" Çözüm: boyamak.
2. Boyama: Uras *kırmızı*, Ada *sarı*, Baba *mavi* (`@boya_…` kovaları; renk adıyla araba değişir).
3. Yarış: önce kırmızı, sonra mavi, sonra sarı önde; "Şimdi *hangi renk* önde?" (söylenen, ekranda gerçekten öndedir).
4. Sürpriz: sarı araba durur, tekerleği yamuktur. Kırmızı ile mavi geri döner, bitiş çizgisini **birlikte** geçerler.
**Sorular:** Ada'nın arabası ne renk? · Yarışı kim kazandı? (hep birlikte) · Kartonu kim keser? · Mavi araba kimin?

## 5 Ocak sal · Renkli Balonlar 🎈 Kırmızı Balon Nereye Uçtu? | Pitişler
`arama="renkli balonlar"` · kapak RENKLİ|BALONLAR · mekân `park@kis` · `@ada3 @uras3 @baba3 @balon_kirmizi @balon_sari @balon_mavi @balon_yesil @karga`

**1. Dört Balon** (`ara="Balonlarla renkler nasıl öğrenilir?"`)
- anne: [warmly] Merhaba çocuklar! [excited] Bugün *renkli* balonların peşinden koşacağız!
- anne: [happy] Baba dört balon getirdi. Kırmızı... sarı... mavi... ve *yeşil!* (her renk kendi sözcüğünde `enter`)
- ada: [excited] *Kırmızı* benim olsun!
- anne: [gasps] Tam o sırada bir rüzgâr esti. Vuuuu!
- anne: [shouting] *Hop!* [excited] Balonların hepsi uçtu!

**2. Renk Avı** (`ara="Renkli balonlar nereye uçar?"`)
- anne: [curious] Hangi balonu görüyorsun? [happy] Çiçeklerin yanında *sarı* balon! (`enter`)
- anne: [playful] Uras parmak ucunda yaklaştı ve sarı balonun ipini tuttu. (`tut`)
- anne: [excited] *Bir!* Bir balon bulduk.
- anne: [whispers] Şşş... Ağacın dibinde ne var? [excited] *Mavi* balon!
- ada: [excited] Mavi balonu ben tuttum!
- anne: [happy] *İki!* Peki yeşil balon nerede?
- anne: [curious] Yeşil çimlerin üstünde *yeşil* balon! Aynı renk, bulması zor. (balon baştan oradadır, yakın plan cümleyle)
- anne: [excited] Uras zıpladı, yakaladı. *Üç* balon!

**3. Kırmızı Balon Nerede?** (`ara="Kırmızı balon nereye uçtu?"`)
- anne: [sad] Bir balon eksik. Ada'nın *kırmızı* balonu.
- ada: [sad] Kırmızı balonum yok...
- anne: [whispers] O da ne? Yukarıdan bir ses geliyor... Gak gak!
- anne: [excited] Karga uçarak geldi. Gagasında *kırmızı* balon var! (balon `tut=karga`)
- anne: [playful] Bunu mu arıyordun? dedi karga.
- ada: [happy] Teşekkür ederim karga!
- anne: [warmly] Ada balonunu aldı. *Dört* balon tamam!

**4. Renk Sırası** (`ara="Kırmızı, sarı, mavi, yeşil nasıl ayırt edilir?"`)
- anne: [playful] Şimdi oyun! Rengini söylediğim balon *zıplasın.*
- anne: [excited] Sarı! ... Mavi! ... Yeşil! ... *Kırmızı!* (dört ayrı replik; yalnız söylenen balon zıplar)
- anne: [warmly] Senin üstünde kırmızı var mı? *Göster!*
- anne: [slowly] Dışarıda balonun ipini bileğimize *büyükler* bağlar. (Baba yanına gelir)

**Uzatma (yeni kredi dönemi: en az 6 dk, en çok 3.000 kredi; dolgu cümle değil, olay):**
- 2. bölümde sarı balon iki kez kaçar: Uras tam tutacakken rüzgâr eser, balon bankın arkasına saklanır, Uras ikinci seferde yakalar.
- Mavi balon ağacın dibinden havalanıp dala takılır: Ada yetişemez, Baba uzanıp alır (yüksek yere büyük uzanır).
- 3. bölümde kırmızıyı ararken üç kırmızı şey çıkar, hiçbiri balon değildir (katalogda gerçekten kırmızı olanlardan seç, domates kullanma); her birinde "Bu kırmızı ama balon değil!"
- 4. bölümden önce yeni sahne: balonlar iki iki karışır, çocuklar aynı rengi yan yana getirir.

**5. Dört soru:** Ada'nın balonu ne renkti? (kırmızı/sarı) · Karga hangi balonu getirdi? (mavi/kırmızı) · Çimenle aynı renk balon? (yeşil/sarı) · Kaç balon bulduk? (iki/dört)
**Shorts:** *Kırmızı Balonu Kim Buldu? 🎈 #shorts*

## 6 Ocak çar · Gezegenlerin Renkleri 🪐 Merkür Gri, Venüs Sarı! | Pitişler
`arama="gezegenlerin renkleri"` · kapak GEZEGENLERİN|RENKLERİ · `space` · `@gunes @merkur @venus` (dizi: Konuşan Gezegenler 1)
1. **Güneş Renkleri Çağırıyor:** Anne açar. Güneş: "Gezegenlerim, sıraya geçin! Herkes *rengini* söylesin!"
2. **Merkür:** Gri bir şey gelir. "Ben Merkür'üm! Güneş'e en yakın benim!" Üzgündür: "Ama ben yalnız *griyim*." En küçük ve en hızlı olduğunu gösterir, Güneş'in çevresinde vın diye döner. Venüs: "Gri de çok güzel bir renk!"
3. **Venüs:** "Ben Venüs'üm!" Açık *sarı* bulutlarını gösterir. "Bulutlarım beni yorgan gibi sarar, bu yüzden *en sıcak* benim." Gökyüzünde çok parlak görünür.
4. **Kim Hangi Renk?** Işık kısılır, yalnız sesle ipucu ("En hızlı benim, rengim gri"), sonra gezegen gelir. En sonda sıradaki dizi: "Haftaya *mavi* gezegen gelecek. Kim o?"
5. **Dört soru:** Merkür ne renk? · Venüs ne renk? · Güneş'e en yakın kim? · En sıcak kim?
Doğruluk: Venüs'ün rengi bulutlarından gelir (soluk sarı-beyaz). Emin olunmayan sayı yazma.
