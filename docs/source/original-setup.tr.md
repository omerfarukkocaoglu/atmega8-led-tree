# Çam ağacı lambası — 7 modlu final yazılım

Bu dosya ATmega8A-PU, MiniCore 3.1.3 ve 1 MHz dahili saat için hazırlanmıştır.
Yükleme ESP32-S3 üzerinde daha önce çalışan ISP köprü yazılımıyla yapılır.
Bu .ino dosyasını ESP32'ye değil, programlayıcı üzerinden ATmega8'e yükle.

## Kullanım

Butona basıp bırakınca sonraki moda geçer. Yedinci moddan sonra birinciye döner.
Uzun basmak modları art arda değiştirmez; bırakınca tek kez ilerler.

| Sıra | Mod |
|---|---|
| 1 | Z → Kalp → Ö; ayrı ayrı yumuşak belirme ve sönme |
| 2 | Sabit ışık; tüm LED'ler birlikte yanar |
| 3 | Yumuşak nefes |
| 4 | Yıldızlı gece |
| 5 | Kar yağışı |
| 6 | Kuyruklu yıldız |
| 7 | Sonsuz çift sarmal |

Toggle: bir uç yavaş (0,65×), orta LED'ler kapalı, diğer uç hızlı (1,8×).
Hız değiştirmek animasyonu sıfırlamaz. Orta konum animasyonu duraklatır;
uç konuma alınca kaldığı yerden devam eder ve ışık yumuşakça açılır.
Sabit ışıkta iki uç aynı sonucu verir. Otomatik mod değiştirme yoktur.
Mod geçişinde önce eski görüntü söner, ardından yeni görüntü belirir.
Potansiyometre tüm modların parlaklığını ayarlar; en düşük uçta LED'ler kapanır.

Z maskesi: L2,L3,L4,L8,L12,L17,L18,L19,L20,L21. Z yanarken L16 ve L22 kapalıdır.
Kalp: L2,L4,L5,L6,L7,L8,L9,L11,L12,L13,L14,L19.
Ö: L2,L4,L6,L7,L8,L10,L15,L16,L22,L25,L26,L27,L28.
Harfler, mevcut 30 LED'in yerleşimine uygun stilize desenlerdir.
LED renkleri fiziksel renkleridir; yazılım renk değiştirmez.

## Güç kesilince ne olur?

Son mod, son butonla mod değiştirmeden yaklaşık 2 saniye sonra EEPROM'a
kaydedilir. Kaydın bitmesi için mod seçtikten sonra 3 saniye beklemek yeterlidir.
Normal güç kesip açmada o mod yeniden başından oynar. Animasyonun anlık
konumu ve pot değeri kaydedilmez; hız toggle'ın, parlaklık potun konumundan alınır.
İlk açılışta veya geçerli kayıt yoksa Z → Kalp → Ö ile başlar.
Toggle ortadaysa açılışta da ışıklar kapalı kalır.

EEPROM sürekli yazılmaz. Kayıtlar 16 yuvaya dağıtılır ve yeni kayıt tamamlanmadan
eski geçerli kayıt bırakılır. Kaydın ortasında güç kesilirse yazılım önceki
tamamlanmış kaydı kullanacak şekilde hazırlanmıştır. Donanımda kesinti testi
yapılmadı. Yeni firmware yüklemek, programlayıcının çip silmesi nedeniyle
EEPROM'u sıfırlayabilir; normal güç kesilmesi sıfırlamaz.

## Son ve geçerli pin listesi

Buradaki numaralar Arduino D numarası DEĞİL, DIP-28 kılıfın fiziksel bacak
numarasıdır. Eski çizimlerde farklı görünen K4/K5/K6 için aşağıdakini kullan.

| Hat | Fiziksel bacak | AVR adı |
|---|---:|---|
| S1 | 11 | PD5 |
| S2 | 12 | PD6 |
| S3 | 13 | PD7 |
| S4 | 14 | PB0 |
| S5 | 15 | PB1 |
| K1 | 24 | PC1 |
| K2 | 25 | PC2 |
| K3 | 26 | PC3 |
| K4 | 3 | PD1 |
| K5 | 27 | PC4 |
| K6 | 28 | PC5 |
| Pot orta uç | 23 | PC0 / ADC0 |
| Buton bir ucu | 4 | PD2 |
| Toggle yavaş kontağı | 5 | PD3 |
| Toggle hızlı kontağı | 6 | PD4 |

