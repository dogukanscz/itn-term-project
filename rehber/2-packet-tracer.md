# 2 - Packet Tracer (Part B)

Yönergenin B1-B6 adımlarını sırayla yaparsın. Başlamadan önce `degerlerim.md` dolu olmalı; `<...>` içindeki her şeyi oradaki kendi değerinle değiştir, `<N>` yerine kendi sayını yaz. CLI modları ve Packet Tracer arayüzü `0-temeller.md` içinde. Komut blokları aksi yazmıyorsa `(config)#` modunda başlar (`enable`, sonra `configure terminal`); `show` komutlarını `#` modunda yaz. Router ilk açılışta "Would you like to enter the initial configuration dialog?" diye sorarsa `no` yaz.

**Her aşamanın sonunda kaydet:** ayar yaptığın her cihazda `end`, sonra `copy running-config startup-config`; ardından File > Save. Bunu yapmadan dosyayı kapatırsan ya da router'ı kapatırsan o cihazdaki ayar gider (ayrıntı Kapanış bölümünde).

## B1 - Topoloji

**Kavram**
Switch aynı ağdaki cihazları bağlar, router farklı ağları. Router'ın her arayüzü ayrı bir ağdır: HQ-R1 iki LAN'a ve WAN'a, OPS-R2 iki LAN'a ve WAN'a bakar, yani her router'a üç routed (IP adresi alabilen) port gerekir. ISR 4331'de kablo takılabilen iki hazır port var, üçüncüsü için modül gerekir. Kablo kuralı: PC, server ve router bir grup, switch ayrı grup. Farklı gruptan iki cihaz (PC-switch, switch-router) Copper Straight-Through (düz kablo), aynı gruptan iki cihaz (router-router) Copper Cross-Over (çapraz kablo) ister. Modül takmak için router kapatılır; kapanan router kaydedilmemiş ayarını kaybeder, bu yüzden modül işi her şeyden önce yapılır.

**Yap**
1. Yeni dosya aç, hemen File > Save As ile `<öğrenci numaran>.pkt` adıyla kaydet.
2. Çalışma alanına bir **4331** router koy, tıkla, **Physical** sekmesinde soldaki modül listesine bak. İki durumdan biri geçerli:
   - **Listede `NIM-1GE` (ya da açıklamasında routed Gigabit Ethernet portu yazan başka bir NIM) var:** Cihaz resmindeki güç düğmesiyle router'ı kapat (açıkken modül bırakılamaz), modülü boş NIM yuvasına sürükle, router'ı aç. İkinci 4331'de de aynısını yap.
   - **Listede NIM olarak sadece `NIM-2T` (seri port), `NIM-ES2-4` (dört switch portu) ve `NIM-Cover` (kapak) var:** Packet Tracer'ın resmi yardım sayfası 4331 için yalnızca bunları sayıyor, büyük ihtimalle senin durumun bu. Yönerge bu durumda asistana haber verip **Cisco 2911** kullanmana izin veriyor. Asistana hemen yaz, 4331'i sil, iki router'ı da 2911 olarak koy. 2911'de modül gerekmez. `NIM-ES2-4` takma: portu `GigabitEthernet0/1/0` adıyla görünür ama switch portudur, `ip address` kabul etmez.
3. 2911 kullanıyorsan arayüz adları değişir. Yönerge eşlemeyi vermiyor, doğal sıra aşağıda. Raporuna hangi adları kullandığını yaz. Bu rehberin geri kalanı yönergedeki adları kullanır; sen her komutta ve her kabloda ortadaki sütundaki adı kullan.

| Yönergede (4331) | 2911'de | Bağlandığı ağ |
|---|---|---|
| `G0/0/0` | `G0/0` | birinci LAN (Engineering, Support) |
| `G0/0/1` | `G0/1` | ikinci LAN (Sales, Server) |
| `G0/1/0` | `G0/2` | WAN |

4. Kalan cihazları koy: dört **2960** switch, dört **PC**, bir **Server**. HQ solda, OPS sağda.
5. Kabloları tak. Connections altından kablo tipini kendin seç, iki uçta portu kendin seç ("Automatically Choose Connection Type" kullanma).

