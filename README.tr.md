# ATmega8 LED Tree Lamp

![Tamamlanmış çam ağacı lambası](media/photos/tree-lamp-hero.jpg)

**Ömer Faruk Kocaoğlu** tarafından ATmega8A-PU, elle bağlanmış 30 LED'li matris ve SolidWorks ile tasarlanmış 3D baskı gövde kullanılarak yapılan, USB Type-C üzerinden 5 V ile çalışan lamba.

[24 saniyelik demo](media/video/demo-short.mp4) · [Tam demo](media/video/demo-full.mp4) · [English](README.md)

## Özellikler

- 30 adet 3 mm LED: 8 kırmızı, 8 yeşil, 7 mavi, 7 sarı.
- Her LED için ayrı dirençli, elektriksel 5 × 6 matris.
- Yedi mod, potansiyometreyle parlaklık, yavaş/kapalı/hızlı seçimi.
- Son seçilen modu hatırlayan EEPROM.
- Dahili 1 MHz saat, bootloader olmadan ISP programlama.
- Kesilerek şekillendirilmiş pertinaks ve yalıtımlı bobin teli.
- Kahverengi PLA Stone ile basılmış gövde ve kapak.

Bu depo tamamlanmış **pilsiz sürümü** belgeler. ESP32-S3 yalnızca programlayıcıdır; bitmiş lambada bulunmaz.

## Donanım ve yazılım

ATmega8A aynı anda en fazla bir satırı sürer; sütunlar seçilen LED'lerin katotlarını LOW yapar. Timer1 kesmesi beş satırı ve dört ağırlıklı PWM bit düzlemini tarar. Satırlar, sütunlar değiştirilmeden önce giriş durumuna alınır. Çift tamponlu görüntü değişimi tam tarama sınırında yapılır.

ADC0 potu okur. Buton ve toggle iç pullup'larla, yazılım filtresi üzerinden okunur. EEPROM yalnızca seçilen modu 16 kayıt yuvasına dağıtarak saklar. [İngilizce teknik inceleme](docs/firmware.md)

Fotoğraftaki altı LED katı, elektriksel beş matris satırıyla aynı değildir.

## Kontroller ve modlar

| Kontrol | Davranış |
|---|---|
| 10 kΩ pot | Genel parlaklık; en düşük uçta LED'ler söner |
| Anlık buton | Basıp bıraktıktan sonra bir sonraki mod |
| ON-OFF-ON toggle | Yavaş 0,65× / LED'ler kapalı / hızlı 1,8× |
| Orta konum | Animasyon duraklar, çip beslenmeye devam eder |
| Gücü kapatıp açma | Son kaydedilen mod baştan başlar |

1. Z → Kalp → Ö
2. Sabit ışık
3. Yumuşak nefes
4. Yıldızlı gece
5. Kar yağışı
6. Kuyruklu yıldız
7. Sonsuz çift sarmal

Z deseninde L16 ve L22 kapalıdır. Hız değişimi animasyon fazını sıfırlamaz; mod değişimi sıfırlar. Son mod yaklaşık 2 saniye sonra kaydedilir. Kaydın tamamlanması için seçimden sonra yaklaşık 3 saniye beklenebilir. Animasyonun anlık konumu, hız ve pot değeri kaydedilmez.

## Devre

![Matris referans şeması](hardware/schematics/matrix-reference.png)

Numaraların tamamı **fiziksel DIP-28 bacak numarasıdır**.

| Hatlar | Fiziksel bacaklar | AVR adları |
|---|---|---|
| S1–S5 | 11, 12, 13, 14, 15 | PD5, PD6, PD7, PB0, PB1 |
| K1–K6 | 24, 25, 26, 3, 27, 28 | PC1, PC2, PC3, PD1, PC4, PC5 |

Satır → ilgili LED'in direnci → LED anodu; katot → sütun. R4, R8, R16, R20, R28: 680 Ω; diğer 25 LED direnci: 1 kΩ. L12 ve L24 de 1 kΩ kullanır.

[Pin tablosu](hardware/pinout.md) · [BOM](hardware/bom.md) · [Complete circuit PDF](hardware/schematics/complete-circuit-reference.pdf) · [LED placement](hardware/led-placement.png) · [30 kolun eşleşmesi](hardware/led-matrix.csv) · [Besleme ve kontroller](hardware/schematics/power-controls-reference.png)