Butonun diğer ucu ve toggle'ın ortak kontağı GND. Toggle ON-OFF-ON olmalı:
ortadayken iki kontrol girişi de GND'ye bağlı olmamalı. Giriş pullup'ları kodda
açılır; bu girişleri ayrıca +5 V'a sabitleme. İki toggle girişi birden LOW
okunursa yazılım LED'leri kapatır.

Potun iki dış ucu +5 V/GND, orta ucu fiziksel 23. Yönü ters gelirse yalnızca
iki dış ucu değiştir. ATmega'ya bağlamadan önce orta uç ile GND arasında
çevirirken yaklaşık 0 V ile besleme gerilimi arasında değişim görmelisin.
Önceden sorun çıkaran pot hâlâ bozuksa önce onu çöz. Pot yoksa/geçici olarak
kullanılmayacaksa .ino başında `#define USE_POT 0` yapıp yeniden yükleyebilirsin;
bu durumda sabit parlaklık `FIXED_BRIGHTNESS 200` olur.

Fiziksel 2/PD0 ve 16/PB2 boştur. Fiziksel 17,18,19 ISP için ayrılmıştır.
PD1/K4 LED için kullanıldığı için ATmega üzerinde Serial/UART açılmaz.

### Matris eşleşmesi

Elektriksel 5 satır × 6 sütun, ağacın görseldeki 6 dal katından farklıdır.
Her satır altı LED'in direnç üzerinden anotlarına; sütunlar katotlara gider.

| | K1 | K2 | K3 | K4 | K5 | K6 |
|---|---|---|---|---|---|---|
| S1 | L1 | L2 | L3 | L4 | L5 | L6 |
| S2 | L7 | L8 | L9 | L10 | L11 | L12 |
| S3 | L13 | L14 | L15 | L16 | L17 | L18 |
| S4 | L19 | L20 | L21 | L22 | L23 | L24 |
| S5 | L25 | L26 | L27 | L28 | L29 | L30 |

Her LED'in kendi seri direnci bulunmalı: R4,R8,R16,R20,R28 = 680 Ω;
diğer 25 direnç = 1 kΩ. L12 ve L24 de bu nedenle 1 kΩ'dur.
Firmware her an en fazla bir elektriksel satırı sürer. “Sabit ışık”ta da
matris taraması devam eder; beş satır aynı anda açılmaz.

### Besleme

- Type-C VBUS → +5 V ortak hat → ATmega fiziksel 7/VCC ve 20/AVCC.
- Type-C GND → ortak GND → fiziksel 8 ve 22.
- 7–8 ve 20–22 arasına, çipe yakın birer 100 nF.
- AREF/21 → 100 nF → GND. AREF'i doğrudan +5 V'a bağlama.
- RESET/1 → 10 kΩ → VCC. Diğer bacak sayımlarından bağımsız kontrol et.
- Potun dış uçları bu ortak +5 V/GND hatlarına gider.

GND'ler ortak bir elektriksel ağdır. Bir komponentin içinden geçirerek seri
bağlanmaz. Kablolar uç uca dağıtılabilir ama bağlantıların tamamı aynı GND
ağında olmalıdır. Bu devrede şebekeye değil, regüle USB 5 V'a bağlanılır.

## Arduino IDE ile yükleme

1. Ağaç Type-C beslemesini çıkar. ESP32 ile doğrudan ISP bağlantısı varken
   ATmega'yı yalnızca 3,3 V ile besle. Aynı anda harici 5 V bağlama.
2. ESP32 üzerinde önceki başarılı ISP köprü yazılımını koru. ESP32'ye bu final
   dosyasını yükleme. Önceki programlayıcı GPIO eşleşmeleri değişmedi:

   | ESP32-S3 | ATmega fiziksel bacak |
   |---|---|
   | GPIO10 | 1 / RESET |
   | GPIO11 | 17 / MOSI |
   | GPIO13 | 18 / MISO |
   | GPIO12 | 19 / SCK |
   | 3V3 | 7 / VCC ve 20 / AVCC |
   | GND | 8 ve 22 |

   GPIO numarası ile ESP32 üzerindeki pin sırasını karıştırma. Bu eşleşme,
   daha önce başarıyla kullandığın köprü yazılımıyla aynı olmalı.