| Bağlantı | Kablo |
|---|---|
| PC1 ve PC2 - S1, PC3 - S2, PC4 - S3, SRV1 - S4 | Copper Straight-Through |
| S1 - HQ-R1 G0/0/0, S2 - HQ-R1 G0/0/1, S3 - OPS-R2 G0/0/0, S4 - OPS-R2 G0/0/1 | Copper Straight-Through |
| HQ-R1 G0/1/0 - OPS-R2 G0/1/0 | Copper Cross-Over |

   PC ve server'da port `FastEthernet0`. Switch tarafında hangi portu kullandığın serbest (örnek: PC'ler switch'in `Fa0/1` portundan başlar, router'a giden kablo switch'in `G0/1` portuna girer). Ne seçtiysen not al.
6. Altı ağ cihazının hepsinde hostname ver. Adlar: `HQ-R1-<N>`, `OPS-R2-<N>`, `S1-<N>`, `S2-<N>`, `S3-<N>`, `S4-<N>`.
```
enable
configure terminal
hostname HQ-R1-<N>
```
   `hostname` cihazın adını ve prompt'u değiştirir. S2, S3 ve S4 için yönergenin istediği tek ayar budur.
7. Her cihazda **Config** sekmesi > **Display Name** alanına aynı adı yaz (çalışma alanında ve topoloji ekran görüntüsünde bu ad görünür). PC'lerde ve server'da ad sadece buradan verilir: `PC1`, `PC2`, `PC3`, `PC4`, `SRV1`.
8. Üst araç çubuğundan **Place Note** (not ekle, kısayol N) seç, HQ tarafına tıkla, `HQ site` yaz. Aynısını `OPS site` için yap.

**Doğrula**
- Her router'da `show ip interface brief`: iki LAN arayüzüyle birlikte WAN arayüzü de listede olmalı (4331 + modül: `GigabitEthernet0/1/0`; 2911: `GigabitEthernet0/2`). Hepsi şimdilik `unassigned` ve `administratively down` görünür, normal. Modül `0/2/0` olarak göründüyse diğer NIM yuvasına taşı. 4331'de modül takmasan da listede duran `GigabitEthernet0/0/2` aradığın port değil: router'ın boş SFP yuvasıdır, kablo takılamaz, yönerge onu kullanmıyor.
- Link ışıkları: PC-switch hatlarında switch ucu yaklaşık 30 saniye turuncu kalır, sonra yeşil olur (switch portu açmadan önce döngü kontrolü yapar). Router'a giden hatlar şimdilik kırmızıdır, çünkü router arayüzleri kapalı gelir; B3'te açacaksın.

**Anlat**
1. Bu topolojide neden hem switch hem router var? Kaç ağ var, hangileri?
2. WAN hattında neden cross-over, diğerlerinde neden straight-through kullandın? Üçüncü Gigabit port neden gerekti?

## B2 - Temel güvenlik ve SSH (HQ-R1, OPS-R2, S1)

**Kavram**
Bir cihaza iki kapıdan girilir: console (cihazın yanında, kabloyla) ve VTY hatları (ağ üzerinden uzaktan). İçeri girdikten sonra ayar yapabilmek için bir kilit daha var: `enable`. Bu adımda üçüne de kilit koyuyorsun. Uzak bağlantıda Telnet her şeyi, parolayı da, düz metin yollar; SSH şifreler. SSH için cihazda bir RSA anahtar çifti olmalı; anahtarın adı hostname ve domain name'den üretildiği için önce o ikisi ayarlanır. `secret` ile yazılan parola hash'lenir (geri çevrilemez), `password` ile yazılan düz metin kalır; `service password-encryption` bunları okunmaz hale getirir. Switch'in portlarına IP verilmez; switch'i uzaktan yönetmek için sanal bir arayüze (SVI, `interface vlan 1`) IP verilir. Başka ağdaki bir PC'ye cevap dönebilmesi için switch'e default gateway de gerekir.

**Yap**
1. HQ-R1, OPS-R2 ve S1'de aynı bloğu yaz (hostname B1'de verildi):
```
banner motd #Authorized access only — TechPark <N>#
enable secret class
service password-encryption
line console 0
password cisco
login
exit
ip domain-name company<N>.local
crypto key generate rsa general-keys modulus 1024
ip ssh version 2
username admin secret cisco<N>
line vty 0 4
password cisco
login local
transport input ssh
exit
```

