# Kaynaklar ve lisanslar
| Kaynak | Commit | Lisans | Bizde ne var |
|---|---|---|---|
| github.com/petergpt/cpp-3d-styles (#595 çekirdeği) | 21d98c164488e72c8a36d21b4824247d39ea9118 | MIT | `motor3d/atelier,studio,nib,lens.hpp` aynen; modeller ve sahneler bizim |
| github.com/megh-bari/pattern-craft | 1550af7903f50b4f19a1b44786f27ca01f3ef6ab | MIT | gökyüzü ve soyut desen reçeteleri `engine/arka.js` içinde uyarlandı |
| github.com/Leonxlnx/taste-skill | bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb | MIT | tasarım ilkeleri `kurallar/tasarim.md` içinde kendi sözlerimizle |
| github.com/magicuidesign/magicui | 2f118c5fadef63415e3b4e868b025ce193ec91b1 | MIT | hareket fikirleri (parıltı, halka, konfeti); kod kendi yazımımız |
| github.com/DavidHDev/react-bits | eb662562d78650b5515a3101fc6ad55164a9f48c | MIT + Commons Clause | yalnız genel hareket ilkeleri; **kod kopyalanmadı**. Bileşenler tek başına, paket ya da uyarlama olarak dağıtılamaz |
| github.com/d3/d3 | 04628441044a8259892ea722146872eb7c58a41e | ISC | geçiş, kamera ve yerleşim fikirleri; kod kendi yazımımız |

cpp-3d-styles lisans metni: `motor3d/LICENSE-cpp-3d-styles`.

## pattern-craft

```
MIT License

Copyright (c) 2025 Megh Bari

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights  
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell  
copies of the Software, and to permit persons to whom the Software is  
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all  
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR  
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,  
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE  
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER  
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,  
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE  
SOFTWARE.

```

## taste-skill

```
MIT License

Copyright (c) 2026 Leonxlnx

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

## magicui

```
MIT License

Copyright (c) Magic UI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

## d3

```
Copyright 2010-2026 Mike Bostock

Permission to use, copy, modify, and/or distribute this software for any purpose
with or without fee is hereby granted, provided that the above copyright notice
and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS
OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER
TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF
THIS SOFTWARE.

```

## CadQuery
Apache License 2.0, https://github.com/CadQuery/cadquery. Yalnız model üretirken araç olarak kurulur; kodu depoda yoktur. `motor3d/cad/` altındaki tasarımlar ve ağlar kendi yazımımızdır.

## onetake (KULLANILMIYOR)
https://github.com/feitangyuan/onetake, PolyForm Noncommercial 1.0.0: ticari kullanım ücretli lisans ister. Kodu, metni ve dosyaları bu depoya **alınmadı ve alınmaz**. Kamera yöntemi (`engine/yonetmen.js`, `kurallar/sinema.md`) genel sinema bilgisiyle kendi yazımımızdır.

## three.js
MIT, Copyright © 2010-2026 three.js authors, https://github.com/mrdoob/three.js (a0a285b3b91347fdfaa67202634224a6a30da5ab). Alınan fikirler: yüzeye serpme (MeshSurfaceSampler), dalgalı su (Water), merkezden yayılan ışık demeti (radialBlur), eşikli çok katmanlı parlama (UnrealBloom), ana harekete eklenen ikinci katman (additive animation). Kod `motor3d/canli.hpp` ve `engine/yonetmen.js` içinde kendi yazımımızdır; kütüphane depoda yoktur ve çalışırken gerekmez.
