# d3'ten alınan yerleşim, geçiş ve renk kuralları
Kaynak: github.com/d3/d3 (ISC). Kod kendi yazımımız; motorda `engine/efekt.js` içinde uygulanır.
| İhtiyaç | Kural | Motorda |
|---|---|---|
| Yürüme/sürüş | Yavaş başla, **sabit hızla** git, yavaş bitir; yoksa ayak kayar | `yol(k)` (her `to`/`toy`) |
| Kamera geçişi | Uzak kadraja giderken hafif açıl, sonra yaklaş (logaritmik yakınlaşma); düz çizgide kaydırma | `kamera(a, b, k)` |
| Üst üste binme | Çakışanı gevşeterek ayır, ilk gelenin yeri korunsun | `ayir()` (konuşma balonları) |
| Giriş / çıkış | Giriş yaylı ve taşmalı, çıkış kısa ve düz; değişen öğe yok olup yeniden doğmaz, yerinden yeni yerine gider | `yay(t)` |
| Kademelendirme | Aynı türden öğeler sırayla (60-100 ms) | render.js giriş sırası |
| Renk geçişi | Ara renkleri algısal uzayda (Lab/HCL) seç; RGB ortalaması grileşir | palet seçerken elle |
| Sayı ve büyüklük | Büyüklüğü **alanla** göster: 4 kat çok = 2 kat çap. Sayma nesneleri aynı boy ve eşit aralıkta | count/choice sahneleri |
| Kategori rengi | Bir kavram bölüm boyunca hep aynı renkte; en çok 6 renk | senaryo yazarken |
| Dağıtma | Yıldız, çiçek gibi öğeler tohumlu rastgele + en az mesafe; kümelenme ve kareden kareye titreme yok | arka.js, sahne.hpp |
| Yumuşak yol | Uçuş/zıplama yolu keskin köşesiz tek eğri (Catmull-Rom gibi) | ara nokta verirken |