| Komut | Ne yapar, neden var |
|---|---|
| `banner motd #...#` | Giriş ekranında gösterilen uyarı metni. `#` metnin başını ve sonunu işaretler (delimiter); metnin içinde geçmeyen bir karakter olmalı. |
| `enable secret class` | `>` modundan `#` moduna geçiş parolası. Hash'lenerek saklanır. |
| `service password-encryption` | Config'teki düz metin parolaları (console ve VTY `password` satırları) okunmaz yapar. |
| `line console 0`, `password cisco`, `login` | Console kapısı. `password` parolayı koyar, `login` "girişte bu parolayı sor" der; `login` olmazsa parola sorulmaz. |
| `ip domain-name company<N>.local` | Alan adı. RSA anahtarının adı hostname + alan adıdır. |
| `crypto key generate rsa general-keys modulus 1024` | SSH'ın kullandığı 1024 bitlik RSA anahtar çiftini üretir. |
| `ip ssh version 2` | Sadece SSH v2 kabul edilir. Anahtardan sonra yazılır. |
| `username admin secret cisco<N>` | Cihazın kendi (local) kullanıcı listesine kullanıcı ekler. SSH kullanıcı adı ister. |
| `line vty 0 4`, `password cisco` | Beş uzak bağlantı hattı (0-4). Parola yönergenin parametre tablosundaki VTY parolası; `login local` varken sorulmaz, tabloya uymak için duruyor. |
| `login local` | Uzak girişte hat parolası yerine local kullanıcıyı (`admin`) sor. |
| `transport input ssh` | Bu hatlardan sadece SSH kabul et. Telnet reddedilir. |

   Banner'daki uzun çizgi (—) yönergedeki metinde var; Mac'te Option+Shift+- ile yazılır ya da yönergeden kopyalanır. Yazdıktan sonra `show running-config` içinde banner satırına bak. CLI çizgiyi yazdırmadıysa, satırda çizgi yoksa ya da bozuk göründüyse komutu normal tire (-) ile yeniden yaz (eskisinin üstüne yazar) ve raporunda bir cümleyle belirt.
2. Sadece S1'de:
```
interface vlan 1
ip address <S1-SVI> <ENG-MASK>
no shutdown
exit
ip default-gateway <ENG-GW>
```

