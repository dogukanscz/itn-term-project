# 3 - Wireshark ile protokol analizi (Part C)

Bu kısmı Packet Tracer'da değil, kendi Mac'inde yaparsın. Dört capture (paket yakalama) alacaksın: ARP, DHCP, DNS, TCP. Bu dosya her sorunun cevabını capture'ın neresinde bulacağını gösterir. Değerleri kendi capture'ından okursun, cevapları kendi cümlelerinle İngilizce yazarsın.

## Hazırlık

**Wireshark ve yakalama izni**
1. Yönerge 4.x istiyor, güncel Stable sürüm ise 5.x. wireshark.org/download sayfasında Old Stable Release (4.x) altındaki macOS Universal Disk Image dosyasını indir, `.dmg`'yi aç, Wireshark'ı Applications'a sürükle. Zaten kuruluysa sürüm Wireshark > About Wireshark'ta yazar.
2. macOS ağ kartını dinleme iznini normal kullanıcıya vermez. Wireshark bu izni ChmodBPF (açılışta izinleri ayarlayan küçük bir servis) ile alır. `.dmg` içindeki Install ChmodBPF.pkg'yi kur (aynı paket Wireshark > About Wireshark > Folders > macOS Extras'ta da var). Sonra Wireshark'ı kapatıp aç.
3. Açılış ekranında arayüz listesi yerine "You don't have permission to capture on local interfaces" yazıyorsa Mac'i yeniden başlat. Düzelmezse ChmodBPF'yi tekrar kur ve Sistem Ayarları > Genel > Giriş Öğeleri ve Uzantılar (System Settings > General > Login Items & Extensions) içinde ChmodBPF (Wireshark Foundation) kapalıysa aç.

**Arayüz.** İnternete çıktığın arayüzde yakalarsın.

```
route -n get default
```

Varsayılan rotayı gösterir. `gateway:` satırı bağlı olduğun ağın router'ı, `interface:` satırı internete çıktığın arayüz (MacBook'ta Wi-Fi genelde `en0`).

Wireshark açılış ekranında bu arayüzü seç (ör. `Wi-Fi: en0`, yanındaki küçük grafik hareket eder). Komutlarda `en0` yerine kendi arayüzünü yaz. `<gateway-ip>` dediğim yer `gateway:` satırındaki adres: evinin ya da okulunun router'ı, projedeki `192.168.84.1` ile ilgisi yok. VPN açıksa kapat: VPN'de trafik tünelden gider, gerçek ARP ve DHCP'yi göremezsin.

**Yakala, filtrele, kaydet**
- Start: sol üstteki mavi köpekbalığı yüzgeci (Start capturing packets). Stop: kırmızı kare. İstediğini gördüğün an durdur, capture kısa olsun.
- Display filter (görüntü filtresi): paket listesinin üstündeki çubuğa yaz, Enter. Çubuk yeşilse filtre geçerli, kırmızıysa yazım hatası var. Filtre paket silmez, sadece gizler.
- Kaydet: filtre uygulanmışken File > Export Specified Packets... Packet Range'de Displayed ve All packets seçili olsun (böylece sadece filtreden geçen paketler yazılır), format pcapng. Adlar tam olarak: `C1_arp.pcapng`, `C2_dhcp.pcapng`, `C3_dns.pcapng`, `C4_tcp.pcapng`. Sonra File > Open ile açıp doğru paketlerin içinde olduğuna bak.

**Kimlik kuralı.** Her Wireshark ekran görüntüsünde ya Wireshark'ın başlık çubuğu (title bar) ya da aynı ekranda şu komutların çıktısını gösteren bir terminal görünmeli, yoksa R3'ten puan kaybedersin:

```
hostname
whoami
```

`hostname` bilgisayarın adını, `whoami` oturum açmış kullanıcıyı yazar. Tüm ekranı Cmd+Shift+3 ile al, kırparsan başlık çubuğunu kesme. Wireshark'ı tam ekran moduna alma, başlık çubuğu kaybolur. Hangi görüntülerin gerektiği `4-rapor-teslim.md`'deki listede.

**Önce Packet Tracer'da izle.** Yönergenin ipucu: ARP ve DHCP'yi önce Simulation mode'da (simülasyon modu) izle, mesajlar aynı. Sağ alttan Simulation'a geç, Edit Filters'ta sadece ARP ve DHCP'yi işaretle. PC1 > Desktop > IP Configuration'da Static'e, sonra tekrar DHCP'ye geç. PC1'in Command Prompt'undan `ping 192.168.84.1` at. Play ile ilerle, Event List'teki zarflara tıklayıp katmanlara bak.

