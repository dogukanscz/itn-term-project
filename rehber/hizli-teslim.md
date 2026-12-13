# Hızlı teslim (son tarih: 14.12.2026 saat 10:00)

Sıra: 1 Packet Tracer (60-80 dk) → 2 Wireshark (30-40 dk) → 3 cevaplar ve rapor (40 dk) → 4 ZIP ve yükleme. Komutların ne yaptığı `2-packet-tracer.md` içinde satır satır yazıyor; onu teslimden sonra çalışırsın.

Ekran görüntüleri Masaüstü'ne düşsün, adlarına dokunma; ben toplayıp rapora yerleştiririm. **Listedeki sırayla al.** Bir görüntüyü yeniden alırsan eskisini hemen Çöp'e at. İkinci ekran bağlıysa Wireshark kısmından önce çıkar.

## 1. Packet Tracer

### 1.1 Topoloji (komutsuz)

1. Cihazlar: 2 × 2911, 4 × 2960, 4 × PC, 1 × Server. Display Name: `HQ-R1-84`, `OPS-R2-84`, `S1-84`, `S2-84`, `S3-84`, `S4-84`, `PC1`, `PC2`, `PC3`, `PC4`, `SRV1`.
2. Kablolar:

| Bağlantı | Kablo |
|---|---|
| PC1 - S1, PC2 - S1, PC3 - S2, PC4 - S3, SRV1 - S4 | Copper Straight-Through |
| S1 - HQ-R1 `G0/0`, S2 - HQ-R1 `G0/1`, S3 - OPS-R2 `G0/0`, S4 - OPS-R2 `G0/1` | Copper Straight-Through |
| HQ-R1 `G0/2` - OPS-R2 `G0/2` | Copper Cross-Over |

3. İki not: üst çubuktan Place Note (N tuşu), HQ tarafına `HQ site`, OPS tarafına `OPS site`.
4. **File > Save As**: konum `teslim` klasörü (`/Volumes/DEV_SSD/computer-networks/teslim`; kaydetme penceresinde Cmd+Shift+G ile bu yolu yapıştırabilirsin), dosya adı öğrenci numaran, `.pkt`. Sonra arada Cmd+S.

### 1.2 Komutlar: cihaz başına tek yapıştırma

Her cihaz için aynı beş adım:

1. Claude Code'da aşağıdaki tabloda o cihazın satırındaki komutu yaz (blok panoya kopyalanır). Komut hata verirse pano eski blokta kalır; yapıştırmadan önce komutu düzelt.
2. Packet Tracer'da cihaza tıkla > **CLI** sekmesi. Router ilk açılışta `... initial configuration dialog? [yes/no]:` sorarsa `no` yaz, Enter. `Press RETURN to get started` çıkarsa Enter.
3. Prompt `>` ya da `#` ile bitmeli (`Router>`, `Switch>`). `(config)#` gibi parantezli ise önce `end` yaz. Bu cihaza daha önce elle parola ya da SSH ayarı yazdıysan yapıştırma, bana söyle; yalnız hostname verdiysen sorun yok.
4. CLI sekmesinin altındaki **Paste** düğmesine bas. Sonda `Destination filename [startup-config]?` sorusuna **Enter**. `[OK]` görmelisin. Soru çıkmadıysa ve son satırda `copy running-config startup-config` yazılı duruyorsa önce bir Enter, soru gelince bir Enter daha.
5. Bittiğinde prompt o cihazın kendi adı olmalı (`HQ-R1-84#`, `OPS-R2-84#`, `S1-84#`, `S2-84#`, `S3-84#`, `S4-84#`). Başka bir ad görürsen hiçbir şey yazma, bana söyle.

| Sıra | Cihaz | Panoya kopyalama komutu |
|---|---|---|
| 1 | HQ-R1 | `! pbcopy < rehber/yapistir/1-HQ-R1.txt` |
| 2 | OPS-R2 | `! pbcopy < rehber/yapistir/2-OPS-R2.txt` |
| 3 | S1 | `! pbcopy < rehber/yapistir/3-S1.txt` |
| 4 | S2 | `! pbcopy < rehber/yapistir/4-S2.txt` |
| 5 | S3 | `! pbcopy < rehber/yapistir/5-S3.txt` |
| 6 | S4 | `! pbcopy < rehber/yapistir/6-S4.txt` |

- Bir bloğu aynı cihaza **ikinci kez yapıştırma** (anahtar üretme satırı soru sorar ve sonraki satırları yutar). Bir satır `% Invalid input` verdiyse CLI penceresinin o kısmını kopyalayıp bana yapıştır.
- `%LINK-...`, `%LINEPROTO-...`, `%SSH-...`, `%SYS-...` satırları ve anahtar üretiminin `% The key modulus size is 1024 bits`, `% Generating 1024 bit RSA keys ...[OK]` satırları bilgi mesajıdır, hata değil. Hata olanlar: `% Invalid input`, `% Incomplete command`, `% Ambiguous command`, `% Please ...`.
- Banner'da yönergedeki uzun çizgi yerine normal tire (-) var: yapıştırırken bozulmasın diye. Raporda bir cümleyle yazacağız.

