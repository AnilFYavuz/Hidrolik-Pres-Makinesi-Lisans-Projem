SAPMA: UYGUN
# Kaynak sapması · gazi-pres · r1

- Program: SOLIDWORKS 2026 34.0.0 (program kartı durumu: draft)
- Model: gazi-pres-r1.SLDASM
- Şartname: DESIGN_SPEC.md r1
- Tarih: 2026-12-26
- Hazırlayan: design-reviewer

## Referans

girdi/hidrolikpres-lisans-gazi.pdf dosyasını PyMuPDF ile yeniden açtım. s.97 teknik liste, s.98 ön ve yan şema, s.103 son eşitlik, s.115 net kesit ve atalet satırları, s.117 Şekil 5.1. Yazılı uzunluklarda mm esas, 22.4 ve 9.5 cm değerleri 224 ve 95 mm ile tutarlı. Fotoğraftan ölçek alınmadı. RE_INTAKE.md içindeki zemin referansından montaja (X, Z−25, −Y) dönüşümü uygulandı. Her iki ayak altı −25, üstü 0 mm. Eksen X=Z=0, ön çift +Z, yukarı +Y. SolidWorks COM ölçülerini metre başına 1000 mm ile çevirdim.

## Kapsam

R1–R5 için D1–D203 ve V0–V5 sonuçları REVIEW_R1.md içinde. RE_INTAKE son bölümündeki dört saklı kontrol için sol ön dikmenin yatay kesitlerini, merkez silindiri ve ön sağ görünüşü seçtim. Bunlar projedeki hesaplarla çapraz karşılaştırmadır. Fotoğraf iç detayları, çalışma boşluklarını ve imalat toleranslarını belirlemiyor. Profil sadeleştirmeleri ve aksesuar ayrıntıları şartnamedeki temsil kapsamındadır.

## Sapma

1. s.115 net kesit, D4–D8, D23–D25. Y=750 düzleminde ölçülen X sınırları −815 ve −650 mm, silindir merkezi −732.50 mm, yarıçap 21.00 mm. Delik boyunca alan/çevre oranı 30.00 mm ile lama kalınlığına eşit. İki kenarda kalan genişlikler 61.50 ve 61.50 mm. (61.50 + 61.50) × 30.00 = 3690.0 mm². Kaynak 3690 mm², fark 0.0 mm². Tam mm² eşleşmesi uygun.
2. s.115 zayıf eksen, D4 ve D6. Y=1500 düzleminde son alt ve üst delik arasında dolu dikdörtgenin ölçülen X genişliği 165.00 ve Z kalınlığı 30.00 mm. Merkezden X'e paralel eksende I = 165 × 30³ / 12 = 371250 mm⁴. Kaynak 371.25 × 10³ mm⁴, fark 0 mm⁴. Basılı hassasiyette uygun.
3. s.117 Şekil 5.1, R2–R3. views/gazi-pres-r1-izo.png ve ön/sağ görünümlerde üstte çift I, altta çift U düzeyi, ortada aşağı koç, yanlarda delik sıraları, sağ üstte tahrik ve altta açık çerçeve görülüyor. Nitel ölçütlerin tamamı uygun. Üst ekipman daha belirgin, pabuçlar ve üçüncü alt pimler görünür. s.117 maliyetindeki 120 mm lama, NPU 200, 1500 mm kiriş ve 40 mm mil yerine şartnamenin hesap bölümüne öncelik veren seçimleri uygulanmış.
4. s.103, D199 ve D203. İç alan π × 224² / 4 = 39408.1 mm². Yuvarlamadan 400 mm strok ve 60 s için 15.7632553 L/dk. Basılı 15.76 L/dk ile fark +0.0032553 L/dk, iki ondalıkta 0.00 L/dk, uygun. s.97 listesindeki 15.56 L/dk ile fark +0.20 L/dk. Bu sonuç pompa seçim onayı vermez.

s.97 açıklıklarını iç yüzler arası, 2150 mm yüksekliği dikme boyu olarak ele alan yerleşimde toplam yükseklik 2725 mm. Üst pim zemine göre 1895 mm, dikme tabanına göre 1870 mm. s.115 yaklaşık 1870 mm değeriyle datum farkı 25 mm. Burkulma, yük kapasitesi ve hidrolik güvenliği değerlendirme dışında kaldı.
