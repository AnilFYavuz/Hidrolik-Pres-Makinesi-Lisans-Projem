KARAR: APPROVED
# Bağımsız tasarım incelemesi · gazi-pres · r1

- Program: SOLIDWORKS 2026 34.0.0 (program kartı durumu: draft)
- Model: gazi-pres-r1.SLDASM
- Şartname: DESIGN_SPEC.md r1
- Tarih: 2026-12-26
- Hazırlayan: design-reviewer

## R1

Görünür SolidWorks oturumunda diskteki montajın salt okunur geçici kopyasını açıp ForceRebuild3 uyguladım. Yerel 45 parça çeşidinin 130 örneğinde bastırılmış veya yolu eksik bileşen bulmadım. Her örnekte tek katı, 130 katıda Check3.Count toplamı 0. Örnek hacimlerinin toplamı 350219603.5 mm³. V0 ve V1 dört dikmeye ait. Katıların birleşim hacmi ve bütün montajın çakışma hacmi ölçülmedi. Ham okumalar review_raw.json, review_fault.json ve rechecked-r1.json içinde.

## R2

s.98 yerleşiminde D1–D151 ile dört delikli lama, D152–D173 ile iki U ve iki I, D174–D197 ile altı alt ve iki ortak üst pim doğrulandı. İki ayak, iki travers, dört payanda, dört kuşak, dört ara burç, iki pabuç, pim başlarında pul ve tutucular mevcut. Ayar deliklerinin her birinde yüz alanı/çevre oranını geçiş boyuyla karşılaştırdım. 40 geçişin tamamı lama kalınlığını kapsıyor. Tabla bu revizyonda sabit.

## R3

s.97–104 ve D198–D203 uyarınca kovan, piston, mil ve koç Y doğrultusunda. Kapak tepesi 2176.00, uç 1417.00, kapalı boy 759.00 mm. Tabla 950.00, pabuç 1000.00 mm kotunda. Piston altı ile flanş arası 2040−1600 = 440 mm, dış düşey aralık 1417−1000 = 417 mm. 400 mm sonunda düşey paylar 40 ve 17 mm. Bunlar statik kot farkları. Sağ üstte pompa ve motor, solda depo, önde manometre ile kol yer alıyor.

## R4

DEVIATION_R1.md içindeki dört saklı karşılaştırma uygun. s.115 kesit sonuçları, s.117 görseli ve s.103 strok debisi yeniden incelendi. Hesapların fiziksel doğruluğu ve gerçek ekipman seçimi onay kapsamı dışında.

## R5

01–09 ile başlayan bileşen grupları, turuncu tabla ve mavi taşıyıcılar görünümlerde ayrışıyor. INCELEME.md açıklık, kesit, basınç, motor ve hat çelişkilerini belgeliyor. Karar yalnız statik görsel rekonstrüksiyon içindir. Üretim, işletme, animasyon ve yayın kapsam dışı.

## Karşı test

Dikme ve pim konumları doğru olsa bile kiriş gövde deliğinin kayması, ters takılmış bir burç veya eksenden kaçan tutucu montajı engelleyebilir. Her pimin merkezini Z doğrultulu Ø42 eşleşme yüzleri ile montaj uzayında kıyasladım. Altı alt pimde sekizer, iki üst pimde onar karşılık bulundu. 68 yüzün X–Y eksen uzaklığının en büyüğü 0.00 mm. Y=750 kesitinde iki profil ve karşılıklı iki dikme aynı pime oturuyor. Nominal temas için bu sonuç uygun. Takma boşluğu belirlenmedi.

## Ölçüm farkı

Bağımsız ölçümden sonra VERIFY_R1.md, measured-r1.json ve MODEL_LOG.md ile karşılaştırdım. D168 ve D173 için ilk ölçüm ayrı ayrı 20.5 mm, yeniden ölçüm ayrı ayrı 20.499999999999773 mm. Üst yüzlerin montaj koordinatları 2060 ve 2039.5000000000002 mm. İki profilde de düzlemleri yeniden seçip yerel Y değerlerini okudum. 190.0−169.5 = 20.5 mm. Montaj konumuna taşınmış sayıların çıkarılmasından doğan ikili kayan nokta farkı her iki satırda −2.27 × 10⁻¹³ mm. Başka değer farkı yok.