### 1.3 PC ve server ayarları (cihaza tıkla > Desktop > IP Configuration)

| Cihaz | IPv4 | IPv6 |
|---|---|---|
| PC1, PC2, PC3 | **DHCP** seç | **Automatic** seç |
| PC4 | Static: IP `192.168.84.110`, Mask `255.255.255.240`, Gateway `192.168.84.97`, DNS `192.168.84.126` | Static: `2001:DB8:184:3::B` / `64`, IPv6 Gateway `FE80::2` |
| SRV1 | Static: IP `192.168.84.126`, Mask `255.255.255.240`, Gateway `192.168.84.113`, DNS `192.168.84.126` | Static: `2001:DB8:184:4::A` / `64`, IPv6 Gateway `FE80::2` |

SRV1'de ayrıca:

- **Services > DNS**: DNS Service `On`. Name `www.company84.local`, Type `A Record`, Address `192.168.84.126`, **Add**.
- **Services > HTTP**: HTTP `On` (kontrol et).
- IP Configuration penceresindeki **Link Local Address** alanını not al (`FE80::...`); rapora girecek.

PC1'de Command Prompt > `ipconfig`: PC1'in IPv4 adresini not al (büyük olasılıkla `192.168.84.11`).

### 1.4 Testler ve ekran görüntüleri (bu sırayla, 7 tane)

Pencere görüntüsü: Cmd+Shift+4, sonra Space, pencereye tıkla. Sağ alttaki mod **Realtime** olmalı. İlk ping'lerde bir iki `Request timed out` normal; komutu tekrar yaz, temiz halini çek.

