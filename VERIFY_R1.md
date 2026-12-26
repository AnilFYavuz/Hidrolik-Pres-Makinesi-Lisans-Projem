# Doğrulama · gazi-pres · r1

- Program: SOLIDWORKS 34.0.0 (program kartı draft, Python COM, MCP stub)
- Model: gazi-pres-r1.sldasm
- Şartname: DESIGN_SPEC.md r1
- Tarih: 2026-12-26
- Hazırlayan: verifier

## Montaj

Açık montajda ForceRebuild3 sonrası yeniden oluşturma gereği kontrol edildi. 45 farklı dosyaya bağlı 130 bileşende 130 katı bulundu. Sabit bileşen sayısı 130. Katı hacimleri toplamı 350219603.5 mm³. Bu sayı her örneği sayar, montaj birleşim hacmi hesabı değildir. V0 ve V1 yalnız dikmelere aittir. Her örneğin uç noktaları ve hacmi verify-bodies-r1.json dosyasındadır.

## Silindir ve tabla

Üst kapağın en yüksek yüzünden koçun altına kapalı boy 759.00 mm. Pabuçların üst kotu 1000.00 mm. Piston altı ile alt flanş üstü arasında 440.00 mm, koç ile pabuç üst düzlemi arasında 417.00 mm var. D203 bu iki statik aralığın şartnamedeki hedefe kadar olan kısmını denetler. Hareket simülasyonu yapılmadı.

