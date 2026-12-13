# 0 - Temeller

Projeye başlamadan önce bilmen gereken en az bilgi. 20-30 dakikada okunur. Her bölümün sonunda "bunu mülakatta anlatabilir miyim" diye kendine sor.

## LAN ve WAN

- **LAN** (Local Area Network, yerel ağ): Bir binadaki, bir odadaki cihazların switch ile bağlandığı ağ. Projede dört LAN var: Engineering, Sales, Support, Server.
- **WAN** (Wide Area Network, geniş alan ağı): Uzak yerleri birbirine bağlayan bağlantı. Projede HQ-R1 ile OPS-R2 arasındaki tek kablo WAN link'tir. Kendi alt ağı vardır ama içinde sadece iki router arayüzü bulunur.

## MAC adresi ve IP adresi

- **MAC adresi**: Ağ kartına üretimde verilen 48 bitlik fiziksel adres, örneğin `00:1A:2B:3C:4D:5E`. Sadece aynı LAN içinde, bir cihazdan bir sonrakine çerçeve (frame) taşımak için kullanılır. Katman 2 (Data Link).
- **IP adresi**: Mantıksal adres, yöneticinin verdiği ya da DHCP'nin dağıttığı adres. Paketin baştan sona hangi ağa ve hangi cihaza gideceğini söyler. Katman 3 (Network).
- Paket yol boyunca IP adreslerini korur. MAC adresleri ise her router'da yeniden yazılır.

## IPv4 adresi, maske, prefix

IPv4 adresi 32 bittir. Dört parçaya (octet) bölünür, her octet 0-255 arası bir sayıdır: `10.1.1.70`.

Bir octet'in 8 bitinin değerleri soldan sağa: `128 64 32 16 8 4 2 1`. Örnek: `70 = 64 + 4 + 2 = 01000110`. `192 = 128 + 64 = 11000000`.

- **Subnet mask** (alt ağ maskesi): Adresin hangi bitlerinin ağı, hangilerinin cihazı gösterdiğini söyler. Soldan başlayan 1'ler ağ kısmı (network part), kalan 0'lar host kısmıdır (host part).
- **Prefix length** (önek uzunluğu): Maskedeki 1'lerin sayısı. `/26` = 26 tane 1 = `255.255.255.192`.
- **Network address** (ağ adresi): Host bitlerinin hepsi 0. Ağın adıdır, cihaza verilmez.
- **Broadcast address** (yayın adresi): Host bitlerinin hepsi 1. Bu adrese giden paket ağdaki herkese gider. Cihaza verilmez.
- **Usable hosts** (kullanılabilir adres): h host biti varsa `2^h - 2`. İki adres eksik, çünkü biri network, biri broadcast.

Örnek, `10.1.1.70/26`:

| Adım | Sonuç |
|---|---|
| Maske | `/26` = `255.255.255.192`, son octet'te 2 ağ biti, 6 host biti |
| Blok boyu | `2^6 = 64`, ağlar 0, 64, 128, 192'den başlar |
| 70 hangi blokta | 64 ile 127 arasında |
| Network | `10.1.1.64` |
| Broadcast | `10.1.1.127` |
| Kullanılabilir | `10.1.1.65` - `10.1.1.126`, yani `2^6 - 2 = 62` adres |

Subnetting'in tamamı bu mantık. Ayrıntısı `1-adresleme.md` dosyasında.

## Switch ve router

- **Switch**: Aynı LAN içindeki cihazları bağlar. Çerçeveyi hedef MAC adresine bakarak doğru porta gönderir. MAC adreslerini MAC address table'da öğrenir. Katman 2.
- **Router**: Farklı ağları birbirine bağlar. Paketi hedef IP adresine ve routing table'a (yönlendirme tablosu) bakarak bir sonraki ağa iletir. Her arayüzü ayrı bir ağdadır. Broadcast'leri bir ağdan diğerine geçirmez. Katman 3.

## Default gateway

**Default gateway** (varsayılan ağ geçidi): Bir cihazın, kendi ağı dışındaki her hedef için paketi teslim ettiği router adresi. Router'ın o LAN'a bakan arayüzünün IP adresidir. Gateway yanlışsa ya da hiç yoksa cihaz kendi LAN'ı içinde konuşur ama başka ağa ulaşamaz.

## ARP

**ARP** (Address Resolution Protocol): IP adresini bilinen bir cihazın MAC adresini bulur. Cihaz "Bu IP kimin?" diye bir ARP request gönderir. Request broadcast'tir, yani LAN'daki herkese gider. Sadece o IP'nin sahibi ARP reply ile kendi MAC adresini döner, reply doğrudan soran cihaza gider. Öğrenilen eşleşme ARP cache'te bir süre saklanır. Hedef başka ağdaysa cihaz hedefin değil, default gateway'in MAC adresini sorar.