| # | Nerede | Ne yazarsın | Görmen gereken |
|---|---|---|---|
| 1 | Ana pencere | (topoloji görünsün: adlar, kablolar, iki not, bütün ışıklar yeşil) | |
| 2 | PC1 > Command Prompt | `ping 192.168.84.126` | `Reply from 192.168.84.126` |
| 3 | PC4 > Command Prompt | `ping 192.168.84.11` (PC1'in adresi farklıysa onu yaz) | `Reply from ...` |
| 4 | PC3 > Command Prompt | `ssh -l admin 192.168.84.2`, parola `cisco84` | `S1-84>` prompt'u. Görüntüyü al, sonra `exit` |
| 5 | PC2 > Web Browser | `http://www.company84.local` | Web sayfası açılır |
| 6 | PC1 > Command Prompt | `ping 2001:DB8:184:4::A` | `Reply from 2001:DB8:184:4::A` |
| 7 | HQ-R1 > CLI | Enter; `Password:` çıkarsa `cisco`. Sonra `enable` (parola `class`), sonra `show ipv6 interface brief` | Üç port `[up/up]`, altlarında `FE80::1` ve `2001:DB8:184:...` |

Görüntü almadan bir kontrol daha: PC3'te `telnet 192.168.84.2` → bağlantı reddedilmeli.

Bir test tutmazsa durma, bana hangisi olduğunu ve ekranda ne yazdığını söyle.

### 1.5 Kaydet ve config dosyaları

HQ-R1, OPS-R2 ve S1'in her birinde (parola sorarsa: `cisco`, `enable` için `class`):

```
enable
terminal length 0
show running-config
```

Üç satırı tek tek yaz, yapıştırma. `terminal length 0` satırı `% Invalid input` verirse geç: `show running-config` yaz, çıktı `--More--` ile durdukça Space'e bas, en altta `end` satırını ve prompt'u görene kadar devam et.

Çıktıyı fareyle `show running-config` satırından en alttaki `end` satırına kadar seç, CLI'ın altındaki **Copy** düğmesine bas, sonra Claude Code'da ilgili komutu yaz:

| Cihaz | Komut |
|---|---|
| HQ-R1 | `! pbpaste > teslim/HQ-R1.txt` |
| OPS-R2 | `! pbpaste > teslim/OPS-R2.txt` |
| S1 | `! pbpaste > teslim/S1.txt` |

Sonra Packet Tracer'da **File > Save** (dosya `teslim` klasöründe, adı öğrenci numaran, `.pkt`). Bana "PT bitti" yaz; config dosyalarını denetlerim.

## 2. Wireshark (kendi Mac'inde)

Arayüzün `Wi-Fi: en0`, gateway'in `192.168.1.1`. Başka bir ağa geçtiysen Terminal'de `route -n get default` yaz; `gateway:` satırı farklıysa aşağıda 192.168.1.1 yerine onu kullan. VPN açıksa kapat. Wireshark arayüz listesi yerine "You don't have permission to capture" derse bana söyle.

**Bir kez hazırla:**
- **Kimlik penceresi:** Terminal aç, `hostname; whoami` yaz. Bu pencereye başka komut yazma. Köşesinden çekip küçült (Dock'a gönderme), ekranın sağ kenarına koy.
- **Komut penceresi:** Cmd+N ile ikinci bir Terminal penceresi aç; capture komutlarını buraya yazarsın.
- **Wireshark:** tam ekran yapma; kimlik penceresinin üstüne binmeyecek kadar daralt. Yazıyı bir kez büyüt (View > Zoom > Zoom In). View menüsünde Packet Bytes'ın işaretini kaldır, paket listesi ile detay paneli arasındaki çizgiyi yukarı sürükle: detay paneli pencerenin yarısından büyük olsun.
- Wireshark görüntülerinin hepsi **tüm ekran**: Cmd+Shift+3. Her birinde kimlik penceresindeki `hostname` ve `whoami` çıktısı görünmeli; görünmüyorsa puan gider.

**Her capture'da aynı akış:** `Wi-Fi: en0` seç > Start (mavi yüzgeç) > terminal komutları > Stop (kırmızı kare) > filtreyi yaz, Enter > ekran görüntüleri > File > Export Specified Packets > **Displayed** seçili > Masaüstü'ne verilen adla kaydet. Sonraki capture'ı başlatırken Wireshark kaydetmek isteyip istemediğini sorarsa **Continue without Saving** seç; dosya zaten Export ile kaydedildi.

| Capture | Terminal komutları (Start'tan sonra) | Filtre | Dosya adı |
|---|---|---|---|
| C1 | `sudo arp -a -d` sonra `ping -c 3 192.168.1.1` | `arp` | `C1_arp.pcapng` |
| C2 | `sudo ipconfig set en0 NONE`, 3 saniye bekle, `sudo ipconfig set en0 DHCP`, sonra `ipconfig getifaddr en0` (adres yazana kadar) | `dhcp` | `C2_dhcp.pcapng` |
| C3 | `nslookup www.mu.edu.tr` | `dns` | `C3_dns.pcapng` |
| C4 | `curl http://example.com` (takılırsa Ctrl+C, Capture > Restart, aynı komut yeniden) | `tcp.port == 80` | `C4_tcp.pcapng` |

C2 sırasında internet birkaç saniye kesilir; Claude Code o an cevap vermeyebilir, normal. `ipconfig getifaddr en0` adres yazdıktan sonra da internet gelmezse menü çubuğundan Wi-Fi'ı kapatıp aç; yine olmazsa Mac'i yeniden başlat, sonra C3'ten devam et. C2'de listede Discover, Offer, Request, ACK dördü de olmalı. Yalnız Request ve ACK varsa: Sistem Ayarları > Wi-Fi > ağın Ayrıntılar'ı > Bu Ağı Unut, capture açıkken şifreyle yeniden bağlan.

**Ekran görüntüleri (8 tane, bu sırayla).** Detay panelinde söylenen satırı küçük oka tıklayıp aç; istenen satırlar görünmüyorsa paneli kaydır, onlar görünürken çek.

| # | Capture | Seçili paket | Açık olacak bölüm |
|---|---|---|---|
| 8 | C1 | `Who has 192.168.1.1? Tell ...` (request) | Ethernet II ve Address Resolution Protocol |
| 9 | C1 | `192.168.1.1 is at ...` (reply) | Ethernet II ve Address Resolution Protocol |
| 10 | C2 | DHCP Discover (listede dört mesaj da görünsün) | User Datagram Protocol ve Dynamic Host Configuration Protocol'ün üst kısmı (Transaction ID) |
| 11 | C2 | DHCP Offer | Dynamic Host Configuration Protocol: Your (client) IP address ve Option satırları (Lease Time, Subnet Mask, Router, Domain Name Server) |
| 12 | C3 | `Standard query 0x.... A www.mu.edu.tr` (A olan; AAAA olan değil) | User Datagram Protocol ve Domain Name System (Transaction ID, Queries) |
| 13 | C3 | 12'deki ile aynı Transaction ID'li `Standard query response 0x.... A www.mu.edu.tr` | Domain Name System (Transaction ID) ve Answers |
| 14 | C4 | `[SYN]` satırı (altında `[SYN, ACK]` ve `[ACK]` görünsün; Info sütununu genişlet ki portlar, bayraklar, Seq ve Ack okunsun) | Transmission Control Protocol > Options (Flags'i açma, Info'da zaten yazıyor) |
| 15 | C4 | HTTP isteğine sağ tık > Follow > TCP Stream | Açılan pencere |

## 3. Cevaplar ve rapor

1. `rapor/bilgi.txt` dosyasını doldur (ad, numara, iki not).
2. `rapor/cevaplar.md` dosyasını doldur: her sorunun altında hangi alana bakacağın yazıyor. Değerleri kendi capture'ından oku, açıklamaları kendi cümlenle yaz. Türkçe yazabilirsin; İngilizceye ben çeviririm.
3. Bana "cevaplar tamam" yaz. Ben ekran görüntülerini ve capture'ları toplar, cevaplarını capture'larla karşılaştırır, raporu PDF yapar, ZIP'i hazırlarım.

## 4. Teslim

ZIP: `teslim/ITN_<öğrenci numaran>.zip`, içinde 9 dosya. PDF'e bir kez göz at, sonra dys.mu.edu.tr'ye yükle. Yükledikten sonra sayfada dosyanın göründüğünü kontrol et.