| Komut | Ne yapar, neden var |
|---|---|
| `interface vlan 1`, `no shutdown` | Switch'in yönetim arayüzü (SVI). Bütün portlar varsayılan olarak VLAN 1'dedir. SVI kapalı gelir, `no shutdown` açar. |
| `ip address <S1-SVI> <ENG-MASK>` | S1'e Engineering ağından bir adres verir; SSH bu adrese yapılır. |
| `ip default-gateway <ENG-GW>` | S1 başka ağa (örneğin PC3'e) cevap yollarken paketi bu adrese teslim eder. Global config komutudur. |

3. Üç cihazda da kaydet: `end`, sonra `copy running-config startup-config`.

**Doğrula**
- `show running-config`: `enable secret 5 ...` ve `username admin secret 5 ...` (hash), console ve VTY altında `password 7 ...` (şifrelenmiş), banner satırı (iki ucundaki `^C`, yazdığın `#` işaretinin config'teki gösterimidir), VTY altında `login local` ve `transport input ssh`.
- `show ip ssh`: `SSH Enabled - version 2.0` yazmalı.
- CLI'da `exit` yazıp Enter'a bas: banner görünmeli, console parolası sorulmalı (`cisco`), `enable` yazınca `class` sorulmalı. Bundan sonra bu cihazların CLI'ına her girişte bu iki parola sorulur.
- S1'de `show ip interface brief`: `Vlan1` satırında `<S1-SVI>`, durum `up` / `up`. SSH ve Telnet testi B5'te; önce PC'lerin adres alması gerekiyor.

**Anlat**
1. SSH neden Telnet'ten güvenli? SSH'ı açmadan önce cihazda neler ayarlı olmalı?
2. `enable secret` ile `password` + `service password-encryption` arasındaki fark ne?
3. S1'e neden IP adresi ve default gateway verdin? Default gateway olmasa hangi test başarısız olurdu?

## B3 - IPv4 arayüz adresleri

**Kavram**
Router'ın bir LAN'a bakan arayüzü o LAN'ın default gateway'idir, adresi Part A tablondan gelir. Router arayüzleri kapalı (`shutdown`) gelir, `no shutdown` ile açılır. `description` sadece bir etikettir, trafiği etkilemez; config'i okuyan kişiye arayüzün nereye gittiğini söyler. PC4 ve SRV1'e adresi elle (static) verirsin: özellikle server'ın adresi değişmemeli, çünkü DNS kaydı ve DHCP'nin dağıttığı DNS adresi ona işaret ediyor.

**Yap**
1. HQ-R1:
```
interface g0/0/0
description Link to Engineering LAN
ip address <ENG-GW> <ENG-MASK>
no shutdown
interface g0/0/1
description Link to Sales LAN
ip address <SALES-GW> <SALES-MASK>
no shutdown
interface g0/1/0
description WAN link to OPS-R2
ip address <WAN-HQ> <WAN-MASK>
no shutdown
```
   `interface` o arayüzün ayar moduna girer, `description` etiketi yazar, `ip address` adresi ve maskeyi verir, `no shutdown` arayüzü açar.
2. OPS-R2'de aynı dört satırı şu değerlerle yaz:

| Arayüz | description | ip address |
|---|---|---|
| `g0/0/0` | Link to Support LAN | `<SUP-GW> <SUP-MASK>` |
| `g0/0/1` | Link to Server LAN | `<SRV-GW> <SRV-MASK>` |
| `g0/1/0` | WAN link to HQ-R1 | `<WAN-OPS> <WAN-MASK>` |

3. PC4 ve SRV1: **Desktop** > **IP Configuration** > **Static**.

| Alan | PC4 | SRV1 |
|---|---|---|
| IPv4 Address | `<PC4-IP>` | `<SRV1-IP>` |
| Subnet Mask | `<SUP-MASK>` | `<SRV-MASK>` |
| Default Gateway | `<SUP-GW>` | `<SRV-GW>` |
| DNS Server | `<SRV1-IP>` | `<SRV1-IP>` |

**Doğrula**
- İki router'da `show ip interface brief`: üç arayüzde tablondaki adres, Status `up`, Protocol `up`. Bütün link ışıkları yeşil. Maske bu çıktıda görünmez; `show running-config` içindeki `ip address` satırlarından kontrol et.
- PC4'ün **Command Prompt**'unda `ping <SUP-GW>`, SRV1'de `ping <SRV-GW>`: `Reply from ...` gelmeli. İlk ping zaman aşımına uğrayabilir (ARP çalışıyor), normal. Diğer siteye ping henüz çalışmaz, route yok (B5).

**Anlat**
1. `<ENG-GW>` adresi hangi cihazın hangi arayüzünde duruyor? PC1 onu ne için kullanır?
2. `show ip interface brief` çıktısında `administratively down` görürsen ne anlarsın, ne yaparsın?

## B4 - DHCP (HQ-R1)

**Kavram**
DHCP, PC'ye IP adresi, maske, default gateway, DNS sunucusu ve domain name'i otomatik verir (dört mesaj: Discover, Offer, Request, Acknowledge). PC'nin ilk mesajı broadcast'tir ve router'dan öteye geçmez. HQ-R1 iki HQ LAN'ına da doğrudan bağlı olduğu için ikisine de sunucu olabilir. İsteğin hangi arayüzden geldiğine bakar, o arayüzün ağına uyan pool'dan (adres havuzu) adres verir. `excluded-address` havuzdan dağıtılmayacak adresleri ayırır: ilk on adres router arayüzü ve S1'in SVI'si gibi elle verilen adresler içindir, DHCP bunları bir PC'ye verirse adres çakışır.

**Yap**
1. HQ-R1. Hariç tutulan aralık alt ağın tamamı değil, sadece ilk on kullanılabilir adresidir: gateway'den başlar, onuncu adreste biter. İki ucu `degerlerim.md` içindeki "DHCP hariç tutulan aralıklar" satırlarına yazmıştın, oradan al:
```
ip dhcp excluded-address <ENG-GW> <Engineering'in 10. kullanılabilir adresi>
ip dhcp excluded-address <SALES-GW> <Sales'in 10. kullanılabilir adresi>
ip dhcp pool ENG-POOL
network <ENG-NET> <ENG-MASK>
default-router <ENG-GW>
dns-server <SRV1-IP>
domain-name company<N>.local
exit
ip dhcp pool SALES-POOL
network <SALES-NET> <SALES-MASK>
default-router <SALES-GW>
dns-server <SRV1-IP>
domain-name company<N>.local
exit
```

| Komut | Ne yapar, neden var |
|---|---|
| `ip dhcp excluded-address <ilk> <son>` | Bu aralığı dağıtma. Pool'dan önce yazılır ki ilk istekte bile bu adresler verilmesin. |
| `ip dhcp pool ENG-POOL` | Havuz oluşturur ve ayar moduna girer. `ENG-POOL` yönergedeki ad; `SALES-POOL` adını sen seçiyorsun. |
| `network` | Havuzun dağıtacağı ağ. Router bu satırla havuzu arayüzle eşleştirir. |
| `default-router`, `dns-server`, `domain-name` | PC'ye adresle birlikte verilecek default gateway, DNS sunucusu (SRV1) ve alan adı. |

2. PC1, PC2, PC3: **Desktop** > **IP Configuration** > **DHCP** seç. Birkaç saniye içinde alanlar dolar.

**Doğrula**
- Her PC'nin Command Prompt'unda `ipconfig /all`: adres kendi alt ağında ve hariç tutulan ilk on adresin dışında; maske, gateway ve DNS (`<SRV1-IP>`) doğru. Adres `169.254.` ile başlıyorsa DHCP cevap vermemiş demektir.
- HQ-R1'de `show ip dhcp binding`: üç satır, her satırda bir PC'ye verilen IP ve o PC'nin MAC adresi. `show running-config` içinde iki `ip dhcp excluded-address` satırı ve iki pool, her pool'un altında dört satır.
- Mülakat hazırlığı (yönergenin tavsiyesi): Simulation moduna geç, bir PC'yi Static yapıp tekrar DHCP'ye al, dört DHCP mesajını sırayla izle. Sonra aynı modda bir ping at, ping'den önce giden ARP request ve reply'ı izle.

**Anlat**
1. PC1 adresini alırken hangi dört mesaj gidip gelir, hangisini kim yollar?
2. İlk on adresi neden hariç tuttun?
3. PC3 hangi havuzdan adres aldı, router bunu nereden bildi? PC3'ün gateway'i ve DNS'i ne?

## B5 - Routing, DNS, HTTP ve doğrulamalar

**Kavram**
Router sadece kendi arayüzlerine bağlı ağları kendiliğinden bilir. HQ-R1, OPS'teki iki LAN'ı bilmez; OPS-R2 de HQ'dakileri. Default route (`0.0.0.0 0.0.0.0`) "tablomda olmayan her hedefi şu adrese yolla" demektir. Her sitenin tek çıkışı WAN hattı olduğu için birer default route yeter. Ping'in cevabı da geri dönmek zorunda, bu yüzden route iki router'da da olmalı. DNS adı IP adresine çevirir (A record: ad → IPv4 adresi). HTTP web sayfasını sunar. Tarayıcıya ad yazınca PC önce DNS'e sorar, aldığı adrese HTTP isteği yollar.

**Yap**
1. HQ-R1'de aşağıdaki komut. OPS-R2'de aynı komut, sondaki adres `<WAN-HQ>`.
```
ip route 0.0.0.0 0.0.0.0 <WAN-OPS>
```
   Biçim: `ip route <ağ> <maske> <sonraki router>`. Ağ ve maske sıfır olunca her hedefe uyar. Sonraki adres karşı router'ın WAN adresidir. Yönerge her router'da tam bir tane istiyor: yanlış yazdıysan düzeltmeden önce yanlış satırı başına `no` koyarak sil, yoksa iki route kalır.
2. SRV1 > **Services** > **DNS**: **DNS Service** `On`. Name `www.company<N>.local`, Type `A Record`, Address `<SRV1-IP>`, **Add**.
3. SRV1 > **Services** > **HTTP**: HTTP `On` olmalı (genelde açık gelir, kontrol et).

**Doğrula**
Dördü de rapora ekran görüntüsü olarak girer.

| Nereden | Ne yazarsın | Doğru sonuç |
|---|---|---|
| PC1 Command Prompt | `ping <SRV1-IP>` | `Reply from ...` satırları (ilk bir iki tanesi zaman aşımı olabilir, tekrar dene) |
| PC4 Command Prompt | `ping` + PC1'in `ipconfig` ile gördüğün adresi | `Reply from ...` |
| PC3 Command Prompt | `ssh -l admin <S1-SVI>` | `Password:` sorar, `cisco<N>` yazınca `S1-<N>>` prompt'u gelir |
| PC2 Web Browser | `http://www.company<N>.local` | Packet Tracer'ın hazır web sayfası açılır |

- Telnet reddi (W1'de bakılıyor): PC3'te `telnet <S1-SVI>`. Parola sorulmadan bağlantı kapanmalı (`[Connection to ... closed by foreign host]` benzeri bir satır). Aynı SSH ve Telnet testini router'lar için de bir kez yap: `<ENG-GW>` ve `<WAN-OPS>` adreslerine.
- İki router'da `show ip route`: `S*  0.0.0.0/0 ... via ...` satırı ve üstte `Gateway of last resort is ...`.

**Anlat**
1. Default route'u sadece HQ-R1'e yazsaydın PC1'den SRV1'e ping çalışır mıydı? Neden?
2. PC2 tarayıcıya adı yazdığında sırayla neler olur?
3. `show ip route` çıktısındaki `C`, `L` ve `S*` satırları ne anlatır?

## B6 - IPv6 dual stack

**Kavram**
Dual stack: aynı arayüzde IPv4 ve IPv6 yan yana çalışır, biri diğerini bozmaz. Her arayüze iki IPv6 adresi yazıyorsun: global unicast (`2001:DB8:<X>:...`, başka ağlara yönlendirilebilir) ve link-local (`FE80::...`, sadece o hatta geçerli). `ipv6 unicast-routing` router'ın IPv6 paketlerini iletmesini ve LAN'lara Router Advertisement (RA) yollamasını açar. PC'ler Automatic ayarında RA'daki /64 prefix'i alır, adresin geri kalanını kendi üretir, gateway olarak router'ın link-local adresini kullanır (SLAAC). PC4 ve SRV1'e adresi elle verirsin. Adreslerin nasıl oluştuğu `1-adresleme.md` A2'de.

**Yap**
1. HQ-R1:
```
ipv6 unicast-routing
interface g0/0/0
ipv6 address 2001:DB8:<X>:1::1/64
ipv6 address FE80::1 link-local
interface g0/0/1
ipv6 address 2001:DB8:<X>:2::1/64
ipv6 address FE80::1 link-local
interface g0/1/0
ipv6 address 2001:DB8:<X>:5::1/64
ipv6 address FE80::1 link-local
exit
ipv6 route ::/0 2001:DB8:<X>:5::2
```

| Komut | Ne yapar, neden var |
|---|---|
| `ipv6 unicast-routing` | IPv6 yönlendirmeyi ve RA göndermeyi açar. Bu olmadan SLAAC çalışmaz. |
| `ipv6 address .../64` | Arayüzün global unicast adresi. |
| `ipv6 address FE80::1 link-local` | Otomatik üretilen link-local adresin yerine elle verileni koyar. |
| `ipv6 route ::/0 ...` | IPv6 default route. `::/0` her hedefe uyar; sonraki adres karşı router'ın WAN IPv6 adresi. |

2. OPS-R2'de aynı yapı, şu değerlerle. Sonunda `ipv6 route ::/0 2001:DB8:<X>:5::1`.

| Arayüz | Global adres | Link-local |
|---|---|---|
| `g0/0/0` | `2001:DB8:<X>:3::1/64` | `FE80::2` |
| `g0/0/1` | `2001:DB8:<X>:4::1/64` | `FE80::2` |
| `g0/1/0` | `2001:DB8:<X>:5::2/64` | `FE80::2` |

3. PC1, PC2, PC3: **Desktop** > **IP Configuration** > IPv6 Configuration altında **Automatic** (bazı sürümlerde **Auto Config**). IPv4 tarafındaki DHCP seçimine dokunma.
4. PC4 ve SRV1: aynı pencerede IPv6 Configuration **Static**.

| Alan | PC4 | SRV1 |
|---|---|---|
| IPv6 Address / prefix | `2001:DB8:<X>:3::B` / `64` | `2001:DB8:<X>:4::A` / `64` |
| Default Gateway (eski sürümlerde IPv6 Gateway) | `FE80::2` | `FE80::2` |

   Yönerge gateway değerini yazmıyor ama gateway olmadan paket LAN'dan çıkamaz. `FE80::2`, OPS-R2'nin o LAN'daki link-local adresidir; SLAAC kullanan PC'lerin otomatik aldığı gateway de aynı türdendir.
5. SRV1'in aynı penceredeki **Link Local Address** alanında yazan adresi `degerlerim.md` A2 tablosuna geçir (rapor SRV1'in link-local adresini de istiyor).

**Doğrula**
- HQ-R1'de `show ipv6 interface brief` (rapora ekran görüntüsü): üç arayüz `[up/up]`, her birinin altında `FE80::1` ve kendi `2001:DB8:<X>:...` adresi. OPS-R2'de aynı komut: üç arayüzde `FE80::2` ve kendi adresleri.
- PC1 Command Prompt'unda `ipv6config`: `2001:DB8:<X>:1:` ile başlayan bir adres ve default gateway olarak `FE80::1`.
- PC1 Command Prompt'unda `ping 2001:DB8:<X>:4::A` (rapora ekran görüntüsü): `Reply from ...` gelmeli.

**Anlat**
1. `FE80::1` adresini HQ-R1'in üç arayüzüne birden nasıl verebildin?
2. PC1 IPv6 adresini ve gateway'ini nereden aldı? Ortada bir DHCP sunucusu var mı?
3. `ipv6 unicast-routing` yazmasaydın ne çalışmazdı?

## Kapanış

**Kaydet.** Ayar yaptığın her cihazda (HQ-R1, OPS-R2, S1, S2, S3, S4):
```
end
copy running-config startup-config
```
`Destination filename [startup-config]?` sorusuna Enter. Bu komut RAM'deki çalışan ayarı kalıcı belleğe yazar. Sonra File > Save ile dosyayı kaydet; adı `<öğrenci numaran>.pkt` olmalı. İkisi ayrı iştir: Packet Tracer dosyayı açarken cihazları startup-config ile başlatır. Kontrol: dosyayı kapatıp aç, hostname'ler ve adresler yerindeyse kayıt tamam.

**Config dosyaları.** HQ-R1, OPS-R2 ve S1'de `#` modunda:
```
show running-config
```
Çıktı `--More--` ile durdukça Space'e bas, `end` satırını görene kadar devam et. Çıktının tamamını fareyle seç, CLI sekmesinin altındaki **Copy** düğmesine bas (Cmd+C metni bozabiliyor), düz metin dosyasına yapıştır (TextEdit'te önce Format > Make Plain Text). Arada `--More--` kalıntısı kaldıysa sil. Dosya adları tam olarak `HQ-R1.txt`, `OPS-R2.txt`, `S1.txt`. Son değişiklikten sonra yeniden al.

**Rapora girecek ekran görüntüleri.** Liste `4-rapor-teslim.md` Bölüm 2'de.

**Takıldıysan**

| Belirti | Sebep |
|---|---|
| G0/1/0 var ama `ip address` kabul etmiyor | Takılan modül `NIM-ES2-4`, portları switch portu. B1 adım 2'ye dön. |
| `% Invalid input detected at '^' marker` | Yazım hatası ya da yanlış moddasın (`^` hatanın yerini gösterir). |
| `% ... overlaps with ...` | İki arayüzün ağları çakışıyor: maske ya da adres yanlış, Part A tablona dön. |
| `crypto key` ya da `ip ssh version 2` hata veriyor | Sıra yanlış: önce `hostname`, sonra `ip domain-name`, sonra anahtar, en son `ip ssh version 2`. |
| SSH cevap vermiyor (timeout) | S1'de `ip default-gateway` ya da SVI'de `no shutdown` eksik; ya da hedef adres yanlış. |
| Yanlış yazdığın satır config'te duruyor | `ip route`, `ipv6 route`, `ipv6 address .../64` ve `ip dhcp excluded-address` üstüne yazmaz, yenisini ekler. Yanlış satırı başına `no` koyup aynen yazarak sil. |
| PC adresi `169.254.` ile başlıyor | DHCP cevap vermedi: router arayüzü kapalı, pool'daki `network` satırı arayüzün ağına uymuyor ya da switch portu henüz turuncu. Düzeltince PC'yi Static'e alıp tekrar DHCP seç. |
| PC kendi gateway'ine ping atıyor, diğer siteye atamıyor | Default route iki router'dan birinde eksik ya da yanlış adrese gidiyor (`show ip route`). |
| Tarayıcıda `Host Name Unresolved` | PC'nin DNS adresi boş (pool'da `dns-server` eksik), DNS Service kapalı ya da A record adı hatalı. IP adresiyle açılıyorsa sorun DNS'tedir. |
| PC Automatic'te IPv6 adresi alamıyor | Router'da `ipv6 unicast-routing` yok ya da o arayüzde IPv6 adresi yok. Düzeltince PC'yi Static'e alıp tekrar Automatic seç. |
| IPv6 ping çalışmıyor, IPv4 çalışıyor | `ipv6 route` eksik ya da PC4 / SRV1'de IPv6 gateway boş. |