**Cirkit Designer:** gerçek örnek dışa aktarımının yapısından [düzenlenebilir dosya taslağı](hardware/cirkit-designer/atmega8-led-tree-draft.ckt) hazırlandı. 26 yerel yapı/kaynak kontrolü geçti; uygulama içinde içe aktarma, kaydetme ve dışa aktarma henüz doğrulanmadı. PNG/SVG önizlemeler uygulama dışında üretildi. Kaydedilmiş gerçek bulut proje bağlantısı yoktur. [Durum ve açma adımları](hardware/cirkit-designer/STATUS.md)

Type-C kartının R1 konumuna kullanıcı tarafından bir adet 5,1 kΩ direnç eklenmiştir. Bu direncin CC1/CC2 bağlantısı doğrulanamadı; C-to-C besleme uyumluluğu test edilmiş sayılmaz. Girişte fotoğraftan okunabilen 47 µF / 16 V elektrolitik kondansatör vardır.

## Programlama

[Çalışan .ino dosyasını](firmware/ATmega8A_CamAgaci_Final/ATmega8A_CamAgaci_Final.ino) aynı adlı klasöründe aç.

- Arduino IDE, MiniCore **3.1.3**, ATmega8, **Internal 1 MHz**, **No bootloader**.
- Çalışan ESP32-S3 ISP köprüsü üzerinden **Programlayıcı Kullanarak Yükle**.
- Geçmiş fuse okumaları: **Low E1, High D9**. Normal yükleme için Burn Bootloader yapma.

**Doğrudan ESP32 ISP bağlantısında hedef 3,3 V ile beslenir. Önce lambanın 5 V girişini çıkar. Programlama sonrasında ESP32 ile hedef arasındaki bütün kabloları ayır; ancak sonra Type-C'den 5 V ver.**

ISP köprü kodu bu dosyalarda bulunmuyor; önceki çalışan köprü korunmalıdır. [İngilizce programlama yönergesi](docs/programming.md) · [Özgün Türkçe kurulum kılavuzu](docs/source/original-setup.tr.md)

## Mekanik ve montaj

![STEP geometrisinden oluşturulan CAD önizlemesi](mechanical/previews/enclosure-body-outside.png)

Gövdenin üst yuvası ağaç kartını, ön delikleri pot/buton/toggle'ı, arka açıklığı Type-C girişini taşır. Alt kapak gövdeyi kapatır.

[SolidWorks, STEP, türetilmiş STL ve önizlemeler](mechanical/README.md) · [Montaj](docs/assembly.md)

STEP dosyaları geometri olarak açılıp incelendi. SolidWorks kaynakları aynen korundu; SolidWorks uygulamasında açılmış gibi değerlendirilmedi. Filament kahverengi PLA Stone. Bambu Studio için “orta ayarlar” belirtildi; katman yüksekliği, doluluk, sıcaklık ve vida ölçüleri verilmedi.

## Fotoğraflar ve doğrulama

[Ön yüz](media/photos/tree-front-unlit.jpg) · [Arka bağlantılar](media/photos/tree-rear-wiring.jpg) · [Taban içi](media/photos/base-interior.jpg) · [Kontroller](media/photos/front-controls.jpg)

Web kopyaları orijinallerden ayrı üretildi ve konum metadatası çıkarıldı. Video kopyaları sessizdir. Komponent silme/ekleme veya kusur gizleme yapılmadı.

Geçmiş başarılı Arduino IDE sonucu: **6106 / 8192 bayt flash**, **387 / 1024 bayt statik RAM**, **1E 93 07** imza ve **“6106 bytes of flash verified”**. Bunlar yeni derleme sonucu değildir. Donanımın çalıştığı kullanıcı tarafından gözlemlenmiştir.

Depo hazırlanırken kod bütünlüğü, pinler, 30 LED/direnç kolu, desen maskeleri, bağlantılar ve CAD dönüşümleri kontrol edildi. Yeni fiziksel ölçüm, simülasyon veya uzun dönem testi yapılmadı. [Doğrulama](docs/verification.md)

Eksikler: Cirkit dosyasının uygulamada açılış/kayıt doğrulaması; Type-C CC bağlantı topolojisi; soket kullanımı; kesin vida ve baskı ayarları. Bilinmeyenler BOM'da açıkça işaretlendi.

[CV maddeleri ve GitHub bilgileri](docs/portfolio.md) · [Lisans seçenekleri ve atıflar](docs/licensing.md)
