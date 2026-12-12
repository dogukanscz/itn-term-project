# 1 - Adresleme (Part A)

Packet Tracer'a dokunmadan önce adres planını kâğıtta çıkarırsın. Sonraki her adım bu plandan beslenir: plan yanlışsa her şey yanlış olur. Yöntemi burada farklı sayılarla öğreniyorsun; kendi tablonu `degerlerim.md` dosyasına sen hesaplayıp yazacaksın.

Başlamadan önce `0-temeller.md` içindeki "IPv4 adresi, maske, prefix" bölümünü okumuş ol.

## Referans tablo: /24 - /30

| Prefix | Mask | Blok boyu | Kullanılabilir host |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

Blok boyu = `2^(32 - prefix)`. Kullanılabilir host = blok boyu - 2. Prefix 1 artınca blok yarıya iner.

## VLSM yöntemi

**VLSM** (Variable Length Subnet Mask, değişken uzunlukta maske): Her ağa ihtiyacı kadar büyüklükte alt ağ vermek. Hepsine aynı boyu vermek adres israf eder.

1. Ağları gerekli host sayısına göre büyükten küçüğe sırala.
2. Her ağ için `host + 2` adres gerekir (network ve broadcast için 2 ekle).
3. Referans tablodan, blok boyu `host + 2`'ye eşit ya da ondan büyük olan **en küçük** bloğu seç. Bu, prefix'i ve maskeyi verir.
4. İlk ağı verilen bloğun başından başlat.
5. Network adresi bloğun ilk adresi, broadcast son adresi (`network + blok boyu - 1`).
6. İlk kullanılabilir = network + 1. Son kullanılabilir = broadcast - 1.
7. Sonraki ağ, bir önceki broadcast'in hemen ardından (broadcast + 1) başlar.
8. Listenin sonuna kadar 2-7'yi tekrarla. Artan adresler boş kalır, sorun değil.

Büyükten başlamanın sebebi: büyük bloklar hep kendi boyunun katında başlamalı. Önce büyükleri yerleştirirsen küçükler aradaki boşluklara düzgün oturur, çakışma ve boşluk israfı olmaz.

## Çalışılmış örnek (proje değil)

Blok `10.20.30.0/24`. İhtiyaçlar: A = 100, B = 50, C = 20, D = 6, E = 2 host. Sıra zaten büyükten küçüğe.

- **A, 100 host**: 102 adres lazım. /26 (64) yetmez, /25 (128) yeter. Blok başı `10.20.30.0`. Broadcast `0 + 128 - 1 = 127`.
- **B, 50 host**: 52 adres lazım. /27 (32) yetmez, /26 (64) yeter. Başlangıç `127 + 1 = 128`. Broadcast `128 + 64 - 1 = 191`.
- **C, 20 host**: 22 adres lazım. /28 (16) yetmez, /27 (32) yeter. Başlangıç `192`. Broadcast `192 + 32 - 1 = 223`.
- **D, 6 host**: 8 adres lazım. /30 (4) yetmez, /29 (8) tam yeter. Başlangıç `224`. Broadcast `224 + 8 - 1 = 231`.
- **E, 2 host**: 4 adres lazım. /30 (4) tam yeter. Başlangıç `232`. Broadcast `232 + 4 - 1 = 235`.
- `10.20.30.236` - `10.20.30.255` boş kaldı.

| Ağ | Network | Prefix / Mask | İlk kullanılabilir | Son kullanılabilir | Broadcast | Kullanılabilir host | Default gateway |
|---|---|---|---|---|---|---|---|
| A | 10.20.30.0 | /25 - 255.255.255.128 | 10.20.30.1 | 10.20.30.126 | 10.20.30.127 | 126 | 10.20.30.1 |
| B | 10.20.30.128 | /26 - 255.255.255.192 | 10.20.30.129 | 10.20.30.190 | 10.20.30.191 | 62 | 10.20.30.129 |
| C | 10.20.30.192 | /27 - 255.255.255.224 | 10.20.30.193 | 10.20.30.222 | 10.20.30.223 | 30 | 10.20.30.193 |
| D | 10.20.30.224 | /29 - 255.255.255.248 | 10.20.30.225 | 10.20.30.230 | 10.20.30.231 | 6 | 10.20.30.225 |
| E | 10.20.30.232 | /30 - 255.255.255.252 | 10.20.30.233 | 10.20.30.234 | 10.20.30.235 | 2 | 10.20.30.233 |

Kontrol: 0, 128, 192, 224, 232 sırasıyla 128, 64, 32, 8, 4'ün katı. Her broadcast + 1 bir sonraki network. Hiçbir aralık çakışmıyor.

## A1 - IPv4 VLSM planı

**Kavram**