## DHCP

**DHCP** (Dynamic Host Configuration Protocol): Cihaza IP adresi, maske, default gateway ve DNS sunucusunu otomatik verir. Dört mesajla çalışır, kısaltması **DORA**: Discover (istemci sunucu arar), Offer (sunucu adres önerir), Request (istemci teklifi ister), Acknowledge (sunucu onaylar). UDP kullanır: sunucu portu 67, istemci portu 68. Verilen adres bir süre için kiralanır (lease).

## DNS

**DNS** (Domain Name System): `www.example.com` gibi bir ismi IP adresine çevirir. İstemci DNS sunucusuna bir query gönderir, sunucu response ile cevap verir. İsimden IPv4 adresi veren kayıt **A** kaydıdır, IPv6 adresi veren **AAAA**. Normalde UDP port 53 kullanır.

## TCP, UDP ve port numaraları

| | TCP | UDP |
|---|---|---|
| Bağlantı | Önce bağlantı kurar (three-way handshake: SYN, SYN-ACK, ACK) | Bağlantı kurmaz, direkt gönderir |
| Güvenilirlik | Sıra numarası (sequence number) ve onay (acknowledgment) ile kayıp veriyi yeniden gönderir | Kayıp olursa fark etmez, yeniden göndermez |
| Ek yük | Daha fazla | Daha az, daha hızlı |
| Örnek | HTTP (80), HTTPS (443), SSH (22), Telnet (23) | DNS (53), DHCP (67/68) |

**Port numarası**, bir cihazdaki hangi uygulamaya gidileceğini söyler. Sunucular sabit, bilinen portları dinler (well-known ports, 0-1023). İstemci her bağlantı için işletim sisteminin seçtiği geçici bir port kullanır.

## IPv6 (kısa)

- Adres 128 bittir, onaltılık (hexadecimal, 0-9 ve A-F) yazılır, 16 bitlik 8 grup halinde: `2001:0DB8:0000:0001:0000:0000:0000:0001`.
- Kısaltma: grubun baştaki sıfırları atılır (`0DB8` → `DB8`). Art arda sıfır grupları bir kez `::` ile yazılır: `2001:DB8:0:1::1`.
- LAN'larda prefix `/64` kullanılır (SLAAC bunu ister): ilk 64 bit ağı, son 64 bit cihazı (interface ID) gösterir.
- **Global unicast**: İnternette yönlendirilebilen adres, `2000::/3` aralığı (2 veya 3 ile başlar). `2001:DB8::/32` dokümantasyon ve lab için ayrılmış bloktur, gerçek İnternette kullanılmaz; projedeki adresler bu bloktan.
- **Link-local**: `FE80::` ile başlar. Sadece aynı bağlantıda (link) geçerlidir, router bunu başka ağa iletmez. IPv6 açık her arayüzde mutlaka vardır.
- **SLAAC** (Stateless Address Autoconfiguration): Router, LAN'a Router Advertisement (RA) mesajıyla /64 prefix'i duyurur. PC bu prefix'e kendi interface ID'sini ekleyip adresini kendisi oluşturur. DHCP sunucusu gerekmez.

## Cisco IOS CLI modları

| Mod | Prompt | Girmek için |
|---|---|---|
| User EXEC | `Router>` | Bağlanınca buradasın. Sadece basit `show` komutları. |
| Privileged EXEC | `Router#` | `enable` |
| Global configuration | `Router(config)#` | `configure terminal` |
| Interface sub-mode | `Router(config-if)#` | `interface g0/0/0` |
| Line sub-mode | `Router(config-line)#` | `line console 0` veya `line vty 0 4` |

Gezinme komutları:

| Komut | Ne yapar |
|---|---|
| `enable` | User EXEC'ten privileged EXEC'e geçer |
| `configure terminal` | Global configuration moduna girer (kısa hali `conf t`) |
| `exit` | Bir üst moda çıkar |
| `end` | Hangi config modunda olursan ol privileged EXEC'e döner (Ctrl+Z de aynı) |
| `?` | O anda yazabileceğin komutları ya da sonraki parametreyi listeler |
| Tab | Yarım yazdığın komutu tamamlar |
| `no <komut>` | O komutun yaptığını geri alır, örneğin `no shutdown` |
| `show ...` | Durumu gösterir, privileged EXEC'te çalışır. Config modundayken başına `do` ekle: `do show ip interface brief` |
| `copy running-config startup-config` | Çalışan ayarı kalıcı belleğe kaydeder |

