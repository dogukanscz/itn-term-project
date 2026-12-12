# Değerlerim

Bu sayfayı sen doldurursun. Diğer rehber dosyalarındaki `<...>` yer tutucularının (placeholder) yerine buradaki değerleri yazarsın. Kurallar `1-adresleme.md` içinde.

- N (öğrenci numaranın son iki hanesi): 
- X (N + 100): 

## Placeholder değerleri

| Placeholder | Değer | Hangi kural |
|---|---|---|
| `<N>` | | Öğrenci numarasının son iki hanesi |
| `<X>` | | N + 100 |
| `<ENG-NET>` | | Engineering network adresi |
| `<ENG-MASK>` | | Engineering maskesi (noktalı) |
| `<ENG-GW>` | | Engineering ilk kullanılabilir, HQ-R1 G0/0/0 |
| `<S1-SVI>` | | Engineering ikinci kullanılabilir, S1 interface VLAN 1 |
| `<SALES-NET>` | | Sales network adresi |
| `<SALES-MASK>` | | Sales maskesi |
| `<SALES-GW>` | | Sales ilk kullanılabilir, HQ-R1 G0/0/1 |
| `<SUP-NET>` | | Support network adresi |
| `<SUP-MASK>` | | Support maskesi |
| `<SUP-GW>` | | Support ilk kullanılabilir, OPS-R2 G0/0/0 |
| `<PC4-IP>` | | Support son kullanılabilir |
| `<SRV-NET>` | | Server network adresi |
| `<SRV-MASK>` | | Server maskesi |
| `<SRV-GW>` | | Server ilk kullanılabilir, OPS-R2 G0/0/1 |
| `<SRV1-IP>` | | Server son kullanılabilir |
| `<WAN-NET>` | | WAN network adresi |
| `<WAN-MASK>` | | WAN maskesi |
| `<WAN-HQ>` | | WAN ilk kullanılabilir, HQ-R1 G0/1/0 |
| `<WAN-OPS>` | | WAN ikinci kullanılabilir, OPS-R2 G0/1/0 |

## DHCP hariç tutulan aralıklar (B4)

Alt ağın ilk on adresi: network'ten sonraki ilk adresten başlayıp on adres.

- Engineering: ________ - ________
- Sales: ________ - ________

## A1 - IPv4 VLSM planı (rapor tablosu)

| Network | Network address | Prefix / Subnet mask | First usable | Last usable | Broadcast | Usable hosts | Default gateway |
|---|---|---|---|---|---|---|---|
| Engineering LAN | | | | | | | |
| Sales LAN | | | | | | | |
| Support LAN | | | | | | | |
| Server LAN | | | | | | | |
| WAN link HQ-OPS | | | | | | | |

## A2 - IPv6 planı (rapor tablosu)

| Device | Interface | Network | Global unicast address | Link-local address |
|---|---|---|---|---|
| HQ-R1 | G0/0/0 | Engineering | | |
| HQ-R1 | G0/0/1 | Sales | | |
| HQ-R1 | G0/1/0 | WAN | | |
| OPS-R2 | G0/0/0 | Support | | |
| OPS-R2 | G0/0/1 | Server | | |
| OPS-R2 | G0/1/0 | WAN | | |
| SRV1 | FastEthernet0 | Server | | |

2911 kullanıyorsan Interface sütununa `G0/0`, `G0/1`, `G0/2` yaz (eşleme `2-packet-tracer.md` B1'de).
SRV1'in link-local adresini B6'dan sonra SRV1'in IP Configuration penceresindeki Link Local Address alanından oku.
