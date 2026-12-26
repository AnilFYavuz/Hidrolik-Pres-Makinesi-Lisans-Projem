# Gazi hidrolik atölye presi · mühendislik incelemesi

**Kapsam** — Kaynakta yazılı hedeflerin tutarlılık kontrolü. Aşağıdaki sayılar kitapçıktan ve bağıntılardan gelir. CAD ölçümleri ayrı doğrulama raporundadır. Bu çalışma kapasite belgesi, parça sipariş listesi ya da basınçlı sistem imalat talimatı olarak kullanılamaz.

## Yükün izlediği yol

Mil → iş parçası → tabla → pimler → dört lama → üst başlık → silindir. Bu zincirde tek bir parçanın dayanması sistemin kapasitesini göstermez. Kitapçığın 97. sayfasındaki 160 ton-kuvvet tasarım hedefidir. 101. sayfadaki yerçekimi yaklaşımıyla yük 1.568 kN'dur (1,568 MN).

| Konu | Kaynakta görülen | Rekonstrüksiyon kararı ve açık kontrol |
|---|---|---|
| Gövde | s.114 ve 117 farklı lama veriyor | Hesaptaki 165 × 30 tercih edildi. 2.150 mm sütun boyu kabul edildi. Güç ünitesi tepe kotu ayrıca ele alındı. |
| Açıklık | s.97 net 1.300, s.110 hesap 1.100 mm | Simetrik delik akslarında açıklık 1.300 + 165 = 1.465 mm olur. Maliyet listesindeki 1.500 mm kiriş bu durumda aks dışında uç başına yalnız 17,5 mm bırakır. Bu değer Ø42 deliğin yarıçapından küçük. Kiriş hedefi 1.800 mm'ye uzatıldı. |
| Kirişler | s.111 UNP 400 ve INP 380, s.117 NPU 200 | Hesap bölümü esas alındı. Aşağıdaki eğilme kontrolü nedeniyle profiller tarihsel geometri olarak korundu. |
| Pimler | s.111–113 ve s.117 adet, çap ve yük paylaşımında ayrışıyor | Altı alt bağlantı ve her dikmede üst emniyet bağlantısı esas alındı. Gerçekte eşit yük paylaşımı beklenemez. Pim eğilmesi, ezilme, net kesit, kenar yırtılması, tutucular ve tabla kaldırma yöntemi çözülmeli. |
| Basınçlı gövde | s.101 ince cidar yaklaşımı | Et / iç yarıçap = 28/112 = 0,25. Kalın cidar hesabı, uç etkileri, basınç çevrimi, kaynak, kılavuz ve sızdırmazlık kontrolleri gerekir. |
| Alt kapak | s.108 sekiz M10 | Yük yolunu ve mil tarafında oluşabilecek basıncı belirlemeden bu bağlantıyı onaylamak mümkün değil. Civata ön yükü, diş sıyırması ve kapak eğilmesi ayrıca hesaplanmalı. |

### Açıklık neden önemli?

Kitapçıktaki iki kirişe eşit dağılan merkezî yük ve basit mesnet varsayımıyla her bir kirişte M = 784.000 × 1.465 / 4 = 287,14 kN·m. İlk hesaptaki 215,6 kN·m değerinden %33,2 yüksek. Aynı 330 MPa akma sınırı ve 1,5 katsayı ile gerekli elastik kesit modülü yaklaşık 1.305 cm³. s.111'deki 1.020 ve 1.260 cm³ bunun altında kalıyor. Bu yüzden **160 ton çalışma kapasitesi doğrulanmadı**. Delikler, yerel burkulma ve eksantrik yük hesaba katılmadan bile, bu varsayımla iki kesit de yeniden boyutlandırılmalı. Daha büyük veya takviyeli kesit seçimi, gerçek mesnetler ve bağlantılarla birlikte yeniden analiz gerektirir.

