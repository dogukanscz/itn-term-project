# Değerlerim

Bu sayfadaki değerler N = 84 için hesaplandı. Diğer rehber dosyalarındaki `<...>` yer tutucularının (placeholder) yerine buradaki değerler gelir. Yöntem `1-adresleme.md` içinde, bu projedeki hesabın açıklaması aşağıda "A1 nasıl bulundu" başlığında.

- N (öğrenci numaranın son iki hanesi): 84
- X (N + 100): 184
- Router: Cisco 2911. Yönergedeki `G0/0/0` → `G0/0`, `G0/0/1` → `G0/1`, `G0/1/0` → `G0/2`.

## Placeholder değerleri

| Placeholder | Değer | Hangi kural |
|---|---|---|
| `<N>` | 84 | Öğrenci numarasının son iki hanesi |
| `<X>` | 184 | N + 100 |
| `<ENG-NET>` | 192.168.84.0 | Engineering network adresi |
| `<ENG-MASK>` | 255.255.255.192 (/26) | Engineering maskesi (noktalı) |
| `<ENG-GW>` | 192.168.84.1 | Engineering ilk kullanılabilir, HQ-R1 G0/0 |
| `<S1-SVI>` | 192.168.84.2 | Engineering ikinci kullanılabilir, S1 interface VLAN 1 |
| `<SALES-NET>` | 192.168.84.64 | Sales network adresi |
| `<SALES-MASK>` | 255.255.255.224 (/27) | Sales maskesi |
| `<SALES-GW>` | 192.168.84.65 | Sales ilk kullanılabilir, HQ-R1 G0/1 |
| `<SUP-NET>` | 192.168.84.96 | Support network adresi |
| `<SUP-MASK>` | 255.255.255.240 (/28) | Support maskesi |
| `<SUP-GW>` | 192.168.84.97 | Support ilk kullanılabilir, OPS-R2 G0/0 |
| `<PC4-IP>` | 192.168.84.110 | Support son kullanılabilir |
| `<SRV-NET>` | 192.168.84.112 | Server network adresi |
| `<SRV-MASK>` | 255.255.255.240 (/28) | Server maskesi |
| `<SRV-GW>` | 192.168.84.113 | Server ilk kullanılabilir, OPS-R2 G0/1 |
| `<SRV1-IP>` | 192.168.84.126 | Server son kullanılabilir |
| `<WAN-NET>` | 192.168.84.128 | WAN network adresi |
| `<WAN-MASK>` | 255.255.255.252 (/30) | WAN maskesi |
| `<WAN-HQ>` | 192.168.84.129 | WAN ilk kullanılabilir, HQ-R1 G0/2 |
| `<WAN-OPS>` | 192.168.84.130 | WAN ikinci kullanılabilir, OPS-R2 G0/2 |

## DHCP hariç tutulan aralıklar (B4)

Alt ağın ilk on adresi: network'ten sonraki ilk adresten başlayıp on adres.

- Engineering: 192.168.84.1 - 192.168.84.10
- Sales: 192.168.84.65 - 192.168.84.74

## A1 - IPv4 VLSM planı (rapor tablosu)

| Network | Network address | Prefix / Subnet mask | First usable | Last usable | Broadcast | Usable hosts | Default gateway |
|---|---|---|---|---|---|---|---|
| Engineering LAN | 192.168.84.0 | /26, 255.255.255.192 | 192.168.84.1 | 192.168.84.62 | 192.168.84.63 | 62 | 192.168.84.1 |
| Sales LAN | 192.168.84.64 | /27, 255.255.255.224 | 192.168.84.65 | 192.168.84.94 | 192.168.84.95 | 30 | 192.168.84.65 |
| Support LAN | 192.168.84.96 | /28, 255.255.255.240 | 192.168.84.97 | 192.168.84.110 | 192.168.84.111 | 14 | 192.168.84.97 |
| Server LAN | 192.168.84.112 | /28, 255.255.255.240 | 192.168.84.113 | 192.168.84.126 | 192.168.84.127 | 14 | 192.168.84.113 |
| WAN link HQ-OPS | 192.168.84.128 | /30, 255.255.255.252 | 192.168.84.129 | 192.168.84.130 | 192.168.84.131 | 2 | HQ-R1 192.168.84.129, OPS-R2 192.168.84.130 |