## Görünüşler

VIEWS.md altında listelenen views/gazi-pres-r1-izo.png ve aynı kökün -kesit-x0.png, -kesit-y750.png, -kesit-z180.png görüntülerini ön, üst ve sağ ile birlikte açıp inceledim. Görüntüler kadraj içinde. Kesitler yalnız görsel kontrol içindir.

## Yeniden ölçüm

| id | özellik | nominal | tolerans | ölçülen | fark | birim | sonuç | nasıl ölçüldü |
|---|---|---|---|---|---|---|---|---|
| D1 | Dikme sayısı | 4 | 0 | 4 | 0 | adet | GEÇTİ | Lama örnekleri |
| D2 | İç açıklık X | 1300 | ±0.0005 | 1300.00 | 0.00 | mm | GEÇTİ | Ön sağ iç yüz eksi sol iç yüz |
| D3 | İç açıklık Z | 330 | ±0.0005 | 330.00 | 0.00 | mm | GEÇTİ | Sol ön iç yüz eksi arka iç yüz |
| D4 | Dikme 1 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D5 | Dikme 1 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D6 | Dikme 1 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D7 | Dikme 1 cx | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D8 | Dikme 1 cz | 180 | ±0.0005 | 180.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D9 | Dikme 1 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D10 | Dikme 1 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | Tam derinlikteki deliklerin silindirik yüz sayısı |
| D11 | Dikme 1 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D12 | Dikme 1 delik 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D13 | Dikme 1 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D14 | Dikme 1 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D15 | Dikme 1 delik 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D16 | Dikme 1 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D17 | Dikme 1 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D18 | Dikme 1 delik 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D19 | Dikme 1 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D20 | Dikme 1 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D21 | Dikme 1 delik 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D22 | Dikme 1 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D23 | Dikme 1 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D24 | Dikme 1 delik 5 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D25 | Dikme 1 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D26 | Dikme 1 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D27 | Dikme 1 delik 6 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D28 | Dikme 1 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D29 | Dikme 1 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D30 | Dikme 1 delik 7 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D31 | Dikme 1 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D32 | Dikme 1 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D33 | Dikme 1 delik 8 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D34 | Dikme 1 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D35 | Dikme 1 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D36 | Dikme 1 delik 9 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D37 | Dikme 1 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D38 | Dikme 1 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D39 | Dikme 1 delik 10 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D40 | Dikme 1 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D41 | Dikme 2 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D42 | Dikme 2 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D43 | Dikme 2 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D44 | Dikme 2 cx | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D45 | Dikme 2 cz | 180 | ±0.0005 | 180.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D46 | Dikme 2 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D47 | Dikme 2 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | Tam derinlikteki deliklerin silindirik yüz sayısı |
| D48 | Dikme 2 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D49 | Dikme 2 delik 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D50 | Dikme 2 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D51 | Dikme 2 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D52 | Dikme 2 delik 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D53 | Dikme 2 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D54 | Dikme 2 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D55 | Dikme 2 delik 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D56 | Dikme 2 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D57 | Dikme 2 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D58 | Dikme 2 delik 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D59 | Dikme 2 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D60 | Dikme 2 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D61 | Dikme 2 delik 5 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D62 | Dikme 2 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D63 | Dikme 2 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D64 | Dikme 2 delik 6 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D65 | Dikme 2 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D66 | Dikme 2 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D67 | Dikme 2 delik 7 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D68 | Dikme 2 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D69 | Dikme 2 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D70 | Dikme 2 delik 8 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D71 | Dikme 2 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D72 | Dikme 2 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D73 | Dikme 2 delik 9 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D74 | Dikme 2 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D75 | Dikme 2 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D76 | Dikme 2 delik 10 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D77 | Dikme 2 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D78 | Dikme 3 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D79 | Dikme 3 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D80 | Dikme 3 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D81 | Dikme 3 cx | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D82 | Dikme 3 cz | -180 | ±0.0005 | -180.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D83 | Dikme 3 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D84 | Dikme 3 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | Tam derinlikteki deliklerin silindirik yüz sayısı |
| D85 | Dikme 3 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D86 | Dikme 3 delik 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D87 | Dikme 3 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D88 | Dikme 3 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D89 | Dikme 3 delik 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D90 | Dikme 3 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D91 | Dikme 3 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D92 | Dikme 3 delik 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D93 | Dikme 3 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D94 | Dikme 3 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D95 | Dikme 3 delik 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D96 | Dikme 3 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D97 | Dikme 3 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D98 | Dikme 3 delik 5 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D99 | Dikme 3 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D100 | Dikme 3 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D101 | Dikme 3 delik 6 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D102 | Dikme 3 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D103 | Dikme 3 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D104 | Dikme 3 delik 7 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D105 | Dikme 3 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D106 | Dikme 3 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D107 | Dikme 3 delik 8 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D108 | Dikme 3 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D109 | Dikme 3 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D110 | Dikme 3 delik 9 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D111 | Dikme 3 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D112 | Dikme 3 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D113 | Dikme 3 delik 10 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D114 | Dikme 3 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D115 | Dikme 4 dx | 165 | ±0.0005 | 165.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D116 | Dikme 4 dy | 2150 | ±0.0005 | 2150.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D117 | Dikme 4 dz | 30 | ±0.0005 | 30.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D118 | Dikme 4 cx | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D119 | Dikme 4 cz | -180 | ±0.0005 | -180.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D120 | Dikme 4 ymin | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Transform2 ile taşınan uç yüzlerin farkı, ortası veya alt kotu |
| D121 | Dikme 4 count | 10 | 0 | 10 | 0 | adet | GEÇTİ | Tam derinlikteki deliklerin silindirik yüz sayısı |
| D122 | Dikme 4 delik 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D123 | Dikme 4 delik 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D124 | Dikme 4 delik 1 y | 270 | ±0.0005 | 270.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D125 | Dikme 4 delik 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D126 | Dikme 4 delik 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D127 | Dikme 4 delik 2 y | 390 | ±0.0005 | 390.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D128 | Dikme 4 delik 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D129 | Dikme 4 delik 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D130 | Dikme 4 delik 3 y | 510 | ±0.0005 | 510.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D131 | Dikme 4 delik 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D132 | Dikme 4 delik 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D133 | Dikme 4 delik 4 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D134 | Dikme 4 delik 5 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D135 | Dikme 4 delik 5 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D136 | Dikme 4 delik 5 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D137 | Dikme 4 delik 6 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D138 | Dikme 4 delik 6 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D139 | Dikme 4 delik 6 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D140 | Dikme 4 delik 7 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D141 | Dikme 4 delik 7 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D142 | Dikme 4 delik 7 y | 990 | ±0.0005 | 990.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D143 | Dikme 4 delik 8 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D144 | Dikme 4 delik 8 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D145 | Dikme 4 delik 8 y | 1110 | ±0.0005 | 1110.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D146 | Dikme 4 delik 9 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D147 | Dikme 4 delik 9 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D148 | Dikme 4 delik 9 y | 1230 | ±0.0005 | 1230.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D149 | Dikme 4 delik 10 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D150 | Dikme 4 delik 10 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D151 | Dikme 4 delik 10 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | CylinderParams, tam geçişi yüz alanı / çevre ile sınandı |
| D152 | upn sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | Profil örnekleri |
| D153 | upn front length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D154 | upn front height | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D155 | upn front width | 110 | ±0.0005 | 110.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D156 | upn front web | 14 | ±0.0005 | 14.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D157 | upn front flange | 18 | ±0.0005 | 18.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D158 | upn rear length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D159 | upn rear height | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D160 | upn rear width | 110 | ±0.0005 | 110.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D161 | upn rear web | 14 | ±0.0005 | 14.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D162 | upn rear flange | 18 | ±0.0005 | 18.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D163 | ipn sayısı | 2 | 0 | 2 | 0 | adet | GEÇTİ | Profil örnekleri |
| D164 | ipn front length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D165 | ipn front height | 380 | ±0.0005 | 380.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D166 | ipn front width | 149 | ±0.0005 | 149.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D167 | ipn front web | 13.7 | ±0.0005 | 13.70 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D168 | ipn front flange | 20.5 | ±0.0005 | 20.50 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D169 | ipn rear length | 1800 | ±0.0005 | 1800.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D170 | ipn rear height | 380 | ±0.0005 | 380.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D171 | ipn rear width | 149 | ±0.0005 | 149.00 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D172 | ipn rear web | 13.7 | ±0.0005 | 13.70 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D173 | ipn rear flange | 20.5 | ±0.0005 | 20.50 | 0.00 | mm | GEÇTİ | Uç noktalar ve PlaneParams ile profil yüz aralıkları |
| D174 | Pim left sıra 1 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D175 | Pim left sıra 1 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D176 | Pim left sıra 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D177 | Pim left sıra 2 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D178 | Pim left sıra 2 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D179 | Pim left sıra 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D180 | Pim left sıra 3 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D181 | Pim left sıra 3 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D182 | Pim left sıra 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D183 | Pim left sıra 4 x | -732.5 | ±0.0005 | -732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D184 | Pim left sıra 4 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D185 | Pim left sıra 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D186 | Pim right sıra 1 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D187 | Pim right sıra 1 y | 630 | ±0.0005 | 630.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D188 | Pim right sıra 1 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D189 | Pim right sıra 2 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D190 | Pim right sıra 2 y | 750 | ±0.0005 | 750.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D191 | Pim right sıra 2 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D192 | Pim right sıra 3 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D193 | Pim right sıra 3 y | 870 | ±0.0005 | 870.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D194 | Pim right sıra 3 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D195 | Pim right sıra 4 x | 732.5 | ±0.0005 | 732.50 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D196 | Pim right sıra 4 y | 1870 | ±0.0005 | 1870.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D197 | Pim right sıra 4 dia | 42 | ±0.0005 | 42.00 | 0.00 | mm | GEÇTİ | Pim ana silindirinin montaj ekseni ve çift yarıçapı |
| D198 | Koç barrel_od | 280 | ±0.0005 | 280.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil silindirleri, ortak eksen montajda |
| D199 | Koç barrel_id | 224 | ±0.0005 | 224.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil silindirleri, ortak eksen montajda |
| D200 | Koç rod_od | 95 | ±0.0005 | 95.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil silindirleri, ortak eksen montajda |
| D201 | Koç axis_x | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil silindirleri, ortak eksen montajda |
| D202 | Koç axis_z | 0 | ±0.0005 | 0.00 | 0.00 | mm | GEÇTİ | Gömlek ve mil silindirleri, ortak eksen montajda |
| D203 | Strok için gereken en az hareket | 400 | ±0.0005 | 400.00 | 0.00 | mm | GEÇTİ | Piston altı ve flanş arası ile koç altı ve pabuç üstü farklarının en küçüğü, hedefle sınırlı |
| V0 | Delikli dikme grubunun katı adedi | 4 | 0 | 4 | 0 | adet | GEÇTİ | Lama katıları GetBodies2 |
| V1 | Delikli dikme grubunun toplam hacmi | 40907469 | ±0.5 | 40907469.2 | 0.2 | mm³ | GEÇTİ | GetMassProperties hacim toplamı × 10⁹ birim dönüşümü |
| V2 | Tüm montaj X | -900..900 | ±0.0005 | -900.00..900.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katının iki yönde GetExtremePoint sonucu, montaj düzlemine taşındı |
| V3 | Tüm montaj Y | -25..2700 | ±0.0005 | -25.00..2700.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katının iki yönde GetExtremePoint sonucu, montaj düzlemine taşındı |
| V4 | Tüm montaj Z | -500..500 | ±0.0005 | -500.00..500.00 | 0.00 / 0.00 | mm | GEÇTİ | Her katının iki yönde GetExtremePoint sonucu, montaj düzlemine taşındı |
| V5 | Tüm montaj katılarının geçerliliği | 1 | 0 | 1 | 0 | adet | GEÇTİ | Tüm katılar için Check3.Count sıfır mı |

Sonuç: 209 GEÇTİ, 0 KALDI, 0 ÖLÇÜLEMEDİ, 0 AÇIK.

