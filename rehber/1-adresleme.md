# 1 - Adresleme (Part A)

Adres tablon hazır: `degerlerim.md` içinde. Bu dosya o tablodaki her sayının nasıl bulunduğunu senin gerçek sayılarınla gösterir, mülakatta anlatabilmen ve kâğıtta yeniden yapabilmen için. Önce `0-temeller.md` içindeki "IPv4 adresi, maske, prefix" bölümünü oku; `gorsel.html` dosyasının 3. ve 4. bölümleri aynı fikri hareketli resimle gösterir.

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

**VLSM** (Variable Length Subnet Mask, değişken uzunlukta maske): her ağa ihtiyacı kadar parça vermek. Hepsine aynı boyu vermek adres israf eder. `degerlerim.md` ile aynı dört kural, artı bir beşinci:

1. **Sıra:** en çok cihaz isteyen ağ önce gelir: 60, 25, 12, 10, 2. İlk blok `192.168.84.0`'dan başlar. Yönerge de böyle istiyor (A1: "largest first").
2. **Boy:** cihaz sayısına 2 ekle, bunu karşılayan **en küçük** bloğu seç (`degerlerim.md` bloğa "parça" diyor, aynı şey). 2 eklemenin sebebi: bloğun ilk adresi ağın adıdır (**network address**), son adresi herkese duyuru adresidir (**broadcast address**). İkisi de cihaza verilmez. Örnek: Engineering 60 + 2 = 62, 64'lük blok.
3. **Başlangıç:** her blok bir öncekinin bittiği yerin hemen ardından başlar (önceki broadcast + 1): Engineering .63'te biter, Sales .64'te başlar.
4. **İçi:** ilk adres network, son adres broadcast, arası cihazlara (**usable**, kullanılabilir). İlk kullanılabilir = network + 1, son kullanılabilir = broadcast - 1. Örnek Sales: .64 network, .95 broadcast, .65 - .94 cihazlara.
5. **Kat:** bir blok kendi boyunun katında başlar. 16'lık blok yalnız .0, .16, .32 ... .96, .112 ... üzerinde başlayabilir. Sebep: router, maskeye bakıp son octet'i (adresin son sayısı) 0'dan başlayan eşit parçalara keser. Çizgide başlamayan blok, router'ın gözünde başka bir bloğun ortasıdır.