3. `ATmega8A_CamAgaci_Final` klasöründeki aynı isimli .ino dosyasını aç.
4. Araçlar / Kart: MiniCore → ATmega8. Clock: **Internal 1 MHz**.
   Bootloader: **No bootloader**. Çalışan diğer fuse/BOD ayarlarını değiştirme.
5. Programlayıcı: **Arduino as ISP**. Önceki başarılı seçim gibi 19200 baud
   kullanan seçenek olmalı; “Arduino as ISP (fast)” seçme.
6. Port: ESP32'nin portu. Önceden COM3'tü; hâlâ COM3 olduğunu kontrol et.
   Seri Monitör ve Seri Çizici kapalı olsun.
7. Tercihlerde yükleme sonrası doğrulamayı etkin tut. Önce Doğrula (✓),
   ardından **Taslak → Programlayıcı Kullanarak Yükle / Ctrl+Shift+U**.
   Normal Yükle okunu kullanma. **Önyükleyiciyi Yaz / Burn Bootloader yapma.**
8. Sonuçta `Device signature = 1E 93 07`, flash written ve flash verified
   satırlarını görmelisin. Kodun derlenmesi tek başına yükleme değildir.
   Boş .eep dosyası için “no eeprom data found” uyarısı, boş EEPROM içeriği
   göndermediğimiz için çıkabilir; tek başına yükleme hatası değildir.
9. İş bitince USB'yi çıkar. ESP32 ile ATmega arasındaki **tüm kabloları**
   (RESET/MOSI/MISO/SCK/besleme/GND) ayır. Sonra ATmega'yı enerjisizken
   son devresine yerleştir ve bacak yönünü kontrol et.
10. Potu yaklaşık orta konuma, toggle'ı orta/kapalı konuma getir. Lambaya kendi
    Type-C girişinden 5 V ver; sonra toggle'ı yavaş konumuna al.

İlk yüklemede seri portta animasyon bilgisi bekleme; ATmega UART'ı kullanılmıyor.

## İlk çalıştırma kontrolü

1. İlk mod Z → Kalp → Ö. Geçerli eski EEPROM kaydı varsa farklı mod açılabilir.
2. Butonla sabit ışığa gel. 30 LED'i, potla parlaklığı ve toggle ortada
   hepsinin söndüğünü kontrol et. Parlaklık yaklaşık 16 PWM kademelidir.
3. Nefes modunda iki uçtaki hız farkını kontrol et. Yön tersse iki toggle
   dış kablosunu değiştir veya kodun `SLOW_INPUT` / `FAST_INPUT` tanımlarını
   karşılıklı değiştir; ortak GND ucunu değiştirme.
4. Yedi modu dolaş. Z gösterilirken L16/L22 kapalı kalmalı. Kalp ve Ö
   desenlerinde bu LED'lerin kendi maskelerine göre davranması normaldir.
5. İstediğin modu seç, 3 saniye bekle; gücü kesip yeniden aç. Aynı modun
   başından başladığını kontrol et. Açılışta toggle ortadaysa LED'ler kapalıdır.

LED'ler hiç yanmazsa: toggle uçta mı, pot orta/yüksek konumda mı, AVCC/20
beslemeye bağlı mı, son K4/K5/K6 eşleşmeleri doğru mu kontrol et. Isınma veya
beklenmedik davranışta beslemeyi ayır; enerjiliyken bağlantı değiştirme.

## Yapılan yazılım kontrolleri ve sınırı

AVR GCC 7.3.0 ve MiniCore 3.1.3 başlıklarıyla gerçek ATmega8 hedefi / 1 MHz
için derlendi. Program: **6106 / 8192 bayt**; statik RAM: **387 / 1024 bayt**.
Arduino API'leri yerine doğrudan AVR yazmaçları kullanılır;
ek Arduino kütüphanesi gerekmez. Timer1 PWM için ayrılmıştır.

Bilgisayardaki mantık kontrolleri: 7 modun üretimi, Z maskesi, 30 LED'in
fiziksel pin yönlendirmesi, aynı anda tek satır sürülmesi, buton/toggle,
EEPROM sayaç taşması ve yarıda kesilen kayıtların geri alınması geçti.
Derlenen kesme yordamının en uzun yolu, en kısa zaman diliminin içine sığıyor.

Bu testler fiziksel devrede çalıştırma, elektriksel ölçüm veya çipe yükleme
yerine geçmez. Gerçek parlaklık ve titreme devrede kontrol edilmelidir;
telefon kamerasında taramadan dolayı bantlar görülebilir.
