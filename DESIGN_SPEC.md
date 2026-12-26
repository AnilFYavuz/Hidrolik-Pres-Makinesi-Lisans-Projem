# Gazi hidrolik presi · SolidWorks · r1

26.12.2026 · spec-writer · REQUEST.md · RE_INTAKE.md · PARAM_TABLE.md

## Amaç ve dayanak

Kitapçıktaki atölye presi için sabit konumda, düzenlenebilir yerel parçalardan oluşan görsel montaj. SolidWorks masaüstü açık tutulur. Tasarım kararlarının dayanağı s.97–98 ve hesap bölümüdür. s.117 maliyet listesindeki daha küçük kesitler kullanılmaz. Kaynak sütununda P ile başlayan numaralar PARAM_TABLE.md içindeki aynı numaralı D satırına, K ise bu revizyonda seçilen yerleşime karşılık gelir. Ölçeksiz şemadan ölçü okunmadı.

## Gereksinimler

| id | gereksinim | nasıl kontrol edilir | kaynak |
|---|---|---|---|
| R1 | Görünür SolidWorks oturumunda yerel montaj ve bileşenleri oluştur. | Montaj referanslarını, yeniden oluşturmayı, açık oturumu ve V0–V5 değerlerini kontrol et. Tüm montajın gerçek katı adedini ve toplam hacmini ayrıca ölçüp bildir. | REQUEST.md |
| R2 | Dört delikli lama, iki ayak, taban bağlantısı ve takviyeler, üstte iki I ve altta iki U profil, ayarlanabilir pimli tabla, tutucular ve çalışma pabuçları bulunmalı. | D tablosu, ön ve yan görünüş, delik ve pim eksenlerinin kesitte karşılaştırılması. Üst kirişte ara burç kullan. | s.98, 110–114, K |
| R3 | Merkezde aşağı çalışan silindir, piston, mil, flanşlar, sağ üst motor, pompa temsili, sol üst depo, önde manometre ve manuel kol bulunmalı. | D tablosu, eksen kesiti ve önü açık izometrik karşılaştırma. Kapalı boyu, tabla üst kotunu ve koçun aşağı hareketine kalan mesafeyi raporla. | s.97–104, K |
| R4 | Kaynak uyumunu bağımsız değerlendir. | RE_INTAKE.md son bölümündeki dört kontrolü oradaki hassasiyetle uygula. s.115 iki kesit hesabı, s.117 görsel unsurları ve s.103 debi farkını DEVIATION raporuna yaz. | RE_INTAKE.md |
| R5 | GitHub örneklerindeki gibi grupları ayırt edilebilir tut, araştırmada görülen eksikleri belgele. | Bileşen adlarına, şekil ile farklara ve varsayımlara bak. Araştırma ve sunum notlarını koordinatör tamamlar. Blender ve yayın sonraki aşamadır. | REQUEST.md |

## Eksenler ve yerleşim

X sağa, Y yukarı, Z öne. Orijin koç ekseninin ayak üst düzlemiyle kesişimidir. RE_INTAKE referansından SolidWorks koordinatına dönüşüm (X,Z−25,−Y). COM uzunlukları metre üzerinden 1000 ile çarpılır. Ön çift Z pozitif. Ayak altı Y=−25. Üst pim kotu dikme tabanına göre alınır, zeminle farkı ayrıca belirtilir. Dikmelerde ve kirişlerde ilk ve son yüz aralıkları ana eksenlere paraleldir. Delikler tam geçişlidir. Pimlerle delikler nominal eş eksenlidir. İki yanda üçer alt pim, üstte her dikme için bir bağlantı öngörülür. Üstte aynı eksendeki iki bağlantı ortak pimle de temsil edilebilir.

## Boyutlar

Tüm değerler hedeflerdir. Aynı nominalin sayısal eşleşmesi için mm karşılaştırması üç ondalık basamakta yapılır. Tablo karşılaştırıcısı yuvarlamadan çalıştığı için son basamağın yarısı yazılmıştır. Hacimde aynı kural tam mm³ için geçerlidir. Bunlar imalat toleransı tanımlamaz. Adetler kesin eşleşir.

| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |
|---|---|---|---|---|---|---|---|
| D1 | Dikme sayısı | 4 | 0 | adet | Dikme örneklerini say | columns | P01 |
| D2 | İç açıklık X | 1300 | ±0.0005 | mm | Karşılıklı iç yüzler | clear_x | P02 |
| D3 | İç açıklık Z | 330 | ±0.0005 | mm | Karşılıklı iç yüzler | clear_z | P03 |
| D4 | Dikme 1 dx | 165 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_dx | P05 |
| D5 | Dikme 1 dy | 2150 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_dy | P04 |
| D6 | Dikme 1 dz | 30 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_dz | P05 |
| D7 | Dikme 1 cx | -732.5 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_cx | P02+K |
| D8 | Dikme 1 cz | 180 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_cz | P03+K |
| D9 | Dikme 1 ymin | 0 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_1_ymin | K |
| D10 | Dikme 1 count | 10 | 0 | adet | Geçiş deliklerini say | col_1_count | K |
| D11 | Dikme 1 delik 1 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_1_dia | P08+K |
| D12 | Dikme 1 delik 1 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_1_x | P08+K |
| D13 | Dikme 1 delik 1 y | 270 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_1_y | P08+K |
| D14 | Dikme 1 delik 2 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_2_dia | P08+K |
| D15 | Dikme 1 delik 2 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_2_x | P08+K |
| D16 | Dikme 1 delik 2 y | 390 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_2_y | P08+K |
| D17 | Dikme 1 delik 3 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_3_dia | P08+K |
| D18 | Dikme 1 delik 3 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_3_x | P08+K |
| D19 | Dikme 1 delik 3 y | 510 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_3_y | P08+K |
| D20 | Dikme 1 delik 4 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_4_dia | P08+K |
| D21 | Dikme 1 delik 4 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_4_x | P08+K |
| D22 | Dikme 1 delik 4 y | 630 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_4_y | P08+K |
| D23 | Dikme 1 delik 5 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_5_dia | P08+K |
| D24 | Dikme 1 delik 5 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_5_x | P08+K |
| D25 | Dikme 1 delik 5 y | 750 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_5_y | P08+K |
| D26 | Dikme 1 delik 6 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_6_dia | P08+K |
| D27 | Dikme 1 delik 6 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_6_x | P08+K |
| D28 | Dikme 1 delik 6 y | 870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_6_y | P08+K |
| D29 | Dikme 1 delik 7 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_7_dia | P08+K |
| D30 | Dikme 1 delik 7 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_7_x | P08+K |
| D31 | Dikme 1 delik 7 y | 990 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_7_y | P08+K |
| D32 | Dikme 1 delik 8 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_8_dia | P08+K |
| D33 | Dikme 1 delik 8 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_8_x | P08+K |
| D34 | Dikme 1 delik 8 y | 1110 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_8_y | P08+K |
| D35 | Dikme 1 delik 9 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_9_dia | P08+K |
| D36 | Dikme 1 delik 9 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_9_x | P08+K |
| D37 | Dikme 1 delik 9 y | 1230 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_9_y | P08+K |
| D38 | Dikme 1 delik 10 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_10_dia | P09+K |
| D39 | Dikme 1 delik 10 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_10_x | P09+K |
| D40 | Dikme 1 delik 10 y | 1870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_1_hole_10_y | P09+K |
| D41 | Dikme 2 dx | 165 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_dx | P05 |
| D42 | Dikme 2 dy | 2150 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_dy | P04 |
| D43 | Dikme 2 dz | 30 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_dz | P05 |
| D44 | Dikme 2 cx | 732.5 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_cx | P02+K |
| D45 | Dikme 2 cz | 180 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_cz | P03+K |
| D46 | Dikme 2 ymin | 0 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_2_ymin | K |
| D47 | Dikme 2 count | 10 | 0 | adet | Geçiş deliklerini say | col_2_count | K |
| D48 | Dikme 2 delik 1 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_1_dia | P08+K |
| D49 | Dikme 2 delik 1 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_1_x | P08+K |
| D50 | Dikme 2 delik 1 y | 270 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_1_y | P08+K |
| D51 | Dikme 2 delik 2 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_2_dia | P08+K |
| D52 | Dikme 2 delik 2 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_2_x | P08+K |
| D53 | Dikme 2 delik 2 y | 390 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_2_y | P08+K |
| D54 | Dikme 2 delik 3 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_3_dia | P08+K |
| D55 | Dikme 2 delik 3 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_3_x | P08+K |
| D56 | Dikme 2 delik 3 y | 510 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_3_y | P08+K |
| D57 | Dikme 2 delik 4 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_4_dia | P08+K |
| D58 | Dikme 2 delik 4 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_4_x | P08+K |
| D59 | Dikme 2 delik 4 y | 630 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_4_y | P08+K |
| D60 | Dikme 2 delik 5 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_5_dia | P08+K |
| D61 | Dikme 2 delik 5 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_5_x | P08+K |
| D62 | Dikme 2 delik 5 y | 750 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_5_y | P08+K |
| D63 | Dikme 2 delik 6 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_6_dia | P08+K |
| D64 | Dikme 2 delik 6 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_6_x | P08+K |
| D65 | Dikme 2 delik 6 y | 870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_6_y | P08+K |
| D66 | Dikme 2 delik 7 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_7_dia | P08+K |
| D67 | Dikme 2 delik 7 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_7_x | P08+K |
| D68 | Dikme 2 delik 7 y | 990 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_7_y | P08+K |
| D69 | Dikme 2 delik 8 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_8_dia | P08+K |
| D70 | Dikme 2 delik 8 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_8_x | P08+K |
| D71 | Dikme 2 delik 8 y | 1110 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_8_y | P08+K |
| D72 | Dikme 2 delik 9 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_9_dia | P08+K |
| D73 | Dikme 2 delik 9 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_9_x | P08+K |
| D74 | Dikme 2 delik 9 y | 1230 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_9_y | P08+K |
| D75 | Dikme 2 delik 10 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_10_dia | P09+K |
| D76 | Dikme 2 delik 10 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_10_x | P09+K |
| D77 | Dikme 2 delik 10 y | 1870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_2_hole_10_y | P09+K |
| D78 | Dikme 3 dx | 165 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_dx | P05 |
| D79 | Dikme 3 dy | 2150 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_dy | P04 |
| D80 | Dikme 3 dz | 30 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_dz | P05 |
| D81 | Dikme 3 cx | -732.5 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_cx | P02+K |
| D82 | Dikme 3 cz | -180 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_cz | P03+K |
| D83 | Dikme 3 ymin | 0 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_3_ymin | K |
| D84 | Dikme 3 count | 10 | 0 | adet | Geçiş deliklerini say | col_3_count | K |
| D85 | Dikme 3 delik 1 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_1_dia | P08+K |
| D86 | Dikme 3 delik 1 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_1_x | P08+K |
| D87 | Dikme 3 delik 1 y | 270 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_1_y | P08+K |
| D88 | Dikme 3 delik 2 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_2_dia | P08+K |
| D89 | Dikme 3 delik 2 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_2_x | P08+K |
| D90 | Dikme 3 delik 2 y | 390 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_2_y | P08+K |
| D91 | Dikme 3 delik 3 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_3_dia | P08+K |
| D92 | Dikme 3 delik 3 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_3_x | P08+K |
| D93 | Dikme 3 delik 3 y | 510 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_3_y | P08+K |
| D94 | Dikme 3 delik 4 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_4_dia | P08+K |
| D95 | Dikme 3 delik 4 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_4_x | P08+K |
| D96 | Dikme 3 delik 4 y | 630 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_4_y | P08+K |
| D97 | Dikme 3 delik 5 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_5_dia | P08+K |
| D98 | Dikme 3 delik 5 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_5_x | P08+K |
| D99 | Dikme 3 delik 5 y | 750 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_5_y | P08+K |
| D100 | Dikme 3 delik 6 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_6_dia | P08+K |
| D101 | Dikme 3 delik 6 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_6_x | P08+K |
| D102 | Dikme 3 delik 6 y | 870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_6_y | P08+K |
| D103 | Dikme 3 delik 7 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_7_dia | P08+K |
| D104 | Dikme 3 delik 7 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_7_x | P08+K |
| D105 | Dikme 3 delik 7 y | 990 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_7_y | P08+K |
| D106 | Dikme 3 delik 8 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_8_dia | P08+K |
| D107 | Dikme 3 delik 8 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_8_x | P08+K |
| D108 | Dikme 3 delik 8 y | 1110 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_8_y | P08+K |
| D109 | Dikme 3 delik 9 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_9_dia | P08+K |
| D110 | Dikme 3 delik 9 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_9_x | P08+K |
| D111 | Dikme 3 delik 9 y | 1230 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_9_y | P08+K |
| D112 | Dikme 3 delik 10 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_10_dia | P09+K |
| D113 | Dikme 3 delik 10 x | -732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_10_x | P09+K |
| D114 | Dikme 3 delik 10 y | 1870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_3_hole_10_y | P09+K |
| D115 | Dikme 4 dx | 165 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_dx | P05 |
| D116 | Dikme 4 dy | 2150 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_dy | P04 |
| D117 | Dikme 4 dz | 30 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_dz | P05 |
| D118 | Dikme 4 cx | 732.5 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_cx | P02+K |
| D119 | Dikme 4 cz | -180 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_cz | P03+K |
| D120 | Dikme 4 ymin | 0 | ±0.0005 | mm | Uç yüzlerden boy d, orta c veya alt sınır | col_4_ymin | K |
| D121 | Dikme 4 count | 10 | 0 | adet | Geçiş deliklerini say | col_4_count | K |
| D122 | Dikme 4 delik 1 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_1_dia | P08+K |
| D123 | Dikme 4 delik 1 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_1_x | P08+K |
| D124 | Dikme 4 delik 1 y | 270 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_1_y | P08+K |
| D125 | Dikme 4 delik 2 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_2_dia | P08+K |
| D126 | Dikme 4 delik 2 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_2_x | P08+K |
| D127 | Dikme 4 delik 2 y | 390 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_2_y | P08+K |
| D128 | Dikme 4 delik 3 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_3_dia | P08+K |
| D129 | Dikme 4 delik 3 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_3_x | P08+K |
| D130 | Dikme 4 delik 3 y | 510 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_3_y | P08+K |
| D131 | Dikme 4 delik 4 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_4_dia | P08+K |
| D132 | Dikme 4 delik 4 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_4_x | P08+K |
| D133 | Dikme 4 delik 4 y | 630 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_4_y | P08+K |
| D134 | Dikme 4 delik 5 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_5_dia | P08+K |
| D135 | Dikme 4 delik 5 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_5_x | P08+K |
| D136 | Dikme 4 delik 5 y | 750 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_5_y | P08+K |
| D137 | Dikme 4 delik 6 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_6_dia | P08+K |
| D138 | Dikme 4 delik 6 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_6_x | P08+K |
| D139 | Dikme 4 delik 6 y | 870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_6_y | P08+K |
| D140 | Dikme 4 delik 7 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_7_dia | P08+K |
| D141 | Dikme 4 delik 7 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_7_x | P08+K |
| D142 | Dikme 4 delik 7 y | 990 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_7_y | P08+K |
| D143 | Dikme 4 delik 8 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_8_dia | P08+K |
| D144 | Dikme 4 delik 8 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_8_x | P08+K |
| D145 | Dikme 4 delik 8 y | 1110 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_8_y | P08+K |
| D146 | Dikme 4 delik 9 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_9_dia | P08+K |
| D147 | Dikme 4 delik 9 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_9_x | P08+K |
| D148 | Dikme 4 delik 9 y | 1230 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_9_y | P08+K |
| D149 | Dikme 4 delik 10 dia | 42 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_10_dia | P09+K |
| D150 | Dikme 4 delik 10 x | 732.5 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_10_x | P09+K |
| D151 | Dikme 4 delik 10 y | 1870 | ±0.0005 | mm | Z eksenli iç silindirden çap veya eksen koordinatı | col_4_hole_10_y | P09+K |
| D152 | upn sayısı | 2 | 0 | adet | Profil örneklerini say | upn_count | P06+K |
| D153 | upn front length | 1800 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_front_length | P06+K |
| D154 | upn front height | 400 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_front_height | P06+K |
| D155 | upn front width | 110 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_front_width | P06+K |
| D156 | upn front web | 14 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_front_web | P06+K |
| D157 | upn front flange | 18 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_front_flange | P06+K |
| D158 | upn rear length | 1800 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_rear_length | P06+K |
| D159 | upn rear height | 400 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_rear_height | P06+K |
| D160 | upn rear width | 110 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_rear_width | P06+K |
| D161 | upn rear web | 14 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_rear_web | P06+K |
| D162 | upn rear flange | 18 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | upn_rear_flange | P06+K |
| D163 | ipn sayısı | 2 | 0 | adet | Profil örneklerini say | ipn_count | P07+K |
| D164 | ipn front length | 1800 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_front_length | P07+K |
| D165 | ipn front height | 380 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_front_height | P07+K |
| D166 | ipn front width | 149 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_front_width | P07+K |
| D167 | ipn front web | 13.7 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_front_web | P07+K |
| D168 | ipn front flange | 20.5 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_front_flange | P07+K |
| D169 | ipn rear length | 1800 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_rear_length | P07+K |
| D170 | ipn rear height | 380 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_rear_height | P07+K |
| D171 | ipn rear width | 149 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_rear_width | P07+K |
| D172 | ipn rear web | 13.7 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_rear_web | P07+K |
| D173 | ipn rear flange | 20.5 | ±0.0005 | mm | Düz profil yüzleri arasında eksenel mesafe | ipn_rear_flange | P07+K |
| D174 | Pim left sıra 1 x | -732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_1_x | P08+K |
| D175 | Pim left sıra 1 y | 630 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_1_y | P08+K |
| D176 | Pim left sıra 1 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_1_dia | P08+K |
| D177 | Pim left sıra 2 x | -732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_2_x | P08+K |
| D178 | Pim left sıra 2 y | 750 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_2_y | P08+K |
| D179 | Pim left sıra 2 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_2_dia | P08+K |
| D180 | Pim left sıra 3 x | -732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_3_x | P08+K |
| D181 | Pim left sıra 3 y | 870 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_3_y | P08+K |
| D182 | Pim left sıra 3 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_3_dia | P08+K |
| D183 | Pim left sıra 4 x | -732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_4_x | P09+K |
| D184 | Pim left sıra 4 y | 1870 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_4_y | P09+K |
| D185 | Pim left sıra 4 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_left_4_dia | P09+K |
| D186 | Pim right sıra 1 x | 732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_1_x | P08+K |
| D187 | Pim right sıra 1 y | 630 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_1_y | P08+K |
| D188 | Pim right sıra 1 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_1_dia | P08+K |
| D189 | Pim right sıra 2 x | 732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_2_x | P08+K |
| D190 | Pim right sıra 2 y | 750 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_2_y | P08+K |
| D191 | Pim right sıra 2 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_2_dia | P08+K |
| D192 | Pim right sıra 3 x | 732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_3_x | P08+K |
| D193 | Pim right sıra 3 y | 870 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_3_y | P08+K |
| D194 | Pim right sıra 3 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_3_dia | P08+K |
| D195 | Pim right sıra 4 x | 732.5 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_4_x | P09+K |
| D196 | Pim right sıra 4 y | 1870 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_4_y | P09+K |
| D197 | Pim right sıra 4 dia | 42 | ±0.0005 | mm | Mil silindir çapı veya ekseni, ortak eksendeki tüm başları denetle | pin_right_4_dia | P09+K |
| D198 | Koç barrel_od | 280 | ±0.0005 | mm | Silindirik yüz çapı veya ortak eksen koordinatı | barrel_od | P11 |
| D199 | Koç barrel_id | 224 | ±0.0005 | mm | Silindirik yüz çapı veya ortak eksen koordinatı | barrel_id | P11 |
| D200 | Koç rod_od | 95 | ±0.0005 | mm | Silindirik yüz çapı veya ortak eksen koordinatı | rod_od | P12 |
| D201 | Koç axis_x | 0 | ±0.0005 | mm | Silindirik yüz çapı veya ortak eksen koordinatı | axis_x | K |
| D202 | Koç axis_z | 0 | ±0.0005 | mm | Silindirik yüz çapı veya ortak eksen koordinatı | axis_z | K |
| D203 | Strok için gereken en az hareket | 400 | ±0.0005 | mm | Silindir içinde piston altı ile alt durdurucu arasındaki kullanılabilir mesafeyi ve koç dış açıklığını ölç. Küçük olanın 400 mm ile sınırlı kısmını bildir, gerçek iki değeri ayrıca kaydet | stroke | P13 |