## C1 - ARP (`C1_arp.pcapng`)

**Kavram**
- Yerel ağda IP paketi bir Ethernet çerçevesinin (frame) içinde gider ve çerçeve hedefin MAC adresini ister. Elinde sadece IP varsa MAC'i ARP (Address Resolution Protocol) ile öğrenirsin.
- ARP request: "Bu IP kimin? MAC'ini bana söylesin." Gönderen kendi MAC ve IP'sini, hedefin IP'sini yazar. Hedefin MAC'ini bilmediği için o alanı dolduramaz.
- Hedef MAC bilinmediği için request broadcast (yayın) çerçeveyle gider: ağdaki herkes alır, sadece o IP'nin sahibi cevap verir.
- ARP reply: IP'nin sahibi kendi MAC'ini yazar ve cevabı doğrudan soran cihaza gönderir (unicast). Soranın MAC'ini request'ten öğrenmiştir.
- Öğrenilen eşleşme ARP cache'e (önbellek) yazılır, cache'te varsa yeni ARP gönderilmez. Bu yüzden önce cache'i siliyorsun.
- ARP'nin IP başlığı yoktur, doğrudan Ethernet çerçevesine konur. Ethernet başlığındaki Type alanı içeride hangi protokolün taşındığını söyler.
- Katman sorusu için iki gerçeği tart: ARP 3. katman adresini (IP) 2. katman adresine (MAC) bağlar ve 2. katman çerçevesiyle taşınır. ITN Module 9'un ARP'yi nereye koyduğuna bak, kararını bu ikisine dayandır.
- Hedef başka bir ağdaysa Mac hedefin değil, gateway'in MAC'ini sorar. Çerçeve önce router'a gider.

**Yap**
1. Wireshark'ta arayüzünü seçip Start'a bas, sonra terminalde:

```
sudo arp -a -d
ping -c 3 <gateway-ip>
```

| Komut | Ne yapar |
|---|---|
| `sudo arp -a -d` | ARP cache'teki bütün girdileri siler. `sudo` yönetici yetkisi ister, Mac şifreni sorar (yazarken görünmez). |
| `ping -c 3 <gateway-ip>` | Gateway'e 3 ICMP echo gönderir ve durur. Önce gateway'in MAC'i gerekir, ARP bunu tetikler. |

Yönergedeki sıra "cache'i sil, capture'ı başlat, ping at". Mac arka planda gateway'i hemen yeniden öğrenebilir, o zaman capture'da ARP görmezsin. Silmeyi capture açıkken, ping'den hemen önce yap: sonuç aynı, ARP'yi kaçırmazsın.

2. Stop'a bas. Filtre: `arp`. Export Specified Packets > Displayed > `C1_arp.pcapng`.
3. Cevapları bul:

| Soru | Nereye bakarsın |
|---|---|
| (1) Sender/target MAC ve IP | Info'su `Who has <gateway-ip>? Tell ...` olan request'i seç. Detay panelinde Address Resolution Protocol (request) altında Sender MAC address, Sender IP address, Target MAC address, Target IP address. Aynısını Info'su `<gateway-ip> is at ...` olan reply için yap. |
| (2) Request'in hedef MAC'i, neden | Request > Ethernet II > Destination. "Neden" kısmı Kavram'daki broadcast maddesi, kendi cümlenle yaz. |
| (3) EtherType, OSI katmanı | Herhangi bir ARP paketi > Ethernet II > Type. Katman: Kavram'daki son iki madde, kendi cümlenle yaz. |

**Doğrula**
- `arp` filtresinde Target IP'si gateway olan en az bir request ve ona ait bir reply var.
- Request'in Ethernet II > Destination'ı broadcast adresi, reply'ınki senin Mac'inin MAC'i.
- Kaydettiğin dosyayı açınca sadece ARP paketleri görünüyor.

**Anlat**
1. Reply neden broadcast değil de doğrudan sana geliyor?
2. Capture'daki sender MAC senin Mac'inin MAC'i mi? Nasıl kontrol edersin?
3. `google.com`'a ping atsaydın Mac kimin MAC'ini sorardı? Neden?

## C2 - DHCP (`C2_dhcp.pcapng`)

