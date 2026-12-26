# Hidrolik Pres Makinesi - Lisans Projem

Lisans öğrenimimde dört dikmeli bir hidrolik atölye presi tasarladım. Özgün CAD çizimleri elimde kalmadığı için presi bitirme projemdeki hesaplardan, ön ve yan görünüşlerden ve makinenin perspektif görselinden yola çıkarak SolidWorks’te yeniden oluşturdum.

**[Tüm projeyi indir · ZIP](https://github.com/AnilFYavuz/Hidrolik-Pres-Makinesi-Lisans-Projem/archive/refs/heads/main.zip)** · [Çalışma videosu · MP4](gorseller/gazi-pres.mp4?raw=true) · [3B modeli indir](Gazi-3D.html?raw=true) · [Mühendislik incelemesi](INCELEME.md)

<p align="center"><a href="gorseller/gazi-pres.mp4?raw=true"><img src="gorseller/genel.gif" width="640" alt="Koçun yaylı kalıba yaklaşıp baskı uyguladığı ve başlangıç konumuna döndüğü çalışma çevrimi"></a></p>

| Proje hedefi | Çalışma açıklığı | Strok hedefi | Parça çeşidi | Bileşen |
|:---:|:---:|:---:|:---:|:---:|
| 160 tf | 1.300 mm | 400 mm | 45 | 130 |

**Yük kapasitesi doğrulanmadı.** Kitapçıktaki 1.100 mm hesap açıklığı, modeldeki dikme akslarıyla uyuşmuyor. Bu fark kirişleri yeniden boyutlandırmayı gerektiriyor. [Hesapları ve güvenlik sınırlarını inceleyin.](INCELEME.md)

[SolidWorks 2026 montajı](gazi-pres-r1.sldasm) · [Çevrimdışı 3B inceleme](Gazi-3D.html) · [Parça listesi](PARCA_LISTESI.csv) · [Kontrol raporu](VERIFY_R1.md)

## Pres nasıl çalışıyor?

İki yandaki pim sıraları çalışma tablasının yüksekliğini belirler. Merkezdeki koç, iş parçasına doğru iner. Kitapçığın devresinde hızlı yaklaşma için mil tarafından dönen yağ piston tarafına katılır. Baskıda devre değişir ve tam piston alanı kullanılır. Dönüşte basınç mil tarafına uygulanır. SolidWorks montajı çevrimin başlangıç konumunu gösteriyor. Blender animasyonunda ise koçun inişini, kalıbın sıkışmasını ve geri dönüşü izleyebilirsiniz.

## Yakından bakın

| Koç ve yaylı kalıp | Manometre ve kumanda |
|:---:|:---:|
| ![Yayların sıkışması ve geri açılması](gorseller/kalip.gif) | ![Kol ve manometre ibresi](gorseller/kumanda.gif) |

**Animasyonun kapsamı** — Yaylı kalıp yalnızca çevrimi göstermek için Blender sahnesine eklendi. Koç bu sahnede kalıba temas edip yayları sıkıştırdığı için tam strokunu kullanmıyor. Video 24 kare/sn hızında 288 kareden oluşur. GIF’ler aynı hareketi sekiz saniyede döngüye alır. Hızlar ve ibre hareketi temsilidir. Basınç, kuvvet veya güvenlik testi yapılmadı.

Blender 5.2 ile animasyon dosyasını açın ve boşluk tuşuna basın. 93. karede temas, 148. karede en yüksek sıkışma, 168. karede geri dönüş başlar. 215. karede koç kalıptan ayrılır.

### Blender dosyaları

[Animasyon sahnesi](blender/gazi-pres-animasyon.blend) · [Stüdyo sahnesi](blender/gazi-pres-studyo.blend) · [Tam çözünürlüklü render](gorseller/studyo.png)

<p align="center"><a href="gorseller/studyo.png"><img src="gorseller/studyo.png" width="520" alt="Presin kalıpsız Blender stüdyo renderı"></a></p>

## SolidWorks ölçümleri

| Kontrol | Ölçülen |
|---|---:|
| Montajın en × derinlik × yüksekliği | 1.800 × 1.000 × 2.725 mm |
| Dikme boyu | 2.150 mm |
| Dikmeler arasında önden ve yandan net açıklık | 1.300 ve 330 mm |
| Silindirin dış çapı / iç çapı / mil çapı | 280 / 224 / 95 mm |
| Koç altı ile çalışma pabuçlarının üst düzlemi | 417 mm |
| Piston altı ile alt flanş üstü | 440 mm |

400 mm aşağı öteleme varsayımıyla koç ile pabuç düzlemi arasında 17 mm kalıyor. Bu değer yalnız gösterilen pim konumuna ait. Sıkıştırılacak parça, takım yüksekliği ve durdurma payları bu hesaba dahil değil.

## Montajı inceleyin

[![Dört dikmeli pres ve dokuz montaj grubu](gorseller/pres.png)](Gazi-3D.html)

[3B sunum modeli · GLB](blender/gazi-pres-r1.glb) · [Geometrik şartname](DESIGN_SPEC.md)

[SolidWorks izometrik görünüşü](gorseller/genel.png) · [Ham ölçümler](measured-r1.json) · [Model günlüğü](MODEL_LOG.md)

| [Ön](gorseller/on.png) | [Sağ](gorseller/sag.png) |
|---|---|
| ![Ön görünüş](gorseller/on.png) | ![Sağ görünüş](gorseller/sag.png) |

| Grup | Parça çeşidi | Adet | Örnek parça |
|---|---:|---:|---|
| Şase ve ayaklar | 5 | 16 | [01-ayak.SLDPRT](parcalar/01-ayak.SLDPRT) |
| Üst kirişler | 1 | 2 | [02-ipn-380.SLDPRT](parcalar/02-ipn-380.SLDPRT) |
| Ayarlı tabla | 2 | 4 | [03-upn-400.SLDPRT](parcalar/03-upn-400.SLDPRT) |
| Pimler ve tutucular | 5 | 44 | [04-alt-pim.SLDPRT](parcalar/04-alt-pim.SLDPRT) |
| Silindir ve koç | 9 | 16 | [05-alt-flans.SLDPRT](parcalar/05-alt-flans.SLDPRT) |
| Yağ deposu | 5 | 5 | [06-depo.SLDPRT](parcalar/06-depo.SLDPRT) |
| Pompa ve motor | 4 | 4 | [07-motor.SLDPRT](parcalar/07-motor.SLDPRT) |
| Kumanda | 7 | 27 | [08-manometre.SLDPRT](parcalar/08-manometre.SLDPRT) |
| Hatlar | 7 | 12 | [09-basinc.SLDPRT](parcalar/09-basinc.SLDPRT) |


### Kesitler

[Koç ekseni](views/gazi-pres-r1-kesit-x0.png) · [Tabla pimleri](views/gazi-pres-r1-kesit-y750.png) · [Ön dikmeler](views/gazi-pres-r1-kesit-z180.png)

Kesitler grafik ağından üretildi. Hassas ölçüler SolidWorks katılarından alındı.

## Kitapçıktan modele

Kitapçığın 98. sayfasındaki görünüşleri ve 117. sayfasındaki perspektifi yerleşim için kullandım. Kaynak kitapçık bu depoda yer almıyor. [Kaynak incelemesinde](RE_INTAKE.md) hangi sayfalardan yararlanıldığını, [şartnamede](DESIGN_SPEC.md) hangi ölçülerin varsayıma dayandığını görebilirsiniz.


- Dikmeler ve kirişlerde hesap bölümündeki kesitler esas alındı. Maliyet listesindeki alternatiflerle farklar [parametre tablosunda](PARAM_TABLE.md) görülebilir.
- Ayak biçimi, delik adımı, bağlantı elemanlarının ayrıntıları, motor ve hidrolik donanımın dış biçimleri yerleşim kararıdır. Renkler parçaları ayırmak için seçildi.
- Bileşenler sabit konumdadır. Koç hareketi için ayrılan mesafe geometrik olarak kontrol edilir. Hareket, ayrı Blender sahnesinde gösterilir.
- [Bağımsız inceleme](REVIEW_R1.md) ve [kaynakla karşılaştırma](DEVIATION_R1.md) geometrik kapsamı açıklar.

## Dosyalar nasıl açılır?

Sayfanın başındaki ZIP bağlantısından bütün projeyi indirin ve arşivi bir klasöre çıkarın. Ana montajla aynı dizindeki **parcalar** klasörünü koruyun. SolidWorks 2026 içinde **gazi-pres-r1.sldasm** dosyasını açın. Bir bileşenin eskizlerine ve katı özelliklerine erişmek için montaj ağacından o parçayı açın. Eskizler serbest çizildi. Ölçüler [Python betiğinde](swbuild.py) tanımlı. Parçalarda yapılan değişikliklerden sonra sabit yerleşimleri ve temasları tekrar denetleyin.

SolidWorks olmadan incelemek için **Gazi-3D.html** dosyasını indirip WebGL destekli tarayıcıda açın. Soldaki gruplar ayrı ayrı gizlenebilir. Parçanın üstüne gelince dosya adı görünür. Önizleme SolidWorks grafik üçgenlerini kullanır ve ağ bağlantısı gerektirmez.

## Yöntem

Modeli ve sunum dosyalarını yapay zekâ desteğiyle hazırladım. Parçaları Python betiğiyle SolidWorks COM arayüzü üzerinden oluşturdum. Render ve animasyonda Blender Cycles kullandım. [Makinalar](https://github.com/TurkisiEngineering/makinalar/tree/main/dolum-kapatma-makinasi) projesinin parça listesi ve montaj grupları, [CAD Hub](https://github.com/TurkisiEngineering/turkisi-cad-hub/tree/main/yayinlar/2026-12-24-pmc-1002-bardak-makinesi) sayfasının kaynak, inceleme ve sınırları birlikte sunma biçimi örnek alındı. Pres geometrisi lisans kitapçığından yeniden kuruldu.