## Bağımsız geometrik hedefler

| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |
|---|---|---|---|---|---|
| V0 | Delikli dikme grubunun katı adedi | 4 | 0 | adet | Dört örneğin katılarını say |
| V1 | Delikli dikme grubunun toplam hacmi | 40907469 | ±0.5 | mm³ | Dört örneğin B-rep hacimlerini topla |
| V2 | Tüm montaj X | -900..900 | ±0.0005 | mm | Bütün katıların X uç noktaları |
| V3 | Tüm montaj Y | -25..2700 | ±0.0005 | mm | Bütün katıların Y uç noktaları |
| V4 | Tüm montaj Z | -500..500 | ±0.0005 | mm | Bütün katıların Z uç noktaları |
| V5 | Tüm montaj katılarının geçerliliği | 1 | 0 | adet | Her katıyı çekirdekte sorgula, hepsi geçerliyse 1 |

Dört dikme için 4 × (165 × 2150 × 30 − 10 × π × 21² × 30) ≈ 40 907 469 mm³. Üst ve alt profil uçları X=±1800/2, ayak boyu Z=±1000/2, ayak altı ve motor tepesi Y sınırlarını tanımlar. Aksesuarlar bu zarf içinde serbesttir. V0 ve V1 yalnız kapalı analitik hesabı olan dikme grubunu denetler. Montaj toplamları R1 kapsamında ayrı raporlanır.