**Kavram**
- DHCP (Dynamic Host Configuration Protocol) cihaza IP adresi, mask, default gateway ve DNS sunucusunu otomatik verir. Projede HQ-R1'in PC1-PC3 için yaptığı iş bu.
- UDP üzerinde çalışır: sunucu portu 67, istemci portu 68.
- Dört mesaj, kısaca DORA: Discover (istemci sunucu arar), Offer (sunucu adres önerir), Request (istemci teklifi ister), ACK (sunucu onaylar).
- Discover anında istemcinin IP adresi yok ve sunucunun adresini bilmiyor. Kaynak olarak "adresim yok" anlamına gelen `0.0.0.0`'ı, hedef olarak yerel ağdaki herkese giden `255.255.255.255`'i kullanır.
- Request de broadcast gider. Birden fazla sunucu teklif verdiyse, seçilmeyenler bunu Request'ten anlar.
- Transaction ID istemcinin seçtiği rastgele bir sayıdır. Sunucu cevabına aynı sayıyı yazar, istemci cevabın hangi isteğine ait olduğunu bununla anlar.
- Adres süreli verilir, buna lease (kira) denir. İstemci süre dolmadan yeniler.
- Mask, gateway, DNS, kira süresi gibi bilgiler option (seçenek) alanlarında taşınır. Her option'ın bir numarası ve adı vardır.
- Mac bildiği bir ağa yeniden bağlanınca eski kirasını hatırlar, Discover'ı atlayıp doğrudan Request gönderir. Bu yüzden Wi-Fi kapat-aç Mac'te çoğu zaman sadece Request ve ACK verir. Dört mesajı görmek için Mac'e kirayı unutturman gerekir.

**Yap**
1. Start'a bas, sonra terminalde:

```
sudo ipconfig set en0 NONE
sudo ipconfig set en0 DHCP
ipconfig getifaddr en0
```

| Komut | Ne yapar |
|---|---|
| `sudo ipconfig set en0 NONE` | Arayüzün IPv4 ayarını kaldırır. Mac sunucuya DHCP Release gönderir ve kayıtlı kirayı siler. İnternet birkaç saniye kesilir. |
| `sudo ipconfig set en0 DHCP` | Arayüzde DHCP'yi sıfırdan başlatır. Kayıtlı kira olmadığı için Discover ile başlar. |
| `ipconfig getifaddr en0` | Arayüzün IPv4 adresini yazar. Adres görünüyorsa DHCP bitti, boşsa birkaç saniye bekleyip tekrar çalıştır. |