## Anlat cevapları

**B1**
1. Switch aynı ağdaki cihazları bağlar, router ağları birbirine bağlar. Beş ağ var: Engineering, Sales, Support, Server ve WAN.
2. PC, server ve router bir grup, switch ayrı grup. Aynı gruptan iki cihaz (router-router) cross-over, farklı gruptan iki cihaz (PC-switch, switch-router) straight-through ister. Her router üç ağa bağlanıyor, 4331'de kullanılabilen iki hazır port var; modülü ya da 2911'i kendi durumunla anlat.

**B2**
1. Telnet veriyi ve parolayı düz metin yollar, SSH şifreler. Önce: varsayılandan farklı hostname, domain name, RSA anahtarı, bir local kullanıcı; VTY'de `login local` ve `transport input ssh`.
2. `secret` hash'tir, geri çevrilemez. `password` düz metindir; `service password-encryption` onu sadece ilk bakışta okunmaz yapar, zayıf bir karıştırmadır.
3. IP adresi S1'e SSH ile ulaşmak için. Default gateway S1'in başka ağa cevap yollayabilmesi için; olmasa PC3'ten (Sales) SSH başarısız olur, aynı ağdaki PC1'den çalışırdı.

**B3**
1. HQ-R1'in G0/0/0 arayüzünde. PC1 kendi ağı dışındaki her hedefe giden paketi oraya yollar.
2. Arayüz elle kapalı (`shutdown`). Arayüze girip `no shutdown` yazarsın.

