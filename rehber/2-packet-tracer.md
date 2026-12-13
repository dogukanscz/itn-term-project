# 2 - Packet Tracer (Part B)

Yönergenin B1-B6 adımlarını sırayla yaparsın. Bu sayfadaki bütün adresler ve adlar senin değerlerindir (N = 84, X = 184, kaynak `degerlerim.md`); komutları olduğu gibi yazarsın. Her komut bloğunun üstünde hangi cihazda ve hangi modda başladığın yazar, altındaki tablo bloğun her satırını sırayla açıklar. Kavramların uzun hali `0-temeller.md` içinde.

Mod, cihazın içinde bulunduğun yerdir. Prompt'un (satır başındaki yazı) sonundan anlaşılır:

| Prompt'un sonu | Neresi | Buradan ne yazılır |
|---|---|---|
| `>` | Giriş. Yalnız bakılır. | `enable` ile `#` moduna geçilir |
| `#` | Yönetici modu. `show` komutları ve kaydetme burada. | `configure terminal` ile ayar moduna geçilir |
| `(config)#` | Cihazın genel ayarları. | Ayar komutları |
| `(config-if)#`, `(config-line)#`, `(dhcp-config)#` | Bir portun, bir giriş hattının ya da bir DHCP havuzunun içi. | `exit` bir üst moda, `end` doğrudan `#` moduna çıkarır |

CLI ekranında karşına çıkacaklar:

| Ekranda | Ne yaparsın |
|---|---|
| `Would you like to enter the initial configuration dialog?` (router ilk açılışta) | `no` yaz. |
| `Press RETURN to get started` | Enter'a bas. |
| `Password:` | Parolayı yaz, Enter'a bas; yazarken ekranda hiçbir şey görünmez. B2'den sonra HQ-R1, OPS-R2 ve S1 oturum kapanınca (örneğin dosyayı yeniden açınca) önce `cisco` parolasını, `enable` yazınca `class` parolasını sorar. |
| `--More--` | Uzun çıktı durdu. Space devam ettirir, `q` çıkar. |
| `%LINK-...`, `%LINEPROTO-...`, `%SYS-...` ile başlayan satırlar | Bilgi mesajıdır (örneğin port açıldı). Yazdığın komut bozulmaz; Enter'a bas, devam et. |

## B1 - Topoloji

**Kavram**
- Switch aynı ağdaki cihazları birbirine bağlar. Router farklı ağları birbirine bağlar.
- Router'ın her portu (CLI'daki adıyla interface, arayüz) ayrı bir ağdır. Her router iki LAN'a (yerel ağ) ve WAN'a (iki siteyi bağlayan hat) baktığı için üç port ister.
- Kablo kuralı: PC, server ve router bir grup, switch ayrı grup. Farklı gruptan iki cihaz Copper Straight-Through (düz kablo), aynı gruptan iki cihaz Copper Cross-Over (çapraz kablo) ister.

**Yap**
1. Yeni dosya aç, hemen File > Save As ile `<öğrenci numaran>.pkt` adıyla kaydet.
2. Çalışma alanına iki **2911** router koy (Network Devices > Routers). Modül takılmaz; üç hazır portu var: `G0/0`, `G0/1`, `G0/2`.
   Neden 2911 (rapor ve mülakat için): Packet Tracer 9.0.1'de ISR 4331'e takılabilen NIM modülleri yalnız seri port (`NIM-2T`) ya da switch portu (`NIM-ES2-4`) veriyor; yönergenin istediği, IP adresi alabilen `G0/1/0` portu bir NIM ile oluşturulamıyor. Yönerge bu durumda asistana haber verip Cisco 2911 kullanmaya izin veriyor. Asistana haber ver, raporda da şu eşlemeyi yaz:

| Yönergedeki ad | 2911'de | Bağlandığı ağ |
|---|---|---|
| `G0/0/0` | `G0/0` | birinci LAN (HQ'da Engineering, OPS'ta Support) |
| `G0/0/1` | `G0/1` | ikinci LAN (HQ'da Sales, OPS'ta Server) |
| `G0/1/0` | `G0/2` | WAN |

3. Kalan cihazları koy: dört **2960** switch, dört **PC**, bir **Server**. HQ solda, OPS sağda.
4. Her cihazı tıkla, **Config** sekmesi > **Display Name** alanına adını yaz: `HQ-R1-84`, `OPS-R2-84`, `S1-84`, `S2-84`, `S3-84`, `S4-84`, `PC1`, `PC2`, `PC3`, `PC4`, `SRV1`. Çalışma alanında ve topoloji ekran görüntüsünde bu ad görünür. PC'lerde ve server'da ad yalnız buradan verilir.
5. Kabloları tak. Connections altından kablo tipini kendin seç, iki uçta portu kendin seç ("Automatically Choose Connection Type" kullanma). PC ve server'da port `FastEthernet0`. Switch tarafında port serbest (örnek: PC'ler switch'in `FastEthernet0/1` portundan başlar, router'a giden kablo switch'in kendi `GigabitEthernet0/1` portuna girer); seçtiğini not al. Aşağıdaki tabloda yazan `G0/0`, `G0/1`, `G0/2` router'ın portlarıdır, switch'in değil.

| Bağlantı | Kablo |
|---|---|
| PC1 - S1, PC2 - S1, PC3 - S2, PC4 - S3, SRV1 - S4 | Copper Straight-Through |
| S1 - HQ-R1 `G0/0`, S2 - HQ-R1 `G0/1`, S3 - OPS-R2 `G0/0`, S4 - OPS-R2 `G0/1` | Copper Straight-Through |
| HQ-R1 `G0/2` - OPS-R2 `G0/2` | Copper Cross-Over |

