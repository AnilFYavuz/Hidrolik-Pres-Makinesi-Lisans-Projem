# Gazi hidrolik presi · Kaynak kabulü

## Kaynak ve kapsam

girdi/hidrolikpres-lisans-gazi.pdf, 21 taranmış sayfa, basılı 97–117. SHA-256 9cd32bbf6d39d1197092e97ec8cfbd9deb01573fc540562290fd2385ae828066. Sayfa numaraları basılı nüshaya göredir. Özgün dosya korunmuştur. Yazılı büyüklükler doğrudan sayfa görüntüsünden okundu. Boyutlandırılmış imalat çizimi, fiziksel numune ve revizyon kaydı yok. İki GitHub deposu sunum örneğidir.

- s.97 teknik liste, s.98 ön ve yan şema, s.99–100 çalışma ilkesi ve hidrolik devre. Ortada aşağı basan koç, üstte sağda dik motor ve kol, önde manometre, delikli dört lama, pimli alt tabla, iki enine ayak ve altta bağlantı görülüyor.
- s.101–106 silindir, hareket, pompa, depo ve borular. s.107–116 yükleme, kaynaklar, profiller, bağlantılar ve sütunlar. s.117 maliyet ve ayrı görsel.
- Amaç görsel ve geometrik yeniden kurulum. Hesaplar kaynak verisidir. Kuvvet, stabilite, basınç, kaynak, frenleme ve koruma işlevlerinin geçerliliği bu kabulün dışındadır.

## Ölçek ve hizalama

Basılı ölçüde 1 mm → 1 mm, 1 cm → 10 mm, 1 dm → 100 mm. s.101 iç çap ve et kalınlığından 224 + 2 × 28 = 280 mm, s.97 çapıyla uyumlu. s.103 üzerinde 22.4 cm ve 9.5 cm, s.101–102 üzerindeki 224 ve 95 mm'yi tekrar eder. Şemada ölçek, ölçü oku ve projeksiyon sembolü yok. Pikselden uzunluk alınmadı. Dolayısıyla görüntüye tek bir dönme, öteleme, ölçek veya yüzey uydurma hatası atanamaz.

Önerilen referans zemini iki ayağın alt yüzü, ikincil referans ön ve arka çiftin orta düzlemi. Orijin koç ekseninin zemine izdüşümü. Sağ el sisteminde X sağa, Y arkaya, Z yukarı. SolidWorks'ün Y yukarı düzeninde eşdeğer dönüşüm (X,Z,−Y), öteleme sıfır, COM'a mm × 0.001. Uygulanan yön şartnamede sabitlensin.

## Açık ölçüler

İç genişliğin karşılıklı iç yüzler mi yoksa başka bir açıklık mı olduğu, 330 değerinin ön ve arka sütunların hangi yüzlerini bağladığı ve 2150 değerinin zeminden hangi tepeye çıktığı belirsiz. Üst motor dahil yükseklik, sütun başı, üst pim ekseni, tablanın en alt ve üst konumu ayrı ayrı düşey ölçülmeli. Alt delik dizisinin ilk merkezi zeminden, adımı ardışık iki merkezden, pim sayısı karşılıklı iki kiriş boyunca doğrulanmalı. Silindirin kapalı boyu üst kapaktan koç ucuna alınmalı. Flanşlar, kaynak detayları, ayakların derinliği, valfler, bağlantı çapları, tahrik ve koruyucuların tam boyutları mevcut değil. Bu noktalar için yeni tasarım kararları açıkça ayrılmalı. Belirsizlikler üretim toleransı vermez.

## İncelemeye ayrılan kontroller

Aşağıdaki sonuçları model girdisi yapmayın. Tasarım inceleyicisi aynı PDF'yi yeniden açarak denetlesin.

1. s.115 ilk satırdaki pim deliği hizasında net lama kesiti. CAD kesitini delik ekseninden yatay alın, tek lamasında iki taraftaki çelik alanları toplayın. Kaynak değeri ile en yakın tam mm²'de eşleşme aranır. Kasıtlı delik boşluğu varsa nominal ve gerçek kesit ayrı yazılıp fark raporlanır.
2. s.115 atalet momenti satırı. Deliksiz lamada zayıf eksen için CAD kesit özelliklerini okuyun ve basılı hassasiyette eşitliği sınayın. Bunlar bağımsız fiziksel ölçüm değil, kaynağa ayrılmış türetilmiş çapraz kontrollerdir.
3. s.117 Şekil 5.1 ile montajın benzer açıdaki görünüşünü karşılaştırın. Üst ve alt yatay kiriş çifti düzeyi, ortalanmış aşağı koç, yandaki delik sıraları, üst sağ tahrik ve açık alt çerçeve ayrı ayrı görünmelidir. Perspektiften ölçek alınmaz.
4. s.103 son debi eşitliğini silindir çapı veya stroku seçmekte kullanmayın. Modelle ölçülen iç alan ve tasarım stroku üzerinden 60 s için hesaplanan debinin basılı sonuçtan farkını raporlayın. Bu hesap yalnız çap ve strok tutarlılığı içindir. Yuvarlama karşılaştırması için iki ondalık basamak kullanın.