Büyükten küçüğe sıralayınca 5. kural kendiliğinden tutar. Blok boyları hep ikinin kuvveti (4, 8, 16, 32, 64). Önce büyükler gelince, bir sonraki başlangıç hep küçük bloğun katı olur. Sebep: önceki blokların hepsi daha büyük ya da aynı boyda, yani küçük bloğun katı. Katların toplamı da kattır: 64 + 32 = 96 = 6 × 16. Senin planda: Sales 64'te başlar (32'nin katı), Support 96'da ve Server 112'de (16'nın katı), WAN 128'de (4'ün katı). Küçüğü öne koysaydın bozulurdu: WAN .0-.3'ü alırdı. Sonraki 16'lık Server .4'te başlayamazdı (4, 16'nın katı değil), .16'ya atlardı, .4-.15 boş kalırdı. Sonunda Engineering .128'e itilirdi.

## A1 - IPv4 VLSM planı

**Kavram.** `192.168.84.0/24` bloğunda 256 adres var: `192.168.84.0` ile `192.168.84.255` arası. Bunu beş ağa bölüyorsun. Yönerge her ağa ihtiyacı karşılayan en küçük alt ağı istiyor ("do not oversize"). Her LAN'daki router portu o LAN'ın **default gateway**'idir (PC'nin başka ağa giden paketi verdiği kapı). WAN link'te yalnız iki router portu var, bu yüzden en küçük ağ o.

**Adım adım.** Sıra: Engineering 60, Sales 25, Support 12, Server 10, WAN 2. Adreslerin hepsi `192.168.84.` ile başlar; aşağıda yalnız son sayı yazılı.
- **Engineering, 60 host:** 60 + 2 = 62 adres lazım. 64'lük blok (/26) yeter. 32'lik (/27) yetmez: 30 kullanılabilir, 60'tan az. Başlangıç .0 (yönerge: .0'dan başla), broadcast 0 + 64 - 1 = .63. Kullanılabilir .1 - .62 (62 adres).
- **Sales, 25 host:** 25 + 2 = 27. 32'lik blok (/27) yeter. 16'lık (/28) yetmez: 14, 25'ten az. Başlangıç .63 + 1 = .64, broadcast 64 + 32 - 1 = .95. Kullanılabilir .65 - .94 (30).
- **Support, 12 host:** 12 + 2 = 14. 16'lık blok (/28) yeter. 8'lik (/29) yetmez: 6, 12'den az. Başlangıç .95 + 1 = .96, broadcast 96 + 16 - 1 = .111. Kullanılabilir .97 - .110 (14).
- **Server, 10 host:** 10 + 2 = 12. 16'lık blok (/28) yeter. 8'lik yetmez: 6, 10'dan az. Başlangıç .111 + 1 = .112, broadcast 112 + 16 - 1 = .127. Kullanılabilir .113 - .126 (14).
- **WAN, 2 host:** 2 + 2 = 4. 4'lük blok (/30) tam yeter. Bir küçüğü /31: 2 adres, network ve broadcast çıkınca cihaza adres kalmaz. Başlangıç .127 + 1 = .128, broadcast 128 + 4 - 1 = .131. Kullanılabilir .129 - .130 (2).
- `.132` - `.255` boş kaldı (124 adres). Sorun değil; ileride yeni ağ buraya girer. Aşağıdaki resimde her █ = 4 adres. Her blok bir öncekinin bittiği yerin hemen sağında başlar: üst üste binme yok, arada boşluk yok.

```
Engineering /26 ████████████████ .0-.63
Sales /27                       ████████ .64-.95
Support /28                             ████ .96-.111
Server /28                                  ████ .112-.127
WAN /30                                         █ .128-.131
boş                                              ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ .132-.255
```

**Sabit adresler nereye oturur.** Router portları 2911 adlarıyla (yönergedeki G0/0/0, G0/0/1, G0/1/0 burada G0/0, G0/1, G0/2).

| Cihaz / port | Adres | Yönergedeki kural |
|---|---|---|
| HQ-R1 G0/0 (Engineering gateway) | 192.168.84.1 | A1: her LAN'ın ilk kullanılabilir adresi router'a |
| S1 interface VLAN 1 (**SVI**: switch'e SSH ile bağlanmak için sanal port) | 192.168.84.2 | B2: Engineering'in ikinci kullanılabilir adresi |
| HQ-R1 G0/1 (Sales gateway) | 192.168.84.65 | A1: ilk kullanılabilir |
| OPS-R2 G0/0 (Support gateway) | 192.168.84.97 | A1: ilk kullanılabilir |
| PC4 | 192.168.84.110 | B3: Support'un son kullanılabilir adresi |
| OPS-R2 G0/1 (Server gateway) | 192.168.84.113 | A1: ilk kullanılabilir |
| SRV1 | 192.168.84.126 | B3: Server'ın son kullanılabilir adresi |
| HQ-R1 G0/2 (WAN) | 192.168.84.129 | A1: WAN'da HQ-R1 birinci kullanılabilir |
| OPS-R2 G0/2 (WAN) | 192.168.84.130 | A1: WAN'da OPS-R2 ikinci kullanılabilir |

**DHCP hariç aralıkları.** **DHCP** (PC'ye adresi otomatik veren servis) yalnız Engineering ve Sales'te var. Yönerge (B4): her havuz (**pool**, DHCP'nin dağıttığı adres listesi) alt ağın ilk on adresini dağıtmaz. Bu on adres network + 1'den başlar. Engineering: `192.168.84.1 - 192.168.84.10` (içinde gateway .1 ve S1 .2). Sales: `192.168.84.65 - 192.168.84.74` (içinde gateway .65). Sebep: .1 ve .2 (Sales'te .65) elle verilmiş; DHCP aynısını bir PC'ye de verirse iki cihaz aynı adresi taşır (çakışma). Aralığın gerisi ileride elle adres verilecek cihazlara ayrılmış yer; on sayısını yönerge koyuyor.

**Maske kısayolu.** Maskenin son sayısı = 256 - blok boyu. Engineering: 256 - 64 = 192, yani `255.255.255.192`. Sales: 256 - 32 = 224. Support ve Server: 256 - 16 = 240. WAN: 256 - 4 = 252. Tersi de çalışır: maske .224 ise blok 256 - 224 = 32.

**İki adres aynı alt ağda mı?** PC4 `192.168.84.110` ve SRV1 `192.168.84.126`, ikisi de /28 (blok 16):
```
110 ÷ 16 = 6, kalan 14  →  blok 6 × 16 = 96'da başlar   →  .96  - .111 (Support)
126 ÷ 16 = 7, kalan 14  →  blok 7 × 16 = 112'de başlar  →  .112 - .127 (Server)
```
Bloklar farklı: aynı alt ağda değiller, PC4'ten SRV1'e giden paket OPS-R2'den geçer. Aynı yolla 97 ÷ 16 = 6, kalan 1: gateway .97 de .96 bloğunda, PC4 ile aynı alt ağ. Kural: adresi blok boyuna böl, kalanı at, blok boyuyla çarp; çıkan sayı network'tür.

**Doğrula**
- Her network'ün son sayısı kendi blok boyunun katı: 0 (64'ün katı), 64 (32'nin katı), 96 ve 112 (16'nın katı), 128 (4'ün katı). Her broadcast + 1 sıradaki network: 63 → 64, 95 → 96, 111 → 112, 127 → 128.
- Kullanılabilir ≥ gerekli: 62 ≥ 60, 30 ≥ 25, 14 ≥ 12, 14 ≥ 10, 2 ≥ 2. Her ağda bir küçük blok yetmezdi (WAN'da bir küçüğü /31: 2 - 2 = 0 kullanılabilir).
- Packet Tracer'da router'da `show ip interface brief`: her portun adresi tablodaki gibi, Status/Protocol `up`. Bu çıktı maskeyi göstermez; maske için `show running-config` içindeki `ip address` satırına bak.

**Anlat** (cevaplar sonda): 1. Engineering neden /26, bir küçüğü neden olmaz? 2. Server'da 10 host var; neden /28, neden /29 değil? 3. Ağları neden büyükten küçüğe yerleştirdin? 4. WAN neden /30, WAN link ne işe yarıyor? 5. S1'in SVI adresi nerede, DHCP onu neden bir PC'ye vermiyor?

## Mülakatta sayı değişirse

**(a) Sales 25 değil 40 host isterse.** 40 + 2 = 42. 32'lik blok yetmez (30, 40'tan az), 64'lük (/26) yeter. Sıra aynı kalır (60, 40'tan büyük; Sales 60'tan fazla isteseydi önce Sales gelirdi). Engineering yerinde durur. Yeni Sales .64 + 64 - 1 = .127'de biter. Sonra her ağ yine önceki broadcast + 1'de başlar: Support .128, Server .144, WAN .160 (hepsi 32 kaydı):

| Ağ | Eski | Yeni | Yeni gateway ve sabitler |
|---|---|---|---|
| Engineering | .0/26 | .0/26 (aynı) | .1, S1 .2 (aynı) |
| Sales | .64/27 (.64-.95) | .64/26 (.64-.127), maske 255.255.255.192 | .65 (aynı), DHCP hariç .65-.74 (aynı) |
| Support | .96/28 | .128/28 (.128-.143) | .129, PC4 .142 |
| Server | .112/28 | .144/28 (.144-.159) | .145, SRV1 .158 |
| WAN | .128/30 | .160/30 (.160-.163) | HQ-R1 .161, OPS-R2 .162 |

Kontrol: 64, 128, 144, 160 sırasıyla 64, 16, 16, 4'ün katı. Packet Tracer'da değişenler:
- **HQ-R1:** G0/1'in maskesi, Sales pool'unun maskesi, G0/2'nin adresi (.161).
- **OPS-R2:** üç portun adresi. Önce G0/2'yi yaz (.162); yoksa yeni Support bloğu (.128-.143) eski WAN'la (.128-.131) çakışır ve router overlaps hatası verir.
- **İki default route** (öbür siteye giden varsayılan yol). Eski satır kendiliğinden gitmez. Önce sil: HQ-R1'de `no ip route 0.0.0.0 0.0.0.0 192.168.84.130`, OPS-R2'de `no ip route 0.0.0.0 0.0.0.0 192.168.84.129`. Sonra yenisini yaz: HQ-R1'de hedef .162, OPS-R2'de .161.
- **PC4 ve SRV1:** adres ve gateway. SRV1'in adresini taşıyan her yer .158 olur: iki pool'daki `dns-server`, PC4 ve SRV1'deki DNS Server alanı, SRV1'deki DNS A record (`www.company84.local` → `192.168.84.158`).

**(b) Altıncı ağ "Guest", 5 host, mevcut hiçbir adres değişmeden.** 5 + 2 = 7. 4'lük yetmez (2 kullanılabilir, 5'ten az), 8'lik blok (/29, maske 256 - 8 = 248, yani 255.255.255.248) yeter. WAN .131'de bitiyor, ilk boş adres .132. Ama 132 ÷ 8 = 16,5: 132, 8'in katı değil.
```
/29 çizgileri: 128             136             144
               |               |               |
yanlış .132/29 [ 128-135 olur ] ← WAN'la çakışır
doğru          [ WAN  ][ boş  ][  Guest /29   ]
               128-131 132-135 136-143
```
`192.168.84.132/29` yazarsan router bunu .128-.135 bloğu sayar. O blok WAN'ın .128-.131'ini de içerir; router çakışma (overlaps) hatası verir. 16,5'i yukarı yuvarla: 17 × 8 = 136. Kural: ilk boş adresi blok boyuna böl, yukarı yuvarla, blok boyuyla çarp. Guest = `192.168.84.136/29`: network .136, kullanılabilir .137 - .142 (6 adres, 5'e yeter), broadcast .143, gateway .137. Arada .132-.135 (4 adres) boş kalır; ileride bir /30 oraya sığar.

IPv6'da hesap yok: yeni ağ sıradaki subnet ID'yi (ağ numarası, adresin dördüncü grubu; A2'de anlatılıyor) alır. Guest = `2001:DB8:184:6::/64`.

## Kendini dene (proje değil)

Blok `10.20.30.0/24`. Ağlar: A = 100, B = 50, C = 20, D = 6, E = 2 host. Her biri için network, maske, ilk ve son kullanılabilir, broadcast'i kâğıtta bul. Sonra aşağıya bak.

| Ağ (gerekli adres → blok) | Network | Prefix / Mask | İlk kullanılabilir | Son kullanılabilir | Broadcast | Kullanılabilir host |
|---|---|---|---|---|---|---|
| A (102 → 128) | 10.20.30.0 | /25 - 255.255.255.128 | 10.20.30.1 | 10.20.30.126 | 10.20.30.127 | 126 |
| B (52 → 64) | 10.20.30.128 | /26 - 255.255.255.192 | 10.20.30.129 | 10.20.30.190 | 10.20.30.191 | 62 |
| C (22 → 32) | 10.20.30.192 | /27 - 255.255.255.224 | 10.20.30.193 | 10.20.30.222 | 10.20.30.223 | 30 |
| D (8 → 8) | 10.20.30.224 | /29 - 255.255.255.248 | 10.20.30.225 | 10.20.30.230 | 10.20.30.231 | 6 |
| E (4 → 4) | 10.20.30.232 | /30 - 255.255.255.252 | 10.20.30.233 | 10.20.30.234 | 10.20.30.235 | 2 |

`10.20.30.236` - `.255` boş. Başlangıçlar 0, 128, 192, 224, 232 sırasıyla 128, 64, 32, 8, 4'ün katı.

## A2 - IPv6 planı

**Kavram.** Blok `2001:DB8:184::/48`. 184 olduğu gibi yazılır, onaltılığa çevrilmez (yönergedeki örnek: X = 137 → `2001:DB8:137::/48`). IPv6 adresi 128 bittir, 16 bitlik 8 gruba bölünür. `/48`: ilk 48 bit, yani ilk üç grup (3 × 16), şirketin bloğu. `/64`: ilk dört grup ağın adı. Dördüncü grup subnet ID; numaraları yönerge veriyor. SRV1'in adresi `2001:DB8:184:4::A` açık yazılınca:
```
2001:0DB8:0184 : 0004 : 0000:0000:0000:000A
|-- 48 bit --|   |16|   |---- 64 bit -----|
şirket bloğu     subnet  interface ID
(yönergeden)     ID (4)  (A = SRV1)
```
- **Subnet ID** (alt ağ numarası): dördüncü grup. Yönerge (A2) numaraları veriyor: 1 Engineering, 2 Sales, 3 Support, 4 Server, 5 WAN. Beş `/64` ağ böyle çıkar, hesap yok.
- **Interface ID** (cihaz numarası): son 64 bit. `::` art arda gelen sıfır gruplarını kısaltır. `A` ve `B` onaltılık: ondalıkta 10 ve 11.

**Adım adım.** Her router portu iki IPv6 adresi alır: **global unicast** (başka ağlara yönlendirilen asıl adres) ve **link-local** (`FE80::` ile başlar, yalnız o kabloda geçerli; router onu başka ağa iletmez). Kural (yönerge A2): LAN'larda router portu `::1`; WAN'da HQ-R1 `::1`, OPS-R2 `::2`.

| Ağ | Subnet ID | /64 ağ | Router portu: global unicast adres | Link-local |
|---|---|---|---|---|
| Engineering | 1 | 2001:DB8:184:1::/64 | HQ-R1 G0/0: 2001:DB8:184:1::1/64 | FE80::1 |
| Sales | 2 | 2001:DB8:184:2::/64 | HQ-R1 G0/1: 2001:DB8:184:2::1/64 | FE80::1 |
| Support | 3 | 2001:DB8:184:3::/64 | OPS-R2 G0/0: 2001:DB8:184:3::1/64 | FE80::2 |
| Server | 4 | 2001:DB8:184:4::/64 | OPS-R2 G0/1: 2001:DB8:184:4::1/64 | FE80::2 |
| WAN | 5 | 2001:DB8:184:5::/64 | HQ-R1 G0/2: 2001:DB8:184:5::1/64, OPS-R2 G0/2: 2001:DB8:184:5::2/64 | FE80::1 / FE80::2 |

- Link-local'i her port kendisi üretir, ama uzun ve okunaksız olur. Yönerge elle koyduruyor: HQ-R1'in her portu `FE80::1`, OPS-R2'nin her portu `FE80::2`. Böylece adrese bakınca hangi router olduğu belli olur. Aynı router'ın üç portunda aynı link-local sorun değil, çünkü her biri yalnız kendi kablosunda geçerli.
- SRV1: `2001:DB8:184:4::A/64` (Server ağı, interface ID A). PC4: `2001:DB8:184:3::B/64` (Support ağı, interface ID B; raporda istenmez, B6'da lazım). İkisinin de IPv6 default gateway'i `FE80::2`: OPS-R2'nin o LAN'daki link-local adresi.
- SRV1'in link-local adresini elle vermezsin, SRV1 kendisi üretir. B6'dan sonra SRV1'in IP Configuration penceresindeki **Link Local Address** alanından okuyup A2 tablosuna yazarsın.

**Doğrula**
- Her global adres `2001:DB8:184:` ile başlıyor, `/64` ile bitiyor; subnet ID portun ağıyla eşleşiyor (WAN'ın iki ucu da 5).
- B6'dan sonra HQ-R1'de `show ipv6 interface brief`: üç port `[up/up]`, altlarında `FE80::1` ve kendi global adresleri. OPS-R2'de aynısı `FE80::2` ile.

**Anlat** (cevaplar sonda): 1. /48'den beş /64'ü nasıl çıkardın, subnet ID adresin neresinde? 2. Link-local adres nedir, router'lara neden elle `FE80::1` ve `FE80::2` verdik? 3. SRV1'in adresindeki `::A` ne demek? 4. PC4 ve SRV1'in IPv6 gateway'i neden `FE80::2`?

## Anlat cevapları

**A1**
1. Engineering 60 host istiyor; network ve broadcast ile 62 adres lazım. 64'lük blok, yani /26, 62 kullanılabilir veriyor. Bir küçüğü /27: 30 kullanılabilir, 60'a yetmez.
2. 10 + 2 = 12 adres lazım. /29 8 adres, 6 kullanılabilir verir; yetmez. /28 16 adres, 14 kullanılabilir verir; yeten en küçüğü bu.
3. Yönerge A1'de bu sırayı istiyor. Teknik sebebi de var: her blok kendi boyunun katında başlamak zorunda. Büyükler önce gelince her başlangıç kendiliğinden doğru katta olur: .0, .64, .96, .112, .128. Boşluk yok, çakışma yok.
4. WAN'da yalnız iki cihaz var: HQ-R1 192.168.84.129 ve OPS-R2 192.168.84.130. 2 + 2 = 4, /30 tam yeter, büyüğü israf. WAN link iki siteyi bağlar; siteler arası bütün trafik bu hattan, default route'larla gider.
5. S1'in SVI adresi 192.168.84.2, Engineering'in ikinci kullanılabilir adresi. DHCP .1 - .10 aralığını hariç tuttuğu için bu adres hiçbir PC'ye verilmez, çakışma olmaz.

**A2**
1. /48 ilk üç grup: `2001:DB8:184`. Dördüncü grup subnet ID. Onu yönergedeki sırayla 1, 2, 3, 4, 5 yaptım: Engineering `2001:DB8:184:1::/64` ... WAN `2001:DB8:184:5::/64`.
2. `FE80::` ile başlayan, yalnız aynı kabloda geçerli adres; router başka ağa iletmez. Otomatik hali uzun ve okunaksız. Elle `FE80::1` (HQ-R1) ve `FE80::2` (OPS-R2) verince kısa olur ve hangi router olduğu hemen belli olur.
3. Cihaz numarası (interface ID) A; onaltılık A, ondalıkta 10. Yönerge SRV1'e `::A` veriyor. Aradaki sıfır grupları `::` ile kısaltıldı: `2001:DB8:184:4:0:0:0:A`.
4. İkisi de OPS-R2'nin LAN'larında. OPS-R2'nin bu portlardaki link-local adresi `FE80::2`. IPv6'da PC'nin gateway'i, router'ın o LAN'daki link-local adresidir.
