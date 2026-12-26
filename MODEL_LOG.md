# Model günlüğü · Gazi hidrolik presi

## R1 · gazi-pres-r1.sldasm

SolidWorks 2026 masaüstünde Python COM aracılığıyla oluşturuldu. Yerel dosyalar parcalar/ altında. MODEL_LOG ölçüleri bağımsız incelemeden önceki üretici kayıtlarıdır.

### Parametre bağlantıları

| Kimlik | Girdi grubu | Hedef (mm veya adet) |
|---|---|---|
| D1–D151 | 01-dikme, dağılım ve delik dizileri | 4 × 165 × 2150 × 30, x = ±732,5, z = ±180, açıklıklar 1300 ve 330. Delikler Ø42, y = 270 + 120i (i = 0…8) ve 1870 |
| D152–D162 | 03-upn-400 | 2 × 1800 × 400 × 110, gövde 14, başlık 18 |
| D163–D173 | 02-ipn-380 | 2 × 1800 × 380 × 149, gövde 13,7, başlık 20,5 |
| D174–D197 | 04-alt-pim ve 04-ust-pim | Ø42, iki yanda y = 630, 750, 870 ve 1870. Üstte yan başına ortak pim |
| D198–D203 | 05-kovan, 05-mil, 05-piston, 05-alt-flans, 05-koc, 03-pabuc | Ø280/224/95, x = z = 0, hareket hedefi 400 |

### Üretim ve sınırlar

Yeni boş bir dizine swbuild.py dosyasını kopyalayıp açık SolidWorks ile `python swbuild.py` çalıştırın. Betikteki part ve put satırları sırasıyla eskiz geometrisini, ekstrüzyonları ve montaj dönüşümlerini tanımlar. Uzunluklar mm, COM girdisi metre. Tekrar çalıştırmada var olan parçalar atlanır. Eskizler serbesttir. Konumlar sabittir. Doğrudan değişiklik yapılırsa eşleşen parçaların birlikte güncellenmesi gerekir.

Her ekstrüzyonda kapalı çokgenin yönlü alanının mutlak değerinden veya daire alanından boşluklar çıkarıldı. Alan ve boy çarpımı önceki katı hacmine eklenerek beklenen değer hesaplandı. GetBodies2 ve GetMassProperties ile sonuç denetlendi. GetExtremePoint ile her yerel eksen iki yönde sorgulandı. İlk dikme kaydı aynı sorguların etkileşimli çıktısından girildi. Montajda her örneğin Transform2 değeri hedefle karşılaştırıldı.

Kök radyüsleri, profil eğimleri, kolon kaynakları, dişler, silindir sızdırmazlığı ve hassas geçmeler temsil edilmedi. Görsel depo, pompa, motor, kapak cıvata başları, vana, basınç göstergesi, kısmi hatlar ve rakorlar gerçek bir akış devresi oluşturmaz. Pabuç ve ayak geometrisi yerleşim önerisidir. Önceki revizyon veya kapatılan bulgu yok.

### SolidWorks ara ölçümleri

Sonraki her özellik satırı önceki satırla birleşen parçanın bütününe aittir. Yerel sınırlar sırasıyla X, Y, Z minimum ve maksimumlarıdır.