Kesit dış hatları için [ArcelorMittal UPN tablosu, s.100](https://sections.arcelormittal.com/sections/repository/Sections/Sections_MB_ArcelorMittal_FR_EN_DE.pdf#page=100) ve [IPN tablosu, s.23](https://www.stad.fr/downloads/pdf/stad-technical-data-of-sections.pdf#page=23) incelendi. Basitleştirilmiş katı profilin geometrik özellikleri hadde tablosuyla birebir kabul edilmemeli.

## Hidrolik çevrim

[Temel hidrolik bağıntılar](https://apps.boschrexroth.com/products/compact-hydraulics/CH-Catalog/pdf/RE18306-02_gruppo%201_nlo.pdf#page=8) ve [rejeneratif devrelerin çalışma ilkesi](https://www.powermotiontech.com/technologies/other-technologies/article/21884332/book-2-chapter-17-regeneration-circuits) kullanıldı. Hesaplar sabit debili, ideal, kaçağı olmayan durum içindir.

- **Kuvvet.** Ø224 iç çapın piston alanı yaklaşık 39.408 mm². 400 bar ile teorik itme yaklaşık 1.576 kN. Sürtünme, dönüş basıncı ve basınç kaybı için çok az pay kalır. Ø280, gömlek dış çapıdır.
- **Debi.** s.97'de 15,56 L/dk, s.103'te 15,76 L/dk yazıyor. Tam strok ve 60 s hedefi ikinci değeri destekliyor. 15,76 L/dk ile normal iniş yaklaşık 6,67 mm/s ve dönüş 8,13 mm/s.
- **Hızlı yaklaşma.** Şekil 4.46'daki baypas rejeneratif çalışırsa Ø95 kol alanı üzerinden yaklaşık 37,1 mm/s elde edilir. Bu evrede etkin alan küçülür. Tam kuvvet için normal devreye geçiş gerekir. Silindir girişindeki birleşik debi yaklaşık 87,6 L/dk olur. Valf ve geçişler yalnız pompa debisine göre seçilemez.
- **Tahrik.** s.104'teki %85 verim varsayımıyla 400 × 15,76 / (600 × 0,85) ≈ 12,36 kW mil gücü gerekir. 11 kW ile aynı koşullarda en çok yaklaşık 14,0 L/dk hesaplanır. 11 kW etiketini kesin seçimden çıkardık. Üretici eğrisi ve görev çevrimiyle motor-pompa eşleştirmesi gerekli.
- **Hatlar.** s.105–106'daki 20 × 4 ve 14 × 2,5 boruların iç çapları 12 ve 9 mm. Hedeflenen 20,45 ve 10,55 mm iç çapları sağlamıyorlar. Baypas için bildirilen 324 bar değeri de olası 400 bar maruziyeti karşılamıyor. Boru, rakor ve valfler gerçek hat basınçları, darbeler, sıcaklık ve emiş kayıplarıyla tekrar seçilmeli.
- **Depo.** 350 × 350 × 400 mm hesabı geometrik 49 litre verir. Duvarlar, hava payı, asgari emiş seviyesi ve ısıl denge ayrıca değerlendirilir.

## Kullanım öncesinde açık kalanlar

[ISO 16092-3](https://www.iso.org/standard/63390.html) soğuk metal işleyen hidrolik preslere özgü güvenlik kapsamını, [ISO 4413](https://www.iso.org/standard/44781.html) hidrolik sistemlerin genel güvenlik çerçevesini tanımlar. Uygulamanın kapsamı kullanım amacına göre belirlenmeli. Tam standart uygunluk incelemesi yapılmadı.

Öncelikler istemsiz koç düşmesi ve sıkışma riskinin önlenmesi, tehlikeli bölgeye erişimin engellenmesi, basınç yükselmesi ve depolanmış enerjinin güvenli yönetimi, bakımda mekanik destek, acil duruş ve yeniden başlatma denetimi. Gövde, kaynaklar, temel bağlantısı ve stabilite uzman incelemesi gerektirir. Manuel kol ve manometrenin görünmesi bu işlevleri doğrulamaz.