**running-config**: RAM'deki, şu an çalışan ayar. Her komut anında buraya yazılır. Cihaz kapanınca kaybolur.
**startup-config**: NVRAM'deki kayıtlı ayar. Cihaz açılırken bunu yükler. Kaydetmezsen yaptığın her şey yeniden başlatmada gider.

## Packet Tracer arayüzü

- **Cihaz yerleştirme**: Sol alttaki cihaz kutusundan kategori seç (Network Devices > Routers, Switches; End Devices > PC, Server), modeli (4331, 2960) çalışma alanına sürükle.
- **Kablo**: Connections (şimşek simgesi) altından kablo tipini seç, iki cihaza tıkla, açılan listeden portu seç. Kablonun iki ucundaki nokta yeşilse bağlantı ayakta, kırmızıysa kapalı (router arayüzleri `no shutdown` verilene kadar kırmızıdır).
- Router veya switch'e tıklayınca açılan pencerede:
  - **Physical**: Cihazın görüntüsü, açma kapama düğmesi, modül takma.
  - **Config**: Bazı ayarları menüden yapma. Projede CLI kullan, mülakatta komutları soracaklar.
  - **CLI**: Cisco IOS komut satırı. Konfigürasyonun hepsini buradan yaparsın.
- PC veya Server'da **Desktop** sekmesi:
  - **IP Configuration**: IP, maske, gateway, DNS; Static ya da DHCP seçimi; IPv6 ayarı.
  - **Command Prompt**: `ping`, `ipconfig`, `ssh` gibi komutlar.
  - **Web Browser**: Adres yazıp web sayfası açma.
- Server'ın **Services** sekmesinde DNS ve HTTP servisleri açılır.
- **Realtime ve Simulation mode**: Sağ alttaki iki sekme. Realtime'da ağ normal hızda çalışır. Simulation'da paketler adım adım ilerler, Event List her paketi listeler, Edit Filters ile sadece ARP, DHCP gibi protokolleri gösterebilirsin. Bir pakete tıklayınca katman katman içeriğini görürsün.

## Anlat

Kâğıda bakmadan sesli cevapla.

1. MAC adresi ile IP adresinin farkı ne? Hangisi router'da değişir?
2. Switch ile router'ın farkı ne?
3. Default gateway nedir? Yanlış girilirse ne olur?
4. `/27` bir ağda kaç kullanılabilir adres var, neden 2 çıkarıyoruz?
5. ARP ne işe yarar? Request neden broadcast?
6. DHCP'nin dört mesajı nedir, sırayla ne yaparlar?
7. TCP ile UDP'nin farkı ne? Her birine bir protokol örneği ver.
8. running-config ile startup-config farkı ne?
9. Link-local adres ile global unicast adres farkı ne?

## Anlat cevapları

1. MAC, ağ kartının fiziksel adresi, aynı LAN içinde çerçeveyi taşır (Katman 2). IP mantıksal adres, paketin hedef ağını ve cihazını gösterir (Katman 3). Router'dan geçerken MAC adresleri yeniden yazılır, IP adresleri aynı kalır.
2. Switch aynı LAN içinde MAC adresine göre çerçeve iletir. Router farklı ağlar arasında IP adresine ve routing table'a göre paket iletir, broadcast'i başka ağa geçirmez.
3. Cihazın kendi ağı dışına giden her paketi gönderdiği router arayüzü. Yanlışsa cihaz kendi LAN'ında konuşur ama diğer ağlara ulaşamaz.
4. `/27` → 5 host biti → `2^5 - 2 = 30`. Host bitleri hep 0 olan adres network, hep 1 olan broadcast; ikisi de cihaza verilmez.
5. Bilinen bir IP adresine karşılık gelen MAC adresini bulur. Gönderen MAC'i bilmediği için soruyu LAN'daki herkese sorar; sadece sahibi cevap verir.
6. Discover: istemci sunucu arar. Offer: sunucu adres önerir. Request: istemci o adresi ister. Acknowledge: sunucu onaylar, adres kiralanmış olur.
7. TCP bağlantı kurar, sıra numarası ve onayla güvenilir taşır (HTTP, SSH). UDP bağlantısız, onaysız, daha hafif (DNS, DHCP).
8. running-config RAM'de, şu an çalışan ayar; kapanınca kaybolur. startup-config NVRAM'de, açılışta yüklenir. `copy running-config startup-config` ile kaydedilir.
9. Link-local `FE80::` ile başlar, sadece aynı bağlantıda geçerlidir, router iletmez. Global unicast her yerde yönlendirilebilir adrestir.