## Malzeme ve araştırma

Kirişlerde eğim ve kök radyüsleri ihmal edilen düz levhalı kesit temsili kullanılabilir. UPN ölçülerinin dayanağı [ArcelorMittal](https://sections.arcelormittal.com/sections/repository/Sections/Sections_MB_ArcelorMittal_FR_EN_DE.pdf#page=100), IPN için [STAD](https://www.stad.fr/downloads/pdf/stad-technical-data-of-sections.pdf#page=23) tablosudur. Bilgi kartından sayı alınmadı. P14–P21 bağlantıları, depo ve güç ünitesi dış görünüşleri temsili olabilir. Kaynakta açıklık, motor gücü, boru ve bağlantı verileri tutarsızdır. Bu model basınç, yük kapasitesi, malzeme, hareket güvenliği veya üretime uygunluk onayı sağlamaz.

## Açık konular

| id | soru | cevap gelmezse varsayım | kritik mi |
|---|---|---|---|
| Q1 | Gerçek ekipman katalogları ve emniyet devresi nedir? | Yalnız temsili dış görünüş kullanılacak. | hayır |
| Q2 | İmalat toleransları, yük durumu ve malzeme sertifikaları nedir? | İmalat ve işletme kapsam dışında. | hayır |

## Değişiklik geçmişi

26.12.2026 · r1 · İlk statik rekonstrüksiyon. Yerleşim kararları K ile işaretlendi.