## A1 nasıl bulundu

Elimizde 192.168.84.0 ile 192.168.84.255 arası 256 adres var. Her ağa yan yana duran bir parça veriyoruz. Parça boyu yalnız 4, 8, 16, 32, 64 ya da 128 olabilir.

```
her █ = 4 adres

Engineering  ████████████████   64 adres   .0   - .63
Sales        ████████           32 adres   .64  - .95
Support      ████               16 adres   .96  - .111
Server       ████               16 adres   .112 - .127
WAN          █                   4 adres   .128 - .131
boş          ░░░░░░░ ...       124 adres   .132 - .255
```

1. **Sıra:** en çok cihaz isteyen ağ önce gelir: 60, 25, 12, 10, 2.
2. **Boy:** cihaz sayısına 2 ekle, bunu karşılayan en küçük parçayı seç. Her parçada iki adres cihaza verilmez: ilki ağın adı (network), sonuncusu herkese duyuru adresi (broadcast).
   - Engineering: 60 + 2 = 62, 64'lük parça yeter (32 yetmez). 64'lük parçanın etiketi `/26`.
   - Sales: 25 + 2 = 27, 32'lik parça, `/27`.
   - Support: 12 + 2 = 14, 16'lık parça, `/28`.
   - Server: 10 + 2 = 12, 16'lık parça (8 yetmez), `/28`.
   - WAN: 2 + 2 = 4, 4'lük parça, `/30`.
3. **Başlangıç:** her parça bir öncekinin bittiği yerde başlar. Engineering .63'te bitti, Sales .64'te başlar.
4. **İçi:** parçanın ilk adresi network, sonuncusu broadcast, arası cihazlara. Router ilk kullanılabilir adresi alır (gateway). Yönerge gereği S1 ikinciyi, PC4 ve SRV1 kendi ağlarının sonuncusunu alır.

Prefix ile maske aynı bilginin iki yazılışıdır: `/26` = `255.255.255.192`. Maskenin son sayısı 256 eksi parça boyudur: 256 - 64 = 192.

## A2 - IPv6 planı (rapor tablosu)

Blok `2001:DB8:184::/48`. Her ağ bir /64 alır; ağın numarası dördüncü grupta yazar (1 Engineering, 2 Sales, 3 Support, 4 Server, 5 WAN).

| Device | Interface | Network | Global unicast address | Link-local address |
|---|---|---|---|---|
| HQ-R1 | G0/0 | Engineering, 2001:DB8:184:1::/64 | 2001:DB8:184:1::1/64 | FE80::1 |
| HQ-R1 | G0/1 | Sales, 2001:DB8:184:2::/64 | 2001:DB8:184:2::1/64 | FE80::1 |
| HQ-R1 | G0/2 | WAN, 2001:DB8:184:5::/64 | 2001:DB8:184:5::1/64 | FE80::1 |
| OPS-R2 | G0/0 | Support, 2001:DB8:184:3::/64 | 2001:DB8:184:3::1/64 | FE80::2 |
| OPS-R2 | G0/1 | Server, 2001:DB8:184:4::/64 | 2001:DB8:184:4::1/64 | FE80::2 |
| OPS-R2 | G0/2 | WAN, 2001:DB8:184:5::/64 | 2001:DB8:184:5::2/64 | FE80::2 |
| SRV1 | FastEthernet0 | Server, 2001:DB8:184:4::/64 | 2001:DB8:184:4::A/64 | B6'dan sonra SRV1'den okunacak |

PC4'ün adresi (rapor tablosunda yok, B6'da gerekiyor): `2001:DB8:184:3::B/64`.

Interface sütunu 2911'in adlarıyla yazıldı; raporda yönergedeki adların karşılığını bir cümleyle belirt (eşleme sayfanın başında).
SRV1'in link-local adresini B6'dan sonra SRV1'in IP Configuration penceresindeki Link Local Address alanından oku.