`192.168.<N>.0/24` bloğunu beş ağa bölüyorsun. Her ağ, gerekli host sayısını karşılayan en küçük alt ağı alır (yönerge "do not oversize" diyor). Her LAN'da router arayüzü o LAN'ın default gateway'idir. WAN link'te sadece iki router arayüzü vardır, bu yüzden en küçük ağ odur. Tablon hem raporda R1 olarak puanlanır, hem de mülakatta "bu ağ neden bu boyutta" diye sorulur. Sayıları ezberleme, yöntemi anlatabil.

**Yap**

1. `degerlerim.md` dosyasına N ve X'i yaz (N = öğrenci numaranın son iki hanesi, X = N + 100).
2. Yönergedeki beş ağı gerekli host sayısına göre büyükten küçüğe sırala (Engineering 60, Sales 25, Support 12, Server 10, WAN 2).
3. İlk ağı `192.168.<N>.0`'dan başlat, yukarıdaki yöntemle sırayla yerleştir.
4. `degerlerim.md` içindeki A1 tablosunu doldur. Default gateway sütunu = ilk kullanılabilir adres.
5. Placeholder tablosunu aşağıdaki kurallarla doldur:

| Placeholder | Kural (yönergeden) |
|---|---|
| `<ENG-NET>` `<SALES-NET>` `<SUP-NET>` `<SRV-NET>` `<WAN-NET>` | Tablondaki network adresleri |
| `<ENG-MASK>` `<SALES-MASK>` `<SUP-MASK>` `<SRV-MASK>` `<WAN-MASK>` | Tablondaki maskeler, noktalı yazımla |
| `<ENG-GW>` `<SALES-GW>` `<SUP-GW>` `<SRV-GW>` | Her LAN'ın **ilk kullanılabilir** adresi, router arayüzüne verilir |
| `<WAN-HQ>` | WAN alt ağının **ilk** kullanılabilir adresi, HQ-R1 G0/1/0 |
| `<WAN-OPS>` | WAN alt ağının **ikinci** kullanılabilir adresi, OPS-R2 G0/1/0 |
| `<S1-SVI>` | Engineering alt ağının **ikinci** kullanılabilir adresi, S1'in interface VLAN 1'i |
| `<PC4-IP>` | Support alt ağının **son** kullanılabilir adresi |
| `<SRV1-IP>` | Server alt ağının **son** kullanılabilir adresi |