2. Stop'a bas. Filtre: `dhcp`. Başta bir DHCP Release görmen normal: yönergedeki "release and renew"in release kısmı, dört DORA mesajından biri değil.
3. Discover ve Offer yoksa capture açıkken yedek yollardan birini dene:
   - Sistem Ayarları > Wi-Fi > bağlı ağın yanındaki Ayrıntılar... > Bu Ağı Unut... (System Settings > Wi-Fi > Details... > Forget This Network...), sonra ağa şifreyle yeniden bağlan. macOS ağı unuturken o ağın kirasını da siler.
   - Daha önce hiç bağlanmadığın bir ağa bağlan (ör. telefonunun hotspot'u).
4. Export Specified Packets > Displayed > `C2_dhcp.pcapng`. `ipconfig set` geçici bir ayardır, bağlantı sonra tuhaf davranırsa Mac'i yeniden başlat.
5. Cevapları bul:

| Soru | Nereye bakarsın |
|---|---|
| (1) Dört mesajın IP ve portları | Her satırın Source ve Destination sütunları. Portlar: User Datagram Protocol > Source Port, Destination Port. Mesaj türü: Dynamic Host Configuration Protocol > Option: DHCP Message Type. |
| (2) Discover neden `0.0.0.0`'dan `255.255.255.255`'e | Kavram'daki Discover maddesi, kendi cümlenle yaz. |
| (3) Transaction ID | Dört pakette de Dynamic Host Configuration Protocol > Transaction ID (Info sütununda da yazar). Dördünü karşılaştır, gördüğünü yaz. |
| (4) Adres, kira süresi, option'lar | Offer > Your (client) IP address. Offer veya ACK'in option listesinde IP Address Lease Time, Subnet Mask, Router, Domain Name Server satırları. Option numarası satır başında parantez içinde yazar, raporda numarası ve adıyla ver. |

**Doğrula**
- `dhcp` filtresinde Info sütununda DHCP Discover, DHCP Offer, DHCP Request, DHCP ACK dördü de var, bu sırayla.
- `ipconfig getifaddr en0` bir adres yazıyor ve internet çalışıyor.
- Sadece Request ve ACK varsa Mac kirayı hatırlamış demektir. Yedek yollardan biriyle yeniden yakala.

**Anlat**
1. Bu ağda DHCP sunucusu hangi cihaz, bunu hangi pakette görüyorsun? Projende bu işi kim yapıyor?
2. İstemci teklifi zaten aldı. Request neden hâlâ broadcast?
3. Your (client) IP address alanı Discover'da neden `0.0.0.0`, ACK'te neden dolu?

## C3 - DNS (`C3_dns.pcapng`)

**Kavram**
- DNS (Domain Name System) bir ismi IP adresine çevirir. Projede SRV1'in `www.company84.local` için yaptığı iş bu.
- Mac sorguyu ayarlı DNS sunucusuna (resolver) gönderir, bu genelde ev router'ı ya da operatörün sunucusudur.
- DNS normalde UDP kullanır, sunucu tarafı port 53. Capture'ında bunu kendin doğrula.
- Bir soru gider, bir cevap gelir, önce bağlantı kurmak gerekmez. Cevap gelmezse istemci kendisi bir süre sonra yeniden sorar.
- Transaction ID sorgudaki 16 bitlik bir sayıdır. Cevap aynı ID ile döner, istemci cevabı sorgusuyla böyle eşleştirir.
- Kayıt türleri: A bir IPv4 adresi, AAAA bir IPv6 adresi, CNAME bir takma ad (asıl ismi gösterir).
- Her cevap kaydının bir TTL'i (Time to Live) vardır: kaydın kaç saniye önbellekte tutulabileceği.
- macOS'taki `nslookup` sistemin DNS önbelleğini kullanmaz, sorguyu doğrudan DNS sunucusuna gönderir, yani paket her seferinde ağa çıkar.

**Yap**
1. Start'a bas, sonra terminalde (yönerge her alan adına izin veriyor, son zamanlarda girmediğin birini seçebilirsin):

```
nslookup www.mu.edu.tr
```

İsmi Mac'in DNS sunucusuna sorar ve cevabı yazar. `Server:` satırı sorgunun gittiği sunucu, altındaki `Name`/`Address` satırları cevap.

2. Cevap gelince Stop'a bas. Filtre: `dns`. Başka satırlar da görürsün, Mac arka planda sürekli sorgu yapar. Protocol sütununda MDNS yazanlar yerel ağ duyurularıdır. Info'da senin alan adının geçtiği `Standard query` ve `Standard query response` çiftini bul.
3. `Server:` satırı IPv6 adresiyse sorgu IPv6 üzerinden gider. `dns` filtresi yine gösterir, DNS kısmı aynıdır, sadece IP katmanı IPv6 olur; raporda olduğu gibi yaz. Answers altında birden fazla kayıt varsa (ör. bir CNAME ve bir A) hepsini ayrı ayrı yaz.
4. Export Specified Packets > Displayed > `C3_dns.pcapng`.
5. Cevapları bul:

| Soru | Nereye bakarsın |
|---|---|
| (1) Taşıma protokolü ve port | Query'yi seç. Detay panelinde Domain Name System'in hemen üstündeki satır taşıma protokolüdür. Onu aç: Destination Port. |
| (2) Sorgu türü ve Transaction ID | Query > Domain Name System (query) > Transaction ID, sonra Queries > kendi alan adın > Type. Response'ta aynı alanlara bak. |
| (3) Cevap kayıtları | Response > Domain Name System (response) > Answers. Her kayıt için Name, Type, Time to live, Address (CNAME kaydında CNAME). |
| (4) UDP neden uygun | Kavram'daki "bir soru, bir cevap" maddesi, kendi cümlenle yaz. |

**Doğrula**
- Aynı Transaction ID'li bir query ve bir response var.
- Response'ta Answers dolu, Info'da `No such name` yazmıyor. `nslookup` çıktısındaki adres Answers'takiyle aynı.

**Anlat**
1. Response'un kaynak ve hedef portu query'ninkine göre nasıl? Neden?
2. Cevap hiç gelmeseydi ne olurdu? UDP tekrar dener mi?
3. Packet Tracer'da PC2 `www.company84.local`'ı açarken DNS sorgusunu hangi cihaza gönderir, bunu nereden biliyor?

## C4 - TCP üçlü el sıkışma (`C4_tcp.pcapng`)

**Kavram**
- TCP (Transmission Control Protocol) bağlantı yönelimlidir (connection-oriented): veri göndermeden önce iki taraf üç adımda anlaşır.
- SYN: istemci "bağlanmak istiyorum" der ve kendi başlangıç sıra numarasını (ISN, initial sequence number) bildirir.
- SYN-ACK: sunucu kendi ISN'ini bildirir (SYN) ve istemcininkini onaylar (ACK).
- ACK: istemci sunucunun ISN'ini onaylar. Bağlantı kuruldu, veri bundan sonra akar.
- Sequence number (sıra numarası) gönderilen baytları sayar. Acknowledgment number (onay numarası) "buraya kadar aldım, sıradaki bu numarayı bekliyorum" demektir. SYN veri taşımasa da bir sıra numarası harcar.
- Gerçek ISN rastgele, büyük bir sayıdır. Wireshark okunsun diye her bağlantıyı 0'dan başlatıp gösterir: relative sequence number (göreli sıra numarası).
- Sunucu portu bilinen porttur, HTTP için 80. İstemci portunu işletim sistemi her yeni bağlantı için geçici port (ephemeral port) aralığından seçer. Böylece aynı anda açık bağlantılar birbirinden ayrılır.
- SYN'de her taraf seçeneklerini (options) bildirir. MSS (Maximum Segment Size): tek segmentte kabul edeceği en fazla veri baytı. Window scale: pencere (window) alanını büyüten çarpan. Listede SACK permitted (kayıpta sadece eksik parçayı yeniden isteme), Timestamps (zaman damgası) ve No-Operation (dolgu) da görebilirsin. Window scale, SACK ve Timestamps ancak iki taraf da bildirirse kullanılır.
- Handshake'in amacı iki tarafın da karşısının ulaşılabilir olduğunu görmesi ve sıra numaralarında anlaşmasıdır. Güvenilir, sıralı iletim bunun üstüne kurulur. UDP bağlantısızdır ve güvenilirlik vaat etmez, o yüzden anlaşmaya ihtiyacı yoktur.
- Bağlantı FIN bayraklı segmentlerle kapanır.

**Yap**
1. Start'a bas, sonra terminalde:

```
curl http://example.com
```

Siteye HTTP isteği gönderir, gelen sayfayı (HTML) terminale yazar. Önce bir DNS sorgusu da yapar, `tcp.port == 80` filtresi onu gizler. `http://` şart: `https` olsaydı içerik şifreli olurdu ve HTTP satırlarını okuyamazdın.

Yönerge "`http://neverssl.com` gibi düz HTTP bir site" diyor; `example.com` da düz HTTP ve bu ağda hemen bağlanıyor (neverssl.com takılıp capture'a tekrarlanan SYN'ler sokuyordu). Komut 10 saniye takılırsa ya da `curl: (` ile başlayan bir hata yazarsa Ctrl+C ile kes, capture'ı yeniden başlat (Capture > Restart) ve aynı komutu yeniden çalıştır; yine olmazsa Claude Code'a söyle.

2. Sayfa terminale gelince Stop'a bas. Filtre: `tcp.port == 80` (kaynak ya da hedef portu 80 olan TCP paketleri). Export Specified Packets > Displayed > `C4_tcp.pcapng`.
3. curl'ün bağlantısını ayır: Protocol sütununda HTTP yazan isteğe sağ tıkla > Follow > TCP Stream (ya da Analyze > Follow > TCP Stream). Açılan pencere soru (4) için. Wireshark filtreyi o bağlantıya çevirir (`tcp.stream eq ...`), listede arka plandaki başka port 80 trafiği kalmaz. Pencereyi Close ile kapat, filtre kalır.
4. Cevapları bul. Bittiğinde ekran görüntüsü için filtreyi yeniden `tcp.port == 80` yap.

| Soru | Nereye bakarsın |
|---|---|
| (1) SYN, SYN-ACK, ACK | Bağlantının ilk üç satırı, Info'da `[SYN]`, `[SYN, ACK]`, `[ACK]`. Her biri için Transmission Control Protocol > Source Port, Destination Port, Flags (aç, set olan bayrağın yanında Set yazar), Sequence Number, Acknowledgment Number. Göreli değerin yanında "relative" yazar, "(raw)" satırları gerçek değerdir. Sadece dev sayılar görürsen TCP satırına sağ tıkla > Protocol Preferences > Transmission Control Protocol > Relative sequence numbers'ı işaretle. |
| (2) İstemci portu, neden hep farklı | SYN > Source Port. "Neden" kısmı Kavram'daki ephemeral port maddesi, kendi cümlenle yaz. |
| (3) SYN'deki option'lar | SYN > Transmission Control Protocol > Options. Altındaki her satır bir seçenek, değerleriyle yaz. |
| (4) HTTP isteğinin ve cevabın ilk satırı | 3. adımdaki Follow penceresi. Kırmızı metin istemcinin, mavi metin sunucunun gönderdiği. İsteğin ilk satırı kırmızının, cevabın ilk satırı mavinin ilk satırı. |
| (5) TCP neden handshake ister, UDP istemez | Kavram'daki "handshake'in amacı" maddesi. Kendi cümlelerinle, en fazla 5 cümle. |

**Doğrula**
- Sırayla SYN, SYN-ACK, ACK var. Arkasından Protocol sütununda HTTP yazan bir istek ve bir cevap, sonunda FIN bayraklı segmentler geliyor.
- Üç handshake paketi aynı port çiftine ait: bir yönde istemci portu → 80, diğer yönde 80 → istemci portu.
- Follow TCP Stream'de okunabilir metin var, şifreli karakter yığını değil.

**Anlat**
1. SYN-ACK'teki onay numarası neden SYN'in sıra numarasından bir fazla?
2. Handshake'ten sonra veri taşıyan ilk segment hangisi, onu kim gönderiyor?
3. Bağlantı nasıl kapanıyor? Capture'ında göster.

## Anlat cevapları

**C1**
1. Cevap veren cihaz request'in Sender MAC alanından seni zaten öğrendi. Herkese yayına gerek yok, doğrudan sana gönderir.
2. Terminalde `ifconfig en0` çıktısındaki `ether` satırıyla karşılaştır, kendi değerinle cevapla. Farklıysa: macOS Wi-Fi'da her ağ için ayrı bir özel adres (Özel Wi-Fi adresi / Private Wi-Fi address) kullanabilir, Sistem Ayarları > Wi-Fi > Ayrıntılar'da görünür.
3. Gateway'in MAC'ini. `google.com` başka bir ağda: Mac paketi önce gateway'e çerçeveler, router IP'ye bakıp ileri gönderir. ARP sadece yerel ağ içinde çalışır.

**C2**
1. Offer ve ACK'in kaynak IP'si, ayrıca DHCP Server Identifier option'u; kendi değerinle cevapla. Projede bu iş HQ-R1'de, `ip dhcp pool` ile.
2. Birden fazla sunucu teklif yapmış olabilir. Request'i hepsi görür, seçilmeyenler önerdikleri adresi geri alır. Ayrıca istemcinin adresi henüz onaylanmadı.
3. Bu alanı sunucu doldurur. Discover istemciden çıkar ve istemcinin henüz adresi yoktur. Offer ve ACK'te sunucunun ona verdiği adres yazar.

**C3**
1. Portlar yer değiştirir: query'nin kaynak portu (istemcinin geçici portu) response'un hedef portu olur, 53 öbür tarafta kalır. Sunucu cevabı soran programa böyle ulaştırır. Kendi değerlerinle göster.
2. UDP tekrar denemez, kaybolan paketi fark etmez. Cevap gelmezse `nslookup` (uygulama) bir süre sonra kendisi yeniden sorar ya da sıradaki DNS sunucusuna geçer.
3. SRV1'e (`192.168.84.126`). PC2 bu adresi DHCP'den aldı: HQ-R1'deki havuzun `dns-server` satırı.

**C4**
1. SYN veri taşımaz ama bir sıra numarası harcar. Sunucu "sıradaki beklediğim numara bu" diyerek bir fazlasını onaylar.
2. Kendi capture'ında göster: handshake'ten sonra istemcinin gönderdiği HTTP isteği. Sunucu önce onu onaylar, sonra cevabı gönderir.
3. Bir taraf FIN gönderir, karşı taraf onaylar; sonra o da FIN gönderir ve o da onaylanır. Bazen bir taraf bağlantıyı RST ile keser. Capture'ında hangisi olduysa onu göster.
