# ATmega8 LED Tree Lamp — Cirkit içe aktarma taslağı

İçe aktarılacak dosya: **atmega8-led-tree-draft.ckt**.

Bu dosya, gönderdiğin gerçek `led-resistor.ckt` dışa aktarımının ZIP/JSON yapısı
kullanılarak bilgisayarda hazırlandı. **Cirkit Designer içinde açılışı henüz
doğrulanmadı.** Uygulamada kaydedilmiş proje bağlantısı ve uygulama çıktısı olduğu
iddia edilmiyor. PNG/SVG önizlemeler de uygulama dışında üretildi.

## Açma adımları

1. Cirkit'te boş proje aç.
2. **File → Import → Import Local Cirkit File** yolundan
   `atmega8-led-tree-draft.ckt` dosyasını seç. Uzantısını değiştirme veya arşivi açma.
3. Devrenin tamamını ekrana sığdır, ardından entegreyi, LED matrisini ve alt
   taraftaki besleme/kontrolleri yakınlaştır.
4. Özel parçaların görsellerinin ve kabloların göründüğünü kontrol et.
5. Açılırsa **File → Save Local Copy** ile uygulamanın yeniden kaydettiği dosyayı
   al. Hesabına da kaydedip gerçek proje bağlantısını daha sonra paylaşabilirsin.
   Hata çıkarsa hata mesajını aynen koru.

## Dosyada neler var?

- Doğru fiziksel DIP-28 bacaklarıyla ATmega8A-PU; 30 LED ve 30 ayrı seri direnç.
- R4, R8, R16, R20, R28: 680 Ω. Diğer 25 LED direnci: 1 kΩ; R12 ve R24 dahil.
- Son S/K pin eşleşmesi; K4=3/PD1, K5=27/PC4, K6=28/PC5.
- 10 kΩ RESET direnci, üç 100 nF kondansatör ve kutuplu 47 µF / 16 V kondansatör.
- 10 kΩ pot, anlık mod butonu, ON-OFF-ON hız anahtarı ve Type-C giriş kartı.
- Type-C kartının R1 konumundaki 5,1 kΩ direnç ayrı gösterildi. CC bağlantıları
  bilinmediğinden sembolün iki ucu bilerek bir ağa atanmadı. Bu, gerçek karttaki
  direncin bağlantısız olduğu anlamına gelmez; bilinmeyen kablolama uydurulmadı.

Toplam 71 bağımsız parça, 49 elektriksel ağ ve 112 kablo bulunuyor. Pinler,
30 LED kolu, dirençler, besleme, kontroller ve dosya bütünlüğü için 26 yerel
kontrol geçti. Çalışan firmware değiştirilmedi. Bunlar uygulama içinde açma,
simülasyon veya donanım ölçümü yerine geçmez.

Parçalar taşınabilir ve kablolar düzenlenebilir. Referans/değer yazıları özel
parça görsellerine de işlendi; yalnızca özellik değerini değiştirmek görseldeki
yazıyı değiştirmez. Parçalar çizim amaçlıdır; çalıştırılabilir simülasyon modeli yoktur.

ESP32 ile doğrudan ISP sırasında 3,3 V kullanılır. Lambaya 5 V vermeden önce
programlayıcının bütün bağlantıları ayrılmalıdır.

İngilizce ayrıntılar: [README.md](README.md). Kontrol kaydı: [validation.json](validation.json).