6. Altı ağ cihazına CLI'dan ad ver. Her cihazda **CLI** sekmesini aç, önce o cihazın üç satırını, hemen ardından en alttaki Kaydet bloğunu yaz. Adım 4'te Config sekmesini açtığın için prompt `Router(config)#` (switch'te `Switch(config)#`) olabilir; Packet Tracer o sekmede `enable` ve `configure terminal` satırlarını kendisi yazabiliyor. Prompt öyleyse bu iki satırı atla, yalnız `hostname` satırını yaz.

**HQ-R1**, başlangıç `Router>`:
```
enable
configure terminal
hostname HQ-R1-84
```
**OPS-R2**, başlangıç `Router>`:
```
enable
configure terminal
hostname OPS-R2-84
```
**S1**, başlangıç `Switch>`:
```
enable
configure terminal
hostname S1-84
```
**S2**, başlangıç `Switch>`:
```
enable
configure terminal
hostname S2-84
```
**S3**, başlangıç `Switch>`:
```
enable
configure terminal
hostname S3-84
```
**S4**, başlangıç `Switch>`:
```
enable
configure terminal
hostname S4-84
```
Altı bloğun satırları (ilk ikisi her cihazda aynı, üçüncüsü cihazın kendi adı):

| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `enable` | `>` modundan `#` moduna (yönetici modu) geçer. | Ayar moduna yalnız `#` modundan girilir. |
| `configure terminal` | `(config)#` moduna, cihazın genel ayarlarına girer. | `hostname` gibi ayar komutları yalnız burada yazılır. |
| `hostname HQ-R1-84` | Cihazın adını ve prompt'u `HQ-R1-84` yapar. | B1 ve B2: her cihazın adı `-84` ile biter. |
| `hostname OPS-R2-84` | Adı ve prompt'u `OPS-R2-84` yapar. | B1 ve B2: OPS router'ının adı. |
| `hostname S1-84` | Adı ve prompt'u `S1-84` yapar. | B1 ve B2. B2'deki SSH anahtarının adı da bu addan üretilir. |
| `hostname S2-84` | Adı ve prompt'u `S2-84` yapar. | B2: S2, S3 ve S4 için istenen tek ayar hostname. |
| `hostname S3-84` | Adı ve prompt'u `S3-84` yapar. | B1: ad `-84` ile biter. |
| `hostname S4-84` | Adı ve prompt'u `S4-84` yapar. | B1: ad `-84` ile biter. |

**Kaydet bloğu**, altı cihazda aynı iki satır, başlangıç herhangi bir ayar modu (burada `(config)#`). `Destination filename [startup-config]?` sorusuna Enter'a bas:
```
end
copy running-config startup-config
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `end` | Hangi ayar modunda olursan ol `#` moduna döner. | `copy` yalnız `#` modunda yazılır. |
| `copy running-config startup-config` | Çalışan ayarı (running-config, RAM'de) kalıcı belleğe (startup-config) yazar. | B2: ayar yapılan her cihazda kaydet. Kaydetmezsen cihaz kapanıp açılınca ayar gider. |

7. Üst araç çubuğundan **Place Note** (kısayol N) seç, HQ tarafına tıkla, `HQ site` yaz. Aynısını `OPS site` için yap. Sonra File > Save. Sonraki her aşamanın sonunda da önce cihazlarda Kaydet, sonra File > Save.

**Doğrula**
- Her router'da `show ip interface brief`: `GigabitEthernet0/0`, `GigabitEthernet0/1` ve `GigabitEthernet0/2` satırları olmalı. Hepsi şimdilik `unassigned` ve `administratively down`, normal. `Vlan1` satırı da çıkarsa yok say.
- Link ışıkları: PC-switch hatlarında switch ucu yaklaşık 30 saniye turuncu kalır, sonra yeşil olur (switch portu açmadan önce döngü kontrolü yapar). Router'a giden hatlar şimdilik kırmızıdır, çünkü router portları kapalı gelir; B3'te açacaksın.

**Anlat** (cevaplar sayfanın sonunda): 1. Bu topolojide neden hem switch hem router var, kaç ağ var? 2. WAN hattında neden cross-over, diğerlerinde neden straight-through? Neden 2911, üçüncü port ne için?

## B2 - Temel güvenlik ve SSH (HQ-R1, OPS-R2, S1)

**Kavram**
- Cihaza iki kapıdan girilir: console (cihazın yanından, kabloyla) ve VTY hatları (ağ üzerinden, uzaktan). Ayar yapmak için bir kilit daha var: `enable`.
- Uzaktan girişte Telnet her şeyi, parolayı da, düz metin yollar; SSH şifreler.
- `secret` ile yazılan parola hash'lenir (geri çevrilemeyen özet); `password` ile yazılan düz metin kalır.
- Switch portlarına IP verilmez; switch'e uzaktan ulaşmak için sanal bir arayüze (SVI, `interface vlan 1`) IP adresi verilir.

**Yap.** Adım 1 ve 2'nin satırları üç cihazda harfi harfine aynıdır. Sıra: HQ-R1'de adım 1, 2, 4; OPS-R2'de 1, 2, 4; S1'de 1, 2, 3, 4.
1. **HQ-R1, OPS-R2, S1**, başlangıç `#`. Banner ve parolalar:
```
configure terminal
banner motd #Authorized access only — TechPark 84#
enable secret class
service password-encryption
line console 0
password cisco
login
exit
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | Aşağıdaki ayarlar orada yazılır. |
| `banner motd #Authorized access only — TechPark 84#` | Girişte gösterilen uyarı metnini koyar; iki `#` metnin başını ve sonunu işaretler, bu yüzden `#` metnin içinde geçmeyen bir karakter olmalı. | B2: banner'da bu metin yazmalı. |
| `enable secret class` | `>` modundan `#` moduna geçiş parolasını `class` yapar, hash'li saklar. | Parametre tablosu: enable secret `class`. Olmazsa cihaza giren herkes ayar değiştirir. |
| `service password-encryption` | Config'teki düz metin parolaları okunmaz yapar. | B2 istiyor. Console ve VTY `password` satırlarını gizler. |
| `line console 0` | Console hattının içine girer (`(config-line)#`). | Console parolası hattın içinde yazılır. |
| `password cisco` | Console parolasını `cisco` yapar. | Parametre tablosu: console parolası `cisco`. |
| `login` | Girişte bu parolayı sordurur. | B2: "with login". `login` olmazsa parola yazılı olsa da sorulmaz. |
| `exit` | Bir üst moda çıkar: console hattından `(config)#` moduna döner. | Adım 2 `(config)#` modunda başlar. |

   Banner'daki uzun çizgi (—) yönergedeki metinde var; Mac'te Option+Shift+- ile yazılır ya da yönergeden kopyalanır. Banner satırını adım 4'ten sonra Doğrula'da kontrol edeceksin. Çizgi yoksa ya da bozuksa: `configure terminal`, banner satırını normal tire (-) ile yeniden yaz (eskisinin üstüne yazar), sonra adım 4'teki Kaydet; raporda bir cümleyle belirt.

2. **HQ-R1, OPS-R2, S1**, başlangıç `(config)#`. SSH:
```
ip domain-name company84.local
crypto key generate rsa general-keys modulus 1024
ip ssh version 2
username admin secret cisco84
line vty 0 4
password cisco
login local
transport input ssh
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `ip domain-name company84.local` | Cihazın alan adını (domain name) ayarlar. | B2 istiyor. RSA anahtarının adı hostname + alan adıdır; bu olmadan anahtar üretilmez. |
| `crypto key generate rsa general-keys modulus 1024` | 1024 bitlik RSA anahtar çifti (şifreleme anahtarı) üretir. | B2: RSA 1024 bit. SSH şifrelemeyi bu anahtarla yapar; anahtar yoksa SSH açılmaz. |
| `ip ssh version 2` | Yalnız SSH sürüm 2'yi kabul eder. | B2: "SSH version 2". Anahtardan sonra yazılır; önce yazarsan `Please create RSA keys ...` uyarısı çıkar. |
| `username admin secret cisco84` | Cihazın kendi kullanıcı listesine `admin` kullanıcısını ekler; parolası hash'li saklanır. | Parametre tablosu: `admin` / `cisco84`. SSH kullanıcı adı ister. |
| `line vty 0 4` | Beş uzak bağlantı hattının (0-4) içine girer. | B2: "VTY lines 0-4". Uzaktan giriş bu hatlardan olur. |
| `password cisco` | VTY hat parolasını `cisco` yapar. | Parametre tablosu: VTY parolası `cisco`. `login local` varken sorulmaz, tabloya uymak için durur. |
| `login local` | Uzak girişte kullanıcı adını ve parolayı cihazın kendi listesinden sorar. | B2: "login local". Olmazsa girişte `admin` kullanıcısı sorulmaz. |
| `transport input ssh` | Bu hatlardan yalnız SSH kabul eder. | B2: Telnet reddedilmeli. |

3. **Yalnız S1**, başlangıç `S1-84(config-line)#` (adım 2'nin bittiği yer). Yönetim adresi:
```
exit
interface vlan 1
ip address 192.168.84.2 255.255.255.192
no shutdown
exit
ip default-gateway 192.168.84.1
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `exit` | VTY hatlarından `(config)#` moduna döner. | `interface` komutu oradan yazılır. |
| `interface vlan 1` | Switch'in sanal yönetim arayüzünün (SVI) içine girer (`(config-if)#`). | B2: "interface VLAN 1". VLAN, switch portlarının oluşturduğu gruptur; ayar yapmadıysan tek grup vardır (VLAN 1) ve bütün portlar ondadır. |
| `ip address 192.168.84.2 255.255.255.192` | S1'e Engineering ağının ikinci kullanılabilir adresini verir (/26). | B2 istiyor. PC3'ten SSH bu adrese yapılır. |
| `no shutdown` | Arayüzü açar. | SVI kapalı gelir; açmazsan adres çalışmaz. |
| `exit` | `(config)#` moduna döner. | `ip default-gateway` arayüzün değil, cihazın genel ayarıdır. |
| `ip default-gateway 192.168.84.1` | S1 başka ağa giden paketi HQ-R1'in `G0/0` adresine (ağdan çıkış kapısı) teslim eder. | B2: "correct default gateway". Olmazsa başka ağdaki PC3'e cevap dönemez, SSH çalışmaz. |

4. **Kaydet** (üç cihazda): `end` (`#` moduna döner), sonra `copy running-config startup-config` (ayarı kalıcı belleğe yazar), soruya Enter.

**Doğrula**
- `show running-config`: `enable secret 5 ...` ve `username admin secret 5 ...` (hash), console ve VTY altında `password 7 ...` (şifrelenmiş), banner satırı (iki ucundaki `^C`, yazdığın `#` işaretinin config'teki gösterimidir), VTY altında `login local` ve `transport input ssh`.
- `show ip ssh`: `SSH Enabled - version 2.0` yazmalı.
- CLI'da `exit` yaz, `Press RETURN to get started` çıkınca Enter'a bas: banner görünmeli, console parolası sorulmalı (`cisco`), `enable` yazınca `class` sorulmalı.
- S1'de `show ip interface brief`: `Vlan1` satırında `192.168.84.2`, durum `up` / `up`. SSH ve Telnet testi B5'te; önce PC'lerin adres alması gerekiyor.

**Anlat** (cevaplar sonda): 1. SSH neden Telnet'ten güvenli, SSH'ı açmadan önce cihazda neler ayarlı olmalı? 2. `enable secret` ile `password` + `service password-encryption` arasındaki fark ne? 3. S1'e neden IP adresi ve default gateway verdin, gateway olmasa hangi test başarısız olurdu?

## B3 - IPv4 arayüz adresleri

**Kavram**
- Router'ın bir LAN'a bakan portu o LAN'ın default gateway'idir. Adresi A1 tablosundaki ilk kullanılabilir adrestir.
- Router portları kapalı gelir, `no shutdown` ile açılır.
- `description` yalnız bir etikettir; trafiği etkilemez, config'i okuyana portun nereye gittiğini söyler.
- PC4 ve SRV1'e adres elle (static) verilir. Server'ın adresi değişmemeli, çünkü DNS kaydı ve DHCP'nin dağıttığı DNS adresi onu gösterir.

**Yap**
1. **HQ-R1**, başlangıç `HQ-R1-84#`. İki LAN portu:
```
configure terminal
interface g0/0
description Link to Engineering LAN
ip address 192.168.84.1 255.255.255.192
no shutdown
interface g0/1
description Link to Sales LAN
ip address 192.168.84.65 255.255.255.224
no shutdown
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | `interface` komutu oradan yazılır. |
| `interface g0/0` | `G0/0` portunun içine girer (`(config-if)#`). | Engineering LAN (S1) bu porta bağlı; adres portun içinde yazılır. |
| `description Link to Engineering LAN` | Porta etiket yazar. | B3: her arayüze anlamlı bir description. |
| `ip address 192.168.84.1 255.255.255.192` | Porta Engineering'in ilk kullanılabilir adresini ve /26 maskesini verir. | B3 ve A1. Bu adres PC1 ve PC2'nin default gateway'idir. |
| `no shutdown` | Portu açar. | B3: arayüzler up olmalı. Router portu kapalı gelir. |
| `interface g0/1` | `G0/1` portuna geçer; bir porttan diğerine `exit` yazmadan geçilir. | Sales LAN (S2) bu porta bağlı. |
| `description Link to Sales LAN` | Porta etiket yazar. | B3: description. |
| `ip address 192.168.84.65 255.255.255.224` | Porta Sales'in ilk kullanılabilir adresini ve /27 maskesini verir. | B3 ve A1. Bu adres PC3'ün default gateway'idir. |
| `no shutdown` | Portu açar. | Kapalı portta adres çalışmaz, S2'ye giden hat kırmızı kalır. |

2. **HQ-R1**, başlangıç `HQ-R1-84(config-if)#`. WAN portu:
```
interface g0/2
description WAN link to OPS-R2
ip address 192.168.84.129 255.255.255.252
no shutdown
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `interface g0/2` | `G0/2` portuna geçer. | WAN kablosu bu porta takılı. |
| `description WAN link to OPS-R2` | Porta etiket yazar. | B3: description. |
| `ip address 192.168.84.129 255.255.255.252` | Porta WAN ağının ilk kullanılabilir adresini ve /30 maskesini verir. | A1: WAN'da HQ-R1 ilk adresi alır. |
| `no shutdown` | Portu açar. | İki ucu da açılmadan WAN hattı up olmaz. |

3. **OPS-R2**, başlangıç `OPS-R2-84#`. İki LAN portu:
```
configure terminal
interface g0/0
description Link to Support LAN
ip address 192.168.84.97 255.255.255.240
no shutdown
interface g0/1
description Link to Server LAN
ip address 192.168.84.113 255.255.255.240
no shutdown
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | `interface` komutu oradan yazılır. |
| `interface g0/0` | `G0/0` portunun içine girer. | Support LAN (S3) bu porta bağlı. |
| `description Link to Support LAN` | Porta etiket yazar. | B3: description. |
| `ip address 192.168.84.97 255.255.255.240` | Porta Support'un ilk kullanılabilir adresini ve /28 maskesini verir. | B3 ve A1. Bu adres PC4'ün default gateway'idir. |
| `no shutdown` | Portu açar. | B3: arayüzler up olmalı. |
| `interface g0/1` | `G0/1` portuna geçer. | Server LAN (S4) bu porta bağlı. |
| `description Link to Server LAN` | Porta etiket yazar. | B3: description. |
| `ip address 192.168.84.113 255.255.255.240` | Porta Server ağının ilk kullanılabilir adresini ve /28 maskesini verir. | B3 ve A1. Bu adres SRV1'in default gateway'idir. |
| `no shutdown` | Portu açar. | Kapalı portta SRV1'e ulaşılamaz. |

4. **OPS-R2**, başlangıç `OPS-R2-84(config-if)#`. WAN portu:
```
interface g0/2
description WAN link to HQ-R1
ip address 192.168.84.130 255.255.255.252
no shutdown
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `interface g0/2` | `G0/2` portuna geçer. | WAN kablosunun OPS ucu bu portta. |
| `description WAN link to HQ-R1` | Porta etiket yazar. | B3: description. |
| `ip address 192.168.84.130 255.255.255.252` | Porta WAN ağının ikinci kullanılabilir adresini ve /30 maskesini verir. | A1: WAN'da OPS-R2 ikinci adresi alır. |
| `no shutdown` | Portu açar. | WAN hattı ancak şimdi up olur. |

5. **Kaydet** (iki router'da): `end` (`#` moduna döner), sonra `copy running-config startup-config` (kalıcı belleğe yazar), soruya Enter.
6. PC4 ve SRV1: **Desktop** > **IP Configuration** > **Static**. B3'e göre ikisi de kendi ağının son kullanılabilir adresini alır, DNS sunucusu SRV1'dir.

| Alan | PC4 | SRV1 |
|---|---|---|
| IPv4 Address | `192.168.84.110` | `192.168.84.126` |
| Subnet Mask | `255.255.255.240` | `255.255.255.240` |
| Default Gateway | `192.168.84.97` | `192.168.84.113` |
| DNS Server | `192.168.84.126` | `192.168.84.126` |

**Doğrula**
- İki router'da `show ip interface brief`: üç portta yukarıdaki adres, Status `up`, Protocol `up`. Bütün link ışıkları yeşil. Maske bu çıktıda görünmez; `show running-config` içindeki `ip address` satırlarından kontrol et.
- PC4'ün **Command Prompt**'unda `ping 192.168.84.97`, SRV1'de `ping 192.168.84.113`: `Reply from ...` gelmeli. İlk ping zaman aşımına uğrayabilir (önce ARP ile karşı cihazın MAC adresi bulunur), normal. Diğer siteye ping henüz çalışmaz, route yok (B5).

**Anlat** (cevaplar sonda): 1. `192.168.84.1` adresi hangi cihazın hangi portunda, PC1 onu ne için kullanır? 2. `show ip interface brief` çıktısında `administratively down` görürsen ne anlarsın, ne yaparsın?

## B4 - DHCP (HQ-R1)

**Kavram**
- DHCP, PC'ye IP adresi, maske, default gateway, DNS sunucusu ve domain name'i otomatik verir. Dört mesajla çalışır: Discover, Offer, Request, Acknowledge.
- PC'nin ilk mesajı broadcast'tir (ağdaki herkese giden duyuru), router'dan öteye geçmez. HQ-R1 iki HQ LAN'ına doğrudan bağlı olduğu için ikisine de sunucu olabilir.
- Pool, dağıtılacak adres havuzudur. Router isteğin geldiği portun ağına uyan pool'dan adres verir.
- Her ağın ilk on adresi dağıtılmaz: router portu ve S1 gibi elle adres verilen cihazlar içindir. DHCP bunları bir PC'ye verirse adres çakışır.

**Yap**
1. **HQ-R1**, başlangıç `HQ-R1-84#`. Engineering LAN'ı için DHCP:
```
configure terminal
ip dhcp excluded-address 192.168.84.1 192.168.84.10
ip dhcp pool ENG-POOL
network 192.168.84.0 255.255.255.192
default-router 192.168.84.1
dns-server 192.168.84.126
domain-name company84.local
exit
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | DHCP ayarları oradan yazılır. |
| `ip dhcp excluded-address 192.168.84.1 192.168.84.10` | Engineering'in ilk on adresini dağıtım dışı bırakır. | B4: her pool ilk on adresi hariç tutar. `.1` router'da, `.2` S1'de; dağıtılırsa çakışır. Pool'dan önce yazılır ki ilk istekte bile bu adresler verilmesin. |
| `ip dhcp pool ENG-POOL` | `ENG-POOL` adlı havuzu açar, içine girer (`(dhcp-config)#`). | B4: Engineering için bir pool. Ad yönergedeki örnekten. |
| `network 192.168.84.0 255.255.255.192` | Havuzun dağıtacağı ağı söyler (Engineering, /26). | Router bu satırla havuzu `G0/0` portuyla eşleştirir; yanlışsa PC1 ve PC2 adres alamaz. |
| `default-router 192.168.84.1` | PC'ye verilecek default gateway'i yazar. | B4: doğru gateway. Olmazsa PC kendi ağından çıkamaz. |
| `dns-server 192.168.84.126` | PC'ye verilecek DNS sunucusunu (SRV1) yazar. | B4 istiyor. Olmazsa PC2 `www.company84.local` adını çözemez. |
| `domain-name company84.local` | PC'ye verilecek alan adını yazar. | B4 istiyor. |
| `exit` | `(config)#` moduna döner. | Adım 2 oradan devam eder. |

2. **HQ-R1**, başlangıç `HQ-R1-84(config)#`. Sales LAN'ı için DHCP:
```
ip dhcp excluded-address 192.168.84.65 192.168.84.74
ip dhcp pool SALES-POOL
network 192.168.84.64 255.255.255.224
default-router 192.168.84.65
dns-server 192.168.84.126
domain-name company84.local
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `ip dhcp excluded-address 192.168.84.65 192.168.84.74` | Sales'in ilk on adresini dağıtım dışı bırakır. | B4: ilk on adres hariç. `.65` router portunun adresi. |
| `ip dhcp pool SALES-POOL` | `SALES-POOL` adlı havuzu açar, içine girer. | B4: Sales için ayrı bir pool. Bu adı sen seçtin, yönerge ad vermiyor. |
| `network 192.168.84.64 255.255.255.224` | Havuzun dağıtacağı ağı söyler (Sales, /27). | Havuzu `G0/1` portuyla eşleştirir; PC3 buradan adres alır. |
| `default-router 192.168.84.65` | PC3'e verilecek default gateway'i yazar. | B4: doğru gateway, yani HQ-R1'in `G0/1` adresi. |
| `dns-server 192.168.84.126` | PC3'e verilecek DNS sunucusunu (SRV1) yazar. | B4 istiyor. |
| `domain-name company84.local` | PC3'e verilecek alan adını yazar. | B4 istiyor. |

3. **Kaydet** (HQ-R1): `end` (`#` moduna döner), sonra `copy running-config startup-config` (kalıcı belleğe yazar), soruya Enter.
4. PC1, PC2, PC3: **Desktop** > **IP Configuration** > **DHCP** seç. Birkaç saniye içinde alanlar dolar.

**Doğrula**
- Her PC'nin Command Prompt'unda `ipconfig /all`: PC1 ve PC2 `192.168.84.11` ile `192.168.84.62` arasında, PC3 `192.168.84.75` ile `192.168.84.94` arasında bir adres almış olmalı. Maske ve gateway PC1 ve PC2'de `255.255.255.192` ve `192.168.84.1`, PC3'te `255.255.255.224` ve `192.168.84.65`; DNS hepsinde `192.168.84.126`. Adres `169.254.` ile başlıyorsa DHCP cevap vermemiş demektir.
- HQ-R1'de `show ip dhcp binding`: üç satır, her satırda bir PC'ye verilen IP ve o PC'nin MAC adresi. `show running-config` içinde iki `ip dhcp excluded-address` satırı ve iki pool, her pool'un altında dört satır.
- Mülakat hazırlığı (yönergenin tavsiyesi): Simulation moduna geç, bir PC'yi Static yapıp tekrar DHCP'ye al, dört DHCP mesajını sırayla izle. Sonra aynı modda bir ping at, ping'den önce giden ARP request ve reply'ı izle. Bitince sağ alttan **Realtime** moduna dön; Simulation'da kalırsan B5'teki ping ve SSH ilerlemez.

**Anlat** (cevaplar sonda): 1. PC1 adresini alırken hangi dört mesaj gidip gelir, hangisini kim yollar? 2. İlk on adresi neden hariç tuttun? 3. PC3 hangi havuzdan adres aldı, router bunu nereden bildi, PC3'ün gateway'i ve DNS'i ne?

## B5 - Routing, DNS, HTTP ve doğrulamalar

**Kavram**
- Router yalnız kendi portlarına bağlı ağları kendiliğinden bilir. HQ-R1 OPS'taki iki LAN'ı, OPS-R2 HQ'daki iki LAN'ı bilmez.
- Default route "tablomda olmayan her hedefi şu adrese yolla" demektir. Her sitenin tek çıkışı WAN hattı olduğu için birer tane yeter.
- Ping'in cevabı da geri dönmek zorunda; bu yüzden route iki router'da da olmalı.
- DNS adı IP adresine çevirir (A record: ad → IPv4 adresi), HTTP web sayfasını sunar. PC önce DNS'e sorar, aldığı adrese HTTP isteği yollar.

**Yap**
1. **HQ-R1**, başlangıç `HQ-R1-84#`:
```
configure terminal
ip route 0.0.0.0 0.0.0.0 192.168.84.130
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | Route oradan yazılır. |
| `ip route 0.0.0.0 0.0.0.0 192.168.84.130` | Default route yazar: ağ ve maske sıfır olunca her hedefe uyar, paket OPS-R2'nin WAN adresine yollanır. | B5: her router'da tam bir default route. Olmazsa HQ-R1, Support ve Server ağlarına giden paketi atar. |

2. **OPS-R2**, başlangıç `OPS-R2-84#`:
```
configure terminal
ip route 0.0.0.0 0.0.0.0 192.168.84.129
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | Route oradan yazılır. |
| `ip route 0.0.0.0 0.0.0.0 192.168.84.129` | Default route yazar: bilinmeyen her hedef HQ-R1'in WAN adresine yollanır. | B5. Olmazsa OPS-R2, HQ'dan gelen ping'in cevabını geri yollayamaz. |

3. Yönerge her router'da tam bir default route istiyor. Yanlış yazdıysan önce yanlış satırı başına `no` koyup aynen yazarak sil, yoksa iki route kalır.
4. **Kaydet** (iki router'da): `end` (`#` moduna döner), sonra `copy running-config startup-config` (kalıcı belleğe yazar), soruya Enter.
5. SRV1 > **Services** > **DNS**: **DNS Service** `On`. Name `www.company84.local`, Type `A Record`, Address `192.168.84.126`, **Add**.
6. SRV1 > **Services** > **HTTP**: HTTP `On` olmalı (genelde açık gelir, kontrol et).

**Doğrula.** Tablodaki dördü de rapora ekran görüntüsü olarak girer.

| Nereden | Ne yazarsın | Doğru sonuç |
|---|---|---|
| PC1 Command Prompt | `ping 192.168.84.126` | `Reply from ...` satırları (ilk bir iki tanesi zaman aşımı olabilir, tekrar dene) |
| PC4 Command Prompt | `ping` + PC1'in `ipconfig` ile gördüğün adresi | `Reply from ...` |
| PC3 Command Prompt | `ssh -l admin 192.168.84.2` | `Password:` sorar, `cisco84` yazınca `S1-84>` prompt'u gelir. Ekran görüntüsünü al, sonra `exit` yaz; `C:\>` satırına dönersin |
| PC2 Web Browser | `http://www.company84.local` | Packet Tracer'ın hazır web sayfası açılır |

- Telnet reddi (puan tablosundaki W1 maddesi buna bakıyor): PC3'te `telnet 192.168.84.2`. Parola sorulmadan bağlantı kapanmalı (`[Connection to ... closed by foreign host]` benzeri bir satır). Aynı SSH ve Telnet testini router'lar için de bir kez yap: `192.168.84.1` ve `192.168.84.130` adreslerine; SSH ile her girişten sonra `exit` yaz.
- İki router'da `show ip route`: üstte `Gateway of last resort is ...`, altta `S*  0.0.0.0/0 ... via ...` satırı (HQ-R1'de `via 192.168.84.130`, OPS-R2'de `via 192.168.84.129`).

**Anlat** (cevaplar sonda): 1. Default route'u yalnız HQ-R1'e yazsaydın PC1'den SRV1'e ping çalışır mıydı, neden? 2. PC2 tarayıcıya adı yazdığında sırayla neler olur? 3. `show ip route` çıktısındaki `C`, `L` ve `S*` satırları ne anlatır?

## B6 - IPv6 dual stack

**Kavram**
- Dual stack: aynı portta IPv4 ve IPv6 yan yana çalışır, biri diğerini bozmaz.
- Her porta iki IPv6 adresi yazılır: global unicast (`2001:DB8:184:...`, başka ağlara yönlendirilir) ve link-local (`FE80::...`, yalnız o hatta geçerli). Adreslerin nasıl oluştuğu `1-adresleme.md` A2'de.
- `ipv6 unicast-routing` router'ın IPv6 paketlerini iletmesini ve LAN'lara RA (Router Advertisement; ağın prefix'ini, yani adresin ağ kısmını duyuran mesaj) yollamasını açar.
- SLAAC: PC, RA'daki /64 prefix'i alır, adresin gerisini kendi üretir, gateway olarak router'ın link-local adresini kullanır.

**Yap**
1. **HQ-R1**, başlangıç `HQ-R1-84#`. IPv6'yı aç, iki LAN portu:
```
configure terminal
ipv6 unicast-routing
interface g0/0
ipv6 address 2001:DB8:184:1::1/64
ipv6 address FE80::1 link-local
interface g0/1
ipv6 address 2001:DB8:184:2::1/64
ipv6 address FE80::1 link-local
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | Ayarlar oradan yazılır. |
| `ipv6 unicast-routing` | IPv6 paketlerini iletmeyi ve RA yollamayı açar. | B6 istiyor. Olmazsa PC'ler SLAAC ile adres alamaz, siteler arası IPv6 çalışmaz. |
| `interface g0/0` | Engineering portunun içine girer. | IPv6 adresi de portun içinde yazılır; IPv4 adresi yerinde kalır. |
| `ipv6 address 2001:DB8:184:1::1/64` | Porta global unicast adresini verir: ağ 1 (Engineering), host `::1`. | B6 ve A2. PC1 ve PC2 bu /64 prefix'ten adres üretir. |
| `ipv6 address FE80::1 link-local` | Otomatik üretilen link-local adresin yerine `FE80::1` koyar. | A2: HQ-R1'in her portunda `FE80::1`. PC'lerin IPv6 gateway'i bu adres olur. |
| `interface g0/1` | Sales portuna geçer. | Sales LAN'ı için aynı iki adres gerekir. |
| `ipv6 address 2001:DB8:184:2::1/64` | Porta global unicast adresini verir: ağ 2 (Sales), host `::1`. | B6 ve A2. PC3 bu prefix'ten adres üretir. |
| `ipv6 address FE80::1 link-local` | Bu portun link-local adresini de `FE80::1` yapar. | A2. Link-local yalnız kendi hattında geçerli olduğu için aynı adres her portta kullanılır. |

2. **HQ-R1**, başlangıç `HQ-R1-84(config-if)#`. WAN portu ve default route:
```
interface g0/2
ipv6 address 2001:DB8:184:5::1/64
ipv6 address FE80::1 link-local
exit
ipv6 route ::/0 2001:DB8:184:5::2
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `interface g0/2` | WAN portuna geçer. | B6: her router portunda IPv6 adresi olmalı. |
| `ipv6 address 2001:DB8:184:5::1/64` | Porta global unicast adresini verir: ağ 5 (WAN), host `::1`. | A2: WAN'da HQ-R1 `::1`, OPS-R2 `::2`. |
| `ipv6 address FE80::1 link-local` | WAN portunun link-local adresini `FE80::1` yapar. | A2 istiyor. |
| `exit` | `(config)#` moduna döner. | `ipv6 route` portun değil, cihazın genel ayarıdır. |
| `ipv6 route ::/0 2001:DB8:184:5::2` | IPv6 default route yazar: `::/0` her hedefe uyar, paket OPS-R2'nin WAN adresine yollanır. | B6 istiyor. Olmazsa HQ, OPS'taki IPv6 ağlarına ulaşamaz. |

3. **OPS-R2**, başlangıç `OPS-R2-84#`. IPv6'yı aç, iki LAN portu:
```
configure terminal
ipv6 unicast-routing
interface g0/0
ipv6 address 2001:DB8:184:3::1/64
ipv6 address FE80::2 link-local
interface g0/1
ipv6 address 2001:DB8:184:4::1/64
ipv6 address FE80::2 link-local
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `configure terminal` | `(config)#` moduna girer. | Ayarlar oradan yazılır. |
| `ipv6 unicast-routing` | IPv6 paketlerini iletmeyi ve RA yollamayı açar. | B6: iki router'da da açılır. Olmazsa OPS-R2 IPv6 paketlerini iletmez. |
| `interface g0/0` | Support portunun içine girer. | IPv6 adresi portun içinde yazılır. |
| `ipv6 address 2001:DB8:184:3::1/64` | Porta global unicast adresini verir: ağ 3 (Support), host `::1`. | B6 ve A2. PC4'ün adresi (`::B`) bu ağdan. |
| `ipv6 address FE80::2 link-local` | Portun link-local adresini `FE80::2` yapar. | A2: OPS-R2'nin her portunda `FE80::2`. PC4'ün IPv6 gateway'i bu adres. |
| `interface g0/1` | Server portuna geçer. | Server LAN'ı için aynı iki adres gerekir. |
| `ipv6 address 2001:DB8:184:4::1/64` | Porta global unicast adresini verir: ağ 4 (Server), host `::1`. | B6 ve A2. SRV1'in adresi (`::A`) bu ağdan. |
| `ipv6 address FE80::2 link-local` | Bu portun link-local adresini de `FE80::2` yapar. | A2. SRV1'in IPv6 gateway'i bu adres. |

4. **OPS-R2**, başlangıç `OPS-R2-84(config-if)#`. WAN portu ve default route:
```
interface g0/2
ipv6 address 2001:DB8:184:5::2/64
ipv6 address FE80::2 link-local
exit
ipv6 route ::/0 2001:DB8:184:5::1
```
| Komut | Ne yapar | Neden gerekli |
|---|---|---|
| `interface g0/2` | WAN portuna geçer. | B6: her router portunda IPv6 adresi olmalı. |
| `ipv6 address 2001:DB8:184:5::2/64` | Porta global unicast adresini verir: ağ 5 (WAN), host `::2`. | A2: WAN'da OPS-R2 `::2` alır. |
| `ipv6 address FE80::2 link-local` | WAN portunun link-local adresini `FE80::2` yapar. | A2 istiyor. |
| `exit` | `(config)#` moduna döner. | `ipv6 route` cihazın genel ayarıdır. |
| `ipv6 route ::/0 2001:DB8:184:5::1` | IPv6 default route yazar: bilinmeyen her hedef HQ-R1'in WAN adresine yollanır. | B6 istiyor. Olmazsa SRV1'in cevabı PC1'e geri dönemez. |

5. **Kaydet** (iki router'da): `end` (`#` moduna döner), sonra `copy running-config startup-config` (kalıcı belleğe yazar), soruya Enter.
6. PC1, PC2, PC3: **Desktop** > **IP Configuration** > IPv6 Configuration altında **Automatic** (bazı pencerelerde **Auto Config**). IPv4 tarafındaki DHCP seçimine dokunma.
7. PC4 ve SRV1: aynı pencerede IPv6 Configuration **Static**. Yönerge gateway değerini yazmıyor ama gateway olmadan paket LAN'dan çıkamaz; `FE80::2`, OPS-R2'nin o LAN'daki link-local adresidir. PC1-PC3 de SLAAC ile aynı türden bir gateway alır (`FE80::1`).

| Alan | PC4 | SRV1 |
|---|---|---|
| IPv6 Address / prefix | `2001:DB8:184:3::B` / `64` | `2001:DB8:184:4::A` / `64` |
| Default Gateway (IPv6 bölümündeki) | `FE80::2` | `FE80::2` |

8. SRV1'in aynı penceredeki **Link Local Address** alanında yazan adresi A2 tablona yaz (rapor SRV1'in link-local adresini de istiyor; `degerlerim.md` A2 tablosunda o hücre bu değeri bekliyor).

**Doğrula**
- HQ-R1'de `show ipv6 interface brief` (rapora ekran görüntüsü): üç port `[up/up]`, her birinin altında `FE80::1` ve kendi `2001:DB8:184:...` adresi. OPS-R2'de aynı komut: üç portta `FE80::2` ve kendi adresleri.
- PC1 Command Prompt'unda `ipv6config`: `2001:DB8:184:1:` ile başlayan bir adres ve default gateway olarak `FE80::1`.
- PC1 Command Prompt'unda `ping 2001:DB8:184:4::A` (rapora ekran görüntüsü): `Reply from ...` gelmeli.

**Anlat** (cevaplar sonda): 1. `FE80::1` adresini HQ-R1'in üç portuna birden nasıl verebildin? 2. PC1 IPv6 adresini ve gateway'ini nereden aldı, ortada bir DHCP sunucusu var mı? 3. `ipv6 unicast-routing` yazmasaydın ne çalışmazdı?

## Kapanış

**Kaydet.** Altı ağ cihazının hepsinde son kez kaydet. Önce prompt'a bak: `#` ile bitiyor ve parantez yoksa (örneğin `S2-84#`) doğrudan `copy running-config startup-config` yaz; parantez varsa (örneğin `(config)#`) önce `end`, `>` ile bitiyorsa önce `enable`. Sonra File > Save; dosya adı `<öğrenci numaran>.pkt` olmalı. İkisi ayrı iştir ve ikisi de gerekli: `copy` ayarı cihazın kalıcı belleğine, File > Save bütün çalışmayı dosyaya yazar. Kontrol: altı cihazın her birinde `#` modunda `show startup-config` yaz; kendi hostname'in ve ayarların görünmeli. `startup-config is not present` yazıyorsa o cihazda `copy` yapılmamış.

**Config dosyaları.** HQ-R1, OPS-R2 ve S1'de `#` modunda `show running-config` yaz. Çıktı `--More--` ile durdukça Space'e bas, `end` satırını görene kadar devam et. Çıktının tamamını fareyle seç, CLI sekmesinin altındaki **Copy** düğmesine bas (Cmd+C metni bozabiliyor), düz metin dosyasına yapıştır (TextEdit'te önce Format > Make Plain Text). Arada `--More--` kalıntısı kaldıysa sil. Dosya adları tam olarak `HQ-R1.txt`, `OPS-R2.txt`, `S1.txt`. Son değişiklikten sonra yeniden al.

**Rapora girecek ekran görüntüleri.** Liste `4-rapor-teslim.md` Bölüm 2'de.

**Takıldıysan**

| Belirti | Sebep ve çözüm |
|---|---|
| `% Invalid input detected at '^' marker` | Yazım hatası ya da yanlış moddasın (`^` hatanın yerini gösterir). Prompt'un sonunu bloğun üstünde yazan başlangıç moduyla karşılaştır. Cihazın Config sekmesini açtıysan Packet Tracer seni `(config)#` moduna almış olabilir; `end` yazıp `#` moduna dön. |
| `Translating "end"...domain server (255.255.255.255)` benzeri bir satır çıkıyor, cihaz bekliyor | `#` ya da `>` modunda komut olmayan tek bir kelime yazdın (yazım hatası ya da `#` modunda `end`); cihaz onu bir bilgisayar adı sanıp arıyor. Birkaç saniye bekle, `% Unknown command or computer name ...` satırından sonra doğru komutu yaz. Ayarların bozulmaz. |
| `% ... overlaps with ...` | İki portun ağları çakışıyor: adres ya da maske yanlış yazılmış, satırı bloktakiyle karşılaştır. |
| `% Please define a hostname other than ...`, `% Please define a domain-name first.` ya da `Please create RSA keys ... to enable SSH v2.` | Sıra yanlış: önce `hostname`, sonra `ip domain-name`, sonra anahtar, en son `ip ssh version 2`. |
| SSH cevap vermiyor (timeout) | S1'de `ip default-gateway` ya da SVI'de `no shutdown` eksik; ya da hedef adres yanlış. |
| Yanlış yazdığın satır config'te duruyor | `ip route`, `ipv6 route`, `ipv6 address .../64` ve `ip dhcp excluded-address` üstüne yazmaz, yenisini ekler. Yanlış satırı başına `no` koyup aynen yazarak sil. |
| PC adresi `169.254.` ile başlıyor | DHCP cevap vermedi: router portu kapalı, pool'daki `network` satırı portun ağına uymuyor ya da switch portu henüz turuncu. Düzeltince PC'yi Static'e alıp tekrar DHCP seç. |
| PC kendi gateway'ine ping atıyor, diğer siteye atamıyor | Default route iki router'dan birinde eksik ya da yanlış adrese gidiyor (`show ip route`). |
| Tarayıcıda `Host Name Unresolved` | PC'nin DNS adresi boş (pool'da `dns-server` eksik), DNS Service kapalı ya da A record adı hatalı. IP adresiyle açılıyorsa sorun DNS'tedir. |
| PC Automatic'te IPv6 adresi alamıyor | Router'da `ipv6 unicast-routing` yok ya da o portta IPv6 adresi yok. Düzeltince PC'yi Static'e alıp tekrar Automatic seç. |
| IPv6 ping çalışmıyor, IPv4 çalışıyor | `ipv6 route` eksik ya da PC4 / SRV1'de IPv6 gateway boş. |

## Anlat cevapları

| Soru | Cevap |
|---|---|
| B1-1 | Switch aynı ağdaki cihazları bağlar, router ağları birbirine bağlar. Beş ağ var: Engineering, Sales, Support, Server ve WAN. |
| B1-2 | PC, server ve router bir grup, switch ayrı grup. Aynı gruptan iki cihaz (router-router) cross-over, farklı gruptan iki cihaz (PC-switch, switch-router) straight-through ister. Her router üç ağa bağlanır: iki LAN, bir WAN. Packet Tracer 9.0.1'de 4331'e yönergenin istediği `G0/1/0` portunu verecek modül olmadığı için yönergenin izin verdiği 2911'i kullandım; WAN portu `G0/2`. |
| B2-1 | Telnet veriyi ve parolayı düz metin yollar, SSH şifreler. Önce: varsayılandan farklı hostname, domain name, RSA anahtarı, bir local kullanıcı; VTY'de `login local` ve `transport input ssh`. |
| B2-2 | `secret` hash'tir, geri çevrilemez. `password` düz metindir; `service password-encryption` onu yalnız ilk bakışta okunmaz yapar, zayıf bir karıştırmadır. |
| B2-3 | IP adresi (`192.168.84.2`) S1'e SSH ile ulaşmak için. Default gateway (`192.168.84.1`) S1'in başka ağa cevap yollayabilmesi için; olmasa PC3'ten (Sales) SSH başarısız olur, aynı ağdaki PC1'den çalışırdı. |
| B3-1 | HQ-R1'in `G0/0` portunda. PC1 kendi ağı dışındaki her hedefe giden paketi oraya yollar (default gateway). |
| B3-2 | Port elle kapalı (`shutdown`). Portun içine girip `no shutdown` yazarsın. |
| B4-1 | Discover (PC, broadcast), Offer (HQ-R1), Request (PC), Acknowledge (HQ-R1). |
| B4-2 | O adresler elle verilen cihazlar için: router portu, S1'in SVI'si. DHCP aynı adresi bir PC'ye verirse çakışma olur. |
| B4-3 | `SALES-POOL`. İstek `G0/1` portundan geldi; o portun ağı (`192.168.84.64`, /27) bu pool'un `network` satırıyla eşleşiyor. Gateway `192.168.84.65`, DNS `192.168.84.126` (SRV1). |
| B5-1 | Çalışmazdı. İstek SRV1'e ulaşır ama OPS-R2 cevabı HQ ağına nasıl yollayacağını bilmediği için atar. |
| B5-2 | PC2, DNS sunucusuna (SRV1) adı sorar, A record'dan `192.168.84.126` adresini alır, o adrese TCP bağlantısı kurar (port 80), HTTP isteğini yollar, sayfa gelir. |
| B5-3 | `C` doğrudan bağlı ağ, `L` router'ın o porttaki kendi adresi, `S*` elle yazılmış static default route. |
| B6-1 | Link-local adres yalnız kendi hattında geçerlidir ve router onu iletmez. Üç port üç ayrı hat olduğu için çakışmaz. |
| B6-2 | Prefix'i HQ-R1'in Router Advertisement mesajından aldı, adresin gerisini kendi üretti; gateway, RA'yı yollayan router'ın link-local adresi (`FE80::1`). DHCP sunucusu yok (SLAAC). |
| B6-3 | Router IPv6 paketlerini iletmez ve RA yollamaz: PC'ler adres alamaz, siteler arası IPv6 ping çalışmaz. |