**B4**
1. Discover (PC, broadcast), Offer (HQ-R1), Request (PC), Acknowledge (HQ-R1).
2. O adresler elle verilen cihazlar için: router arayüzü, S1'in SVI'si. DHCP aynı adresi bir PC'ye verirse çakışma olur.
3. `SALES-POOL`. İstek G0/0/1'den geldi, o arayüzün ağı bu pool'un `network` satırıyla eşleşiyor. Gateway ve DNS: kendi değerinle cevapla.

**B5**
1. Çalışmazdı. İstek SRV1'e ulaşır ama OPS-R2 cevabı HQ ağına nasıl yollayacağını bilmediği için atar.
2. PC2, DNS sunucusuna (SRV1) adı sorar, A record'dan IP adresini alır, o adrese TCP bağlantısı kurar (port 80), HTTP isteğini yollar, sayfa gelir.
3. `C` doğrudan bağlı ağ, `L` router'ın o arayüzdeki kendi adresi, `S*` elle yazılmış static default route.

**B6**
1. Link-local adres sadece kendi hattında geçerlidir ve router onu iletmez. Üç arayüz üç ayrı hat olduğu için çakışmaz.
2. Prefix'i HQ-R1'in Router Advertisement mesajından aldı, adresin geri kalanını kendi üretti; gateway, RA'yı yollayan router'ın link-local adresi. DHCP sunucusu yok (SLAAC).
3. Router IPv6 paketlerini iletmez ve RA yollamaz: PC'ler adres alamaz, siteler arası IPv6 ping çalışmaz.