## Ölçümler

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Dikme sayısı | 4 | 0 | 4 | 0 | adet | GEÇTİ | Bağlı dikme örneklerini say |
| D2 | İç açıklık X | 1300 | ±0.0005 | 1300.00 | 0.00 | mm | GEÇTİ | Sağ dikmelerin min X değeri eksi sol dikmelerin maks X değeri |
| D3 | İç açıklık Z | 330 | ±0.0005 | 330.00 | 0.00 | mm | GEÇTİ | Ön dikmelerin min Z değeri eksi arka dikmelerin maks Z değeri |
| D4 | Dikme 1 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 uç yüz aralığı, GetExtremePoint |
| D5 | Dikme 1 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 uç yüz aralığı, GetExtremePoint |
| D6 | Dikme 1 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 uç yüz aralığı, GetExtremePoint |
| D7 | Dikme 1 cx | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 uç yüz koordinatları ortalaması |
| D8 | Dikme 1 cz | 180 | ±0.0005 | 180.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 uç yüz koordinatları ortalaması |
| D9 | Dikme 1 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 en alt nokta |
| D10 | Dikme 1 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | 01-dikme-2 tam geçişli silindirik iç yüz adedi |
| D11 | Dikme 1 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D12 | Dikme 1 delik 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D13 | Dikme 1 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D14 | Dikme 1 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D15 | Dikme 1 delik 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D16 | Dikme 1 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D17 | Dikme 1 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D18 | Dikme 1 delik 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D19 | Dikme 1 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D20 | Dikme 1 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D21 | Dikme 1 delik 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D22 | Dikme 1 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D23 | Dikme 1 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D24 | Dikme 1 delik 5 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D25 | Dikme 1 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D26 | Dikme 1 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D27 | Dikme 1 delik 6 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D28 | Dikme 1 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D29 | Dikme 1 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D30 | Dikme 1 delik 7 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D31 | Dikme 1 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D32 | Dikme 1 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D33 | Dikme 1 delik 8 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D34 | Dikme 1 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D35 | Dikme 1 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D36 | Dikme 1 delik 9 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D37 | Dikme 1 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D38 | Dikme 1 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D39 | Dikme 1 delik 10 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D40 | Dikme 1 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 01-dikme-2 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D41 | Dikme 2 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 uç yüz aralığı, GetExtremePoint |
| D42 | Dikme 2 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 uç yüz aralığı, GetExtremePoint |
| D43 | Dikme 2 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 uç yüz aralığı, GetExtremePoint |
| D44 | Dikme 2 cx | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 uç yüz koordinatları ortalaması |
| D45 | Dikme 2 cz | 180 | ±0.0005 | 180.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 uç yüz koordinatları ortalaması |
| D46 | Dikme 2 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 en alt nokta |
| D47 | Dikme 2 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | 01-dikme-4 tam geçişli silindirik iç yüz adedi |
| D48 | Dikme 2 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D49 | Dikme 2 delik 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D50 | Dikme 2 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D51 | Dikme 2 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D52 | Dikme 2 delik 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D53 | Dikme 2 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D54 | Dikme 2 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D55 | Dikme 2 delik 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D56 | Dikme 2 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D57 | Dikme 2 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D58 | Dikme 2 delik 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D59 | Dikme 2 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D60 | Dikme 2 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D61 | Dikme 2 delik 5 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D62 | Dikme 2 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D63 | Dikme 2 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D64 | Dikme 2 delik 6 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D65 | Dikme 2 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D66 | Dikme 2 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D67 | Dikme 2 delik 7 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D68 | Dikme 2 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D69 | Dikme 2 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D70 | Dikme 2 delik 8 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D71 | Dikme 2 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D72 | Dikme 2 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D73 | Dikme 2 delik 9 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D74 | Dikme 2 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D75 | Dikme 2 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D76 | Dikme 2 delik 10 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D77 | Dikme 2 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 01-dikme-4 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D78 | Dikme 3 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 uç yüz aralığı, GetExtremePoint |
| D79 | Dikme 3 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 uç yüz aralığı, GetExtremePoint |
| D80 | Dikme 3 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 uç yüz aralığı, GetExtremePoint |
| D81 | Dikme 3 cx | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 uç yüz koordinatları ortalaması |
| D82 | Dikme 3 cz | -180 | ±0.0005 | -180.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 uç yüz koordinatları ortalaması |
| D83 | Dikme 3 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 en alt nokta |
| D84 | Dikme 3 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | 01-dikme-1 tam geçişli silindirik iç yüz adedi |
| D85 | Dikme 3 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D86 | Dikme 3 delik 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D87 | Dikme 3 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D88 | Dikme 3 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D89 | Dikme 3 delik 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D90 | Dikme 3 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D91 | Dikme 3 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D92 | Dikme 3 delik 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D93 | Dikme 3 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D94 | Dikme 3 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D95 | Dikme 3 delik 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D96 | Dikme 3 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D97 | Dikme 3 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D98 | Dikme 3 delik 5 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D99 | Dikme 3 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D100 | Dikme 3 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D101 | Dikme 3 delik 6 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D102 | Dikme 3 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D103 | Dikme 3 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D104 | Dikme 3 delik 7 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D105 | Dikme 3 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D106 | Dikme 3 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D107 | Dikme 3 delik 8 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D108 | Dikme 3 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D109 | Dikme 3 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D110 | Dikme 3 delik 9 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D111 | Dikme 3 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D112 | Dikme 3 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D113 | Dikme 3 delik 10 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D114 | Dikme 3 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 01-dikme-1 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D115 | Dikme 4 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 uç yüz aralığı, GetExtremePoint |
| D116 | Dikme 4 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 uç yüz aralığı, GetExtremePoint |
| D117 | Dikme 4 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 uç yüz aralığı, GetExtremePoint |
| D118 | Dikme 4 cx | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 uç yüz koordinatları ortalaması |
| D119 | Dikme 4 cz | -180 | ±0.0005 | -180.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 uç yüz koordinatları ortalaması |
| D120 | Dikme 4 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 en alt nokta |
| D121 | Dikme 4 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | 01-dikme-3 tam geçişli silindirik iç yüz adedi |
| D122 | Dikme 4 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D123 | Dikme 4 delik 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D124 | Dikme 4 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D125 | Dikme 4 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D126 | Dikme 4 delik 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D127 | Dikme 4 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D128 | Dikme 4 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D129 | Dikme 4 delik 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D130 | Dikme 4 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D131 | Dikme 4 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D132 | Dikme 4 delik 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D133 | Dikme 4 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D134 | Dikme 4 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D135 | Dikme 4 delik 5 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D136 | Dikme 4 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D137 | Dikme 4 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D138 | Dikme 4 delik 6 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D139 | Dikme 4 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D140 | Dikme 4 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D141 | Dikme 4 delik 7 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D142 | Dikme 4 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D143 | Dikme 4 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D144 | Dikme 4 delik 8 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D145 | Dikme 4 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D146 | Dikme 4 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D147 | Dikme 4 delik 9 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D148 | Dikme 4 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D149 | Dikme 4 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D150 | Dikme 4 delik 10 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D151 | Dikme 4 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 01-dikme-3 CylinderParams, eksen dönüşümü ve çift yarıçap, yüz alanıyla geçiş kontrolü |
| D152 | upn sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | Profil katı örnekleri |
| D153 | upn front length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | 03-upn-400-2 GetExtremePoint uç yüz aralığı |
| D154 | upn front height | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | 03-upn-400-2 GetExtremePoint uç yüz aralığı |
| D155 | upn front width | 110 | ±0.0005 | 110.00 | 0.00 | mm | GEÇTİ | 03-upn-400-2 GetExtremePoint uç yüz aralığı |
| D156 | upn front web | 14 | ±0.0005 | 14.00 | 0.00 | mm | GEÇTİ | 03-upn-400-2 PlaneParams, gövde Z düzlemleri farkı |
| D157 | upn front flange | 18 | ±0.0005 | 18.00 | 0.00 | mm | GEÇTİ | 03-upn-400-2 PlaneParams alt flanş Y aralığı, üstte eşitlik kontrolü |
| D158 | upn rear length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | 03-upn-400-1 GetExtremePoint uç yüz aralığı |
| D159 | upn rear height | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | 03-upn-400-1 GetExtremePoint uç yüz aralığı |
| D160 | upn rear width | 110 | ±0.0005 | 110.00 | 0.00 | mm | GEÇTİ | 03-upn-400-1 GetExtremePoint uç yüz aralığı |
| D161 | upn rear web | 14 | ±0.0005 | 14.00 | 0.00 | mm | GEÇTİ | 03-upn-400-1 PlaneParams, gövde Z düzlemleri farkı |
| D162 | upn rear flange | 18 | ±0.0005 | 18.00 | 0.00 | mm | GEÇTİ | 03-upn-400-1 PlaneParams alt flanş Y aralığı, üstte eşitlik kontrolü |
| D163 | ipn sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | Profil katı örnekleri |
| D164 | ipn front length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-2 GetExtremePoint uç yüz aralığı |
| D165 | ipn front height | 380 | ±0.0005 | 380.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-2 GetExtremePoint uç yüz aralığı |
| D166 | ipn front width | 149 | ±0.0005 | 149.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-2 GetExtremePoint uç yüz aralığı |
| D167 | ipn front web | 13.7 | ±0.0005 | 13.70 | 0.00 | mm | GEÇTİ | 02-ipn-380-2 PlaneParams, gövde Z düzlemleri farkı |
| D168 | ipn front flange | 20.5 | ±0.0005 | 20.50 | 0.00 | mm | GEÇTİ | 02-ipn-380-2 PlaneParams alt flanş Y aralığı, üstte eşitlik kontrolü |
| D169 | ipn rear length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-1 GetExtremePoint uç yüz aralığı |
| D170 | ipn rear height | 380 | ±0.0005 | 380.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-1 GetExtremePoint uç yüz aralığı |
| D171 | ipn rear width | 149 | ±0.0005 | 149.00 | 0.00 | mm | GEÇTİ | 02-ipn-380-1 GetExtremePoint uç yüz aralığı |
| D172 | ipn rear web | 13.7 | ±0.0005 | 13.70 | 0.00 | mm | GEÇTİ | 02-ipn-380-1 PlaneParams, gövde Z düzlemleri farkı |
| D173 | ipn rear flange | 20.5 | ±0.0005 | 20.50 | 0.00 | mm | GEÇTİ | 02-ipn-380-1 PlaneParams alt flanş Y aralığı, üstte eşitlik kontrolü |
| D174 | Pim left sıra 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-1 dış yüz CylinderParams ve Transform2 |
| D175 | Pim left sıra 1 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-1 dış yüz CylinderParams ve Transform2 |
| D176 | Pim left sıra 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-1 dış yüz CylinderParams ve Transform2 |
| D177 | Pim left sıra 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-2 dış yüz CylinderParams ve Transform2 |
| D178 | Pim left sıra 2 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-2 dış yüz CylinderParams ve Transform2 |
| D179 | Pim left sıra 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-2 dış yüz CylinderParams ve Transform2 |
| D180 | Pim left sıra 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-3 dış yüz CylinderParams ve Transform2 |
| D181 | Pim left sıra 3 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-3 dış yüz CylinderParams ve Transform2 |
| D182 | Pim left sıra 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-3 dış yüz CylinderParams ve Transform2 |
| D183 | Pim left sıra 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | 04-ust-pim-1 dış yüz CylinderParams ve Transform2 |
| D184 | Pim left sıra 4 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 04-ust-pim-1 dış yüz CylinderParams ve Transform2 |
| D185 | Pim left sıra 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-ust-pim-1 dış yüz CylinderParams ve Transform2 |
| D186 | Pim right sıra 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-4 dış yüz CylinderParams ve Transform2 |
| D187 | Pim right sıra 1 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-4 dış yüz CylinderParams ve Transform2 |
| D188 | Pim right sıra 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-4 dış yüz CylinderParams ve Transform2 |
| D189 | Pim right sıra 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-5 dış yüz CylinderParams ve Transform2 |
| D190 | Pim right sıra 2 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-5 dış yüz CylinderParams ve Transform2 |
| D191 | Pim right sıra 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-5 dış yüz CylinderParams ve Transform2 |
| D192 | Pim right sıra 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 04-alt-pim-6 dış yüz CylinderParams ve Transform2 |
| D193 | Pim right sıra 3 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-6 dış yüz CylinderParams ve Transform2 |
| D194 | Pim right sıra 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-alt-pim-6 dış yüz CylinderParams ve Transform2 |
| D195 | Pim right sıra 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | 04-ust-pim-2 dış yüz CylinderParams ve Transform2 |
| D196 | Pim right sıra 4 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | 04-ust-pim-2 dış yüz CylinderParams ve Transform2 |
| D197 | Pim right sıra 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | 04-ust-pim-2 dış yüz CylinderParams ve Transform2 |
| D198 | Koç barrel_od | 280 | ±0.0005 | 280.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil CylinderParams, ortak Y ekseni ve yarıçaptan çap |
| D199 | Koç barrel_id | 224 | ±0.0005 | 224.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil CylinderParams, ortak Y ekseni ve yarıçaptan çap |
| D200 | Koç rod_od | 95 | ±0.0005 | 95.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil CylinderParams, ortak Y ekseni ve yarıçaptan çap |
| D201 | Koç axis_x | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil CylinderParams, ortak Y ekseni ve yarıçaptan çap |
| D202 | Koç axis_z | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil CylinderParams, ortak Y ekseni ve yarıçaptan çap |
| D203 | Strok için gereken en az hareket | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | Piston ve alt flanş aralığı ile koç ve pabuç üst kotu farkının küçüğü, şartname sınırına kadar |
| V0 | Delikli dikme grubunun katı adedi | 4 | 0 | 4 | 0 | adet | GEÇTİ | GetBodies2 ile dikme örneklerindeki katılar |
| V1 | Delikli dikme grubunun toplam hacmi | 40907469 | ±0.5 | 40907469.2 | 0.2 | mm³ | GEÇTİ | Dikme GetMassProperties hacimleri toplamı, m³ × 10⁹ |
| V2 | Tüm montaj X | -900..900 | ±0.0005 | -900.00..900.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katı için GetExtremePoint, Transform2 ile montaj uçları |
| V3 | Tüm montaj Y | -25..2700 | ±0.0005 | -25.00..2700.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katı için GetExtremePoint, Transform2 ile montaj uçları |
| V4 | Tüm montaj Z | -500..500 | ±0.0005 | -500.00..500.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katı için GetExtremePoint, Transform2 ile montaj uçları |
| V5 | Tüm montaj katılarının geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | Her katıda IBody2.Check3, varsa IFaultEntity.Count |

Sonuç: 209 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

## Kapsam

Tam hassasiyetli değerler measured-r1.json içindedir. Karar için verify_table.py kullanıldı. Pimlerin eksenleri ilgili dikme, profil, pul ve tutucu yüzleriyle karşılaştırıldı. Üretim boşlukları, kapasite ve güvenlik değerlendirmesi bu geometrik denetim kapsamında değildir.