| Parça | Özellik (katı ekstrüzyon) | Katı | Hacim (mm³) | Sınırlar (mm) |
|---|---|---|---|---|
| 01-dikme | Ayar-delikli-lama | 1 | 10226867.2919 | [-82.5, 82.5, 0, 2150, -15, 15] |
| 01-ayak | Ankraj-tabani | 1 | 6176907.0842 | [-125.0, 125.0, -500.0, 500.0, 0.0, 25.0] |
| 01-payanda | Ucgen-destek | 1 | 519840.0000 | [0.0, 224.0, 0.0, 220.0, -9.0, 9.0] |
| 01-travers | Kapali-profil | 1 | 4056000.0000 | [-33.0, 33.0, -55.0, 55.0, -650.0, 650.0] |
| 01-kusak | Yan-bag | 1 | 6806250.0000 | [-82.5, 82.5, -62.5, 62.5, -165.0, 165.0] |
| 02-ipn-380 | Pim-yatakli-govde | 1 | 8321778.8793 | [-900.0, 900.0, -169.5, 169.5, 67.65, 81.35] |
| 02-ipn-380 | Ust-baslik | 1 | 13819878.8793 | [-900.0, 900.0, -169.5, 190.0, 0.0, 149.0] |
| 02-ipn-380 | Alt-baslik | 1 | 19317978.8793 | [-900.0, 900.0, -190.0, 190.0, 0.0, 149.0] |
| 03-upn-400 | Pim-yatakli-govde | 1 | 9056422.8417 | [-900.0, 900.0, -182.0, 182.0, 0.0, 14.0] |
| 03-upn-400 | Ust-baslik | 1 | 12620422.8417 | [-900.0, 900.0, -182.0, 200.0, 0.0, 110.0] |
| 03-upn-400 | Alt-baslik | 1 | 16184422.8417 | [-900.0, 900.0, -200.0, 200.0, 0.0, 110.0] |
| 03-pabuc | Kose-kirikli-pabuc | 1 | 8377500.0000 | [-140.0, 140.0, -300.0, 300.0, 0.0, 50.0] |
| 04-alt-pim | Tabla-mili | 1 | 665012.3329 | [-21.0, 21.0, -21.0, 21.0, -240.0, 240.0] |
| 04-ust-pim | Baslik-mili | 1 | 845119.8397 | [-21.0, 21.0, -21.0, 21.0, -305.0, 305.0] |
| 04-ara-burc | Denge-burcu | 1 | 395941.0482 | [-48.0, 48.0, -48.0, 48.0, 0.0, 67.65] |
| 04-pul | Genis-pul | 1 | 27269.0242 | [-41.0, 41.0, -41.0, 41.0, 0.0, 7.0] |
| 04-tutucu | Alti-kose | 1 | 35594.5423 | [-34.0, 34.0, -29.44486, 29.44486, 0.0, 22.0] |
| 05-kopru | Hidrolik-konsol | 1 | 32108991.3596 | [-645.0, 645.0, -335.0, 335.0, 0.0, 40.0] |
| 05-kovan | Silindir-gomlegi | 1 | 11083538.8819 | [-140.0, 140.0, -140.0, 140.0, 0.0, 500.0] |
| 05-ust-kapak | Kapak | 1 | 4618612.4397 | [-165.0, 165.0, -165.0, 165.0, 0.0, 54.0] |
| 05-ust-kapak | Tepe | 1 | 5733368.8937 | [-165.0, 165.0, -165.0, 165.0, 0.0, 76.0] |
| 05-destek | Koc-mesnedi | 1 | 10790239.1995 | [-207.0, 207.0, -335.0, 335.0, 0.0, 50.0] |
| 05-alt-flans | Flans | 1 | 4520005.7003 | [-170.0, 170.0, -170.0, 170.0, 0.0, 54.0] |
| 05-alt-flans | Kilavuz | 1 | 5066067.9105 | [-170.0, 170.0, -170.0, 170.0, -28.0, 54.0] |
| 05-piston | Piston-basi | 1 | 2285672.0183 | [-112.0, 112.0, -112.0, 112.0, 0.0, 58.0] |
| 05-mil | Krom-mil | 1 | 4111166.6863 | [-47.5, 47.5, -47.5, 47.5, 0.0, 580.0] |
| 05-koc | Baski-pabucu | 1 | 489937.6575 | [-76.0, 76.0, -76.0, 76.0, 0.0, 27.0] |
| 05-koc | Bilezik | 1 | 670893.3944 | [-76.0, 76.0, -76.0, 76.0, 0.0, 43.0] |
| 05-kapak-civatasi | Siluet-M10 | 1 | 1818.6533 | [-10.0, 10.0, -8.66025, 8.66025, 0.0, 7.0] |
| 05-kapak-civatasi | Rondela | 1 | 3175.8214 | [-12.0, 12.0, -12.0, 12.0, 0.0, 10.0] |
| 06-depo | Yag-deposu | 1 | 48680000.0000 | [-175.0, 175.0, -175.0, 175.0, 0.0, 400.0] |
| 06-kapak | Kapama-plakasi | 1 | 1598700.0000 | [-182.5, 182.5, -182.5, 182.5, 0.0, 12.0] |
| 06-nefeslik | Doldurma-bogazi | 1 | 61575.2160 | [-28.0, 28.0, -28.0, 28.0, 0.0, 25.0] |
| 06-nefeslik | Tapa | 1 | 206795.3364 | [-43.0, 43.0, -43.0, 43.0, 0.0, 50.0] |
| 06-gosterge | Seviye-govde | 1 | 165600.0000 | [-22.5, 22.5, -115.0, 115.0, 0.0, 16.0] |
| 06-yag | Seviye-cami | 1 | 18690.0000 | [-10.5, 10.5, -89.0, 89.0, 0.0, 5.0] |
| 07-pompa | Taban-flansi | 1 | 2077673.4519 | [-166.0, 166.0, -166.0, 166.0, 0.0, 24.0] |
| 07-pompa | Radyal-pompa | 1 | 8504840.6824 | [-166.0, 166.0, -166.0, 166.0, 0.0, 134.0] |
| 07-pompa | Kaplin | 1 | 9722641.3754 | [-166.0, 166.0, -166.0, 166.0, 0.0, 172.0] |
| 07-pompa | Motor-flansi | 1 | 11371600.5274 | [-166.0, 166.0, -166.0, 166.0, 0.0, 192.0] |
| 07-motor | Alt-yatak | 1 | 1914511.6958 | [-138.0, 138.0, -138.0, 138.0, 0.0, 32.0] |
| 07-motor | Sogutma-kanatlari | 1 | 16461025.6133 | [-143.91979, 143.91979, -143.91979, 143.91979, 0.0, 304.0] |
| 07-motor | Ust-yatak | 1 | 17872565.1837 | [-143.91979, 143.91979, -143.91979, 143.91979, 0.0, 331.0] |
| 07-fan | Fan-muhafazasi | 1 | 4095223.1036 | [-145.0, 145.0, -145.0, 145.0, 0.0, 62.0] |
| 07-fan | Izgara | 1 | 4671925.2670 | [-145.0, 145.0, -145.0, 145.0, 0.0, 77.0] |
| 07-klemens | Klemens-kutusu | 1 | 1614600.0000 | [-69.0, 69.0, -65.0, 65.0, 0.0, 90.0] |
| 07-klemens | Kapak | 1 | 1833115.0000 | [-72.5, 72.5, -68.5, 68.5, 0.0, 101.0] |
| 08-manometre | Gosterge-ayagi | 1 | 612962.4258 | [-58.0, 58.0, -58.0, 58.0, 0.0, 58.0] |
| 08-manometre | Cerceve | 1 | 1895486.2107 | [-108.0, 108.0, -108.0, 108.0, 0.0, 93.0] |
| 08-kadran | Skala | 1 | 173717.5074 | [-96.0, 96.0, -96.0, 96.0, 0.0, 6.0] |
| 08-ibre | Basinç-ibresi | 1 | 3612.5000 | [-49.0, 10.0, -11.0, 53.0, 0.0, 5.0] |
| 08-cizgi | Taksimat | 1 | 168.0000 | [-2.0, 2.0, -7.0, 7.0, 0.0, 3.0] |
| 08-valf | Kumanda-blogu | 1 | 1693440.0000 | [-63.0, 63.0, -70.0, 70.0, 0.0, 96.0] |
| 08-valf | Mafsal | 1 | 1874075.2944 | [-63.0, 63.0, -70.0, 70.0, 0.0, 138.0] |
| 08-kol | Yonetim-kolu | 1 | 86982.0000 | [-15.0, 206.0, -132.0, 12.0, 0.0, 14.0] |
| 08-tutamak | Polimer-kavrama | 1 | 136480.0000 | [162.0, 233.0, -163.0, -79.0, 0.0, 32.0] |
| 09-dirsek | Dirsek | 1 | 46656.0000 | [-18.0, 18.0, -18.0, 18.0, -18.0, 18.0] |
| 09-depo-agzi | Hat | 1 | 22782.8299 | [-14.0, 14.0, -14.0, 14.0, 0.0, 37.0] |
| 09-emis | Hat | 1 | 457503.8550 | [-14.0, 14.0, -14.0, 14.0, 0.0, 743.0] |
| 09-basinc | Hat | 1 | 153953.7480 | [-11.0, 11.0, -11.0, 11.0, 0.0, 405.0] |
| 09-rakor | Boru | 1 | 47967.7282 | [-14.0, 14.0, -14.0, 14.0, 0.0, 77.90103] |
| 09-silindir | Hat | 1 | 73745.7460 | [-11.0, 11.0, -11.0, 11.0, 0.0, 194.0] |
| 09-kapak | Hat | 1 | 6842.3888 | [-11.0, 11.0, -11.0, 11.0, 0.0, 18.0] |

Montajda 45 çeşit ve 130 bileşen okundu. Bunların 130 adedi sabit.
Montajın son renk ayarı için colors.py ve ön görünümü için preview.py çalıştırıldı, ardından Save3 ile kaydedildi.