6. DHCP hariç tutma aralıklarını yaz. DHCP sadece Engineering ve Sales'te var. Her biri için alt ağın ilk on adresi hariç tutulur: network'ten sonraki ilk adresten (yani gateway'den) başlayıp on adres. Yönergedeki örnek komut da böyle: `192.168.<N>.1` ile `192.168.<N>.10`. Bu aralık gateway'i kapsar, Engineering'de ayrıca S1'in SVI adresini de. Böylece DHCP bu adresleri bir PC'ye vermez.

**Doğrula**

Kendi tablonu şu kurallarla kontrol et. Biri bile tutmuyorsa hata vardır.

- Hiçbir iki ağın aralığı çakışmıyor.
- Her network adresinin son octet'i, kendi blok boyunun katı.
- Her broadcast + 1, sıradaki ağın network adresi.
- Her satırda kullanılabilir host ≥ gerekli host.
- Fazla büyük değil: bir küçük blok (prefix + 1) o ağın ihtiyacını karşılamıyor.
- Gateway'ler, `<S1-SVI>`, `<PC4-IP>`, `<SRV1-IP>`, `<WAN-HQ>`, `<WAN-OPS>` kendi alt ağlarının kullanılabilir aralığında.

Packet Tracer'da kurduktan sonra router'larda `show ip interface brief` ile her arayüzün IP adresinin tablonla aynı olduğunu ve Status/Protocol sütunlarının `up` olduğunu gör. Bu çıktıda maske görünmez; maskeyi `show running-config` içindeki `ip address` satırında kontrol et.

**Anlat**

1. Engineering alt ağın neden bu boyutta? Bir küçüğü neden olmaz?
2. Ağları neden büyükten küçüğe yerleştirdin?
3. WAN alt ağında kaç kullanılabilir adres var, neden daha büyük değil? WAN link ne işe yarıyor?
4. S1'in SVI adresi nerede duruyor ve DHCP onu neden bir PC'ye vermiyor?

## A2 - IPv6 planı

**Kavram**

Sana `2001:DB8:<X>::/48` verildi. İlk 48 bit şirketin bloğu. 49-64. bitler, yani dördüncü 16 bitlik grup, **subnet ID**'dir. Bu grubu 1, 2, 3, 4, 5 yapınca beş tane `/64` ağ elde edersin: 1 Engineering, 2 Sales, 3 Support, 4 Servers, 5 WAN. Son 64 bit interface ID'dir. `::1` interface ID'nin 1 olduğunu, önündeki sıfırların `::` ile kısaltıldığını gösterir. `::A` ve `::B` onaltılıktır (ondalıkta 10 ve 11). IPv6'da hesap yok, subnet ID ve host ID'yi kalıba koyarsın. `<X>` adreste olduğu gibi yazılır, onaltılığa çevirme yapılmaz (yönergedeki örnek: X = 137 → `2001:DB8:137::/48`).

**Link-local**: IPv6 açılan her arayüz kendine `FE80::` ile başlayan bir adres üretir. Bu adres MAC'ten ya da rastgele türetildiği için uzun ve akılda kalmaz. Yönerge router'larda bunu elle koyduruyor: HQ-R1'in her arayüzü `FE80::1`, OPS-R2'nin her arayüzü `FE80::2`. Link-local sadece kendi bağlantısında geçerli olduğundan aynı router'ın farklı arayüzlerinde aynı link-local'ın olması sorun değildir. Böylece bir paketin hangi router'dan geldiğini adresten hemen anlarsın.

**Yap**

1. Kalıp: `2001:DB8:<X>:<subnet ID>::<host ID>/64`. Örnek, HQ-R1 G0/0/0 (Engineering): `2001:DB8:<X>:1::1/64`.
2. Kurallar:
   - LAN'lardaki router arayüzleri host ID `::1` alır.
   - WAN'da HQ-R1 `::1`, OPS-R2 `::2` alır.
   - SRV1 Servers ağında host ID `::A` alır. PC4 de Support ağında `::B` alır (B6'da kullanılır, raporda istenmez).
   - Link-local: HQ-R1 arayüzlerinin hepsi `FE80::1`, OPS-R2 arayüzlerinin hepsi `FE80::2`.
3. Arayüz-ağ eşleşmesi yönergede: HQ-R1 G0/0/0 Engineering, G0/0/1 Sales, G0/1/0 WAN; OPS-R2 G0/0/0 Support, G0/0/1 Server, G0/1/0 WAN.
4. `degerlerim.md` içindeki A2 tablosunu doldur: her router arayüzünün global ve link-local adresi, ayrıca SRV1.
5. SRV1'in link-local adresini elle vermiyorsun, cihaz kendisi üretir. B6'da SRV1'e IPv6 verdikten sonra SRV1'in Command Prompt'unda `ipconfig` ile ya da IP Configuration penceresinden okuyup tabloya yaz.

**Doğrula**

- Her global adres `2001:DB8:<X>:` ile başlıyor ve `/64` ile bitiyor.
- Subnet ID arayüzün bağlı olduğu ağla eşleşiyor (WAN'ın iki ucu da 5).
- HQ-R1'in bütün satırlarında link-local `FE80::1`, OPS-R2'ninkilerde `FE80::2`.
- B6'dan sonra HQ-R1'de `show ipv6 interface brief`: her arayüz `[up/up]`, altında link-local olarak `FE80::1` ve tablondaki global adres görünür.

**Anlat**

1. /48'den beş tane /64'ü nasıl çıkardın? Subnet ID adresin neresinde?
2. Link-local adres nedir, router'lara neden elle `FE80::1` ve `FE80::2` verdik?
3. SRV1'in global adresindeki `::A` ne demek?

## Anlat cevapları

**A1**

1. Kendi değerinle cevapla: gerekli host + 2'yi karşılayan en küçük blok hangisiyse onu seçtin, bir küçüğünün kullanılabilir adresi yetmiyor.
2. Her blok kendi boyunun katında başlamalı. Büyükleri önce koyunca küçükler arkadan boşluk bırakmadan, çakışmadan dizilir.
3. Kendi değerinle cevapla. WAN'da sadece iki router arayüzü var, ihtiyaç 2; daha büyüğü israf olur. WAN link iki siteyi bağlar, iki site arasındaki bütün trafik bu link üzerinden, default route'larla gider.
4. Engineering alt ağının ikinci kullanılabilir adresi (kendi değerinle cevapla). DHCP ilk on adresi hariç tuttuğu için bu adres bir PC'ye dağıtılmaz, çakışma olmaz.

**A2**

1. /48'in ardından gelen 16 bit, yani dördüncü grup, subnet ID. Onu 1'den 5'e kadar yazınca her biri /64 olan beş ağ çıkar.
2. Sadece aynı bağlantıda geçerli, `FE80::` ile başlayan, router'ın iletmediği adres. Otomatik üretilen hali uzun ve okunaksız; elle verince kısa, akılda kalır ve hangi router'a ait olduğu hemen anlaşılır.
3. Interface ID'nin onaltılık A, yani ondalık 10 olduğu; önündeki sıfır grupları `::` ile kısaltılmış.
