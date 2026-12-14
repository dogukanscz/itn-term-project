# Mülakat: bu rapora göre en olası 15 soru

Kaynak: 14.12.2026 gecesi, teslim edilen rapor üzerinden çıkarıldı. Cevaplar kısa tutuldu; 15-16 Aralık'ta tek tek üzerinden geçilecek.

## 1. Why is Engineering a /26 and Sales a /27? Why not something smaller?

*Konu: Topology / VLSM (E1)*

Engineering needs 60 hosts. A /27 gives only 30 usable addresses, so it is too small. A /26 gives 2^6-2 = 62 usable addresses, which is enough. Sales needs 25: a /28 (14) is too small and a /27 (30) is enough. Support (12) and Server (10) each get a /28 = 14 usable. We allocated largest first, starting from 192.168.84.0: .0/26, .64/27, .96/28, .112/28, .128/30.

## 2. What does the WAN link do, and why is it a /30?

*Konu: WAN link (E1)*

It joins the two routers (HQ-R1 G0/2 192.168.84.129, OPS-R2 G0/2 192.168.84.130). Only 2 devices are on this link. A /30 has 4 addresses: network .128, two usable addresses .129 and .130, broadcast .131. So no address is wasted. The cable is a cross-over cable because router to router is a like-to-like connection.

## 3. The handout says ISR 4331 with G0/1/0. Why do you have a 2911 with G0/2?

*Konu: Router model (E1)*

In my Packet Tracer 9.0.1 the 4331 only offered NIM-2T (serial) and NIM-ES2-4 (switch ports). Switch ports cannot take an IP address. The handout allows a 2911 in that case. G0/0/0 = G0/0, G0/0/1 = G0/1, G0/1/0 = G0/2 (WAN).

## 4. Explain `ip route 0.0.0.0 0.0.0.0 192.168.84.130` on HQ-R1. What does show ip route show?

*Konu: Routing configuration (E2)*

It is a default route: send every network the router does not know to OPS-R2 (192.168.84.130). HQ-R1 already knows its own LANs (.0/26, .64/27, .128/30) as directly connected (C and L lines). It learns the OPS LANs only through this route. In show ip route you see 'S* 0.0.0.0/0 [1/0] via 192.168.84.130' and the 'Gateway of last resort' line. OPS-R2 is the mirror: next hop 192.168.84.129.

## 5. How does SSH work on S1, and why is Telnet refused?

*Konu: Security configuration (E2)*

`ip domain-name company84.local` + `crypto key generate rsa` (1024 bits) create the key. `username admin secret cisco84` is the local user. `ip ssh version 2`. On the VTY lines, `login local` uses the local user, and `transport input ssh` allows only SSH, so Telnet is refused. The RSA key does not appear in show run; you check it with `show ip ssh`. `enable secret` is stored as an MD5 hash (type 5). `service password-encryption` only weakly encrypts the console/VTY passwords (type 7).

## 6. Why does S1 have `interface vlan 1` and `ip default-gateway`?

*Konu: S1 SVI*

A 2960 is a Layer 2 switch, and its ports have no IP. To manage it you give an IP to the VLAN 1 SVI: 192.168.84.2/26, the second usable address of Engineering. PC3 is in another subnet (Sales). For S1's reply to reach PC3 it must go to the router, so `ip default-gateway 192.168.84.1`. Without it the SSH from PC3 does not work.

## 7. What address does PC1 get, and why not .1-.10?

*Konu: DHCP configuration (E2)*

`ip dhcp excluded-address 192.168.84.1 192.168.84.10` keeps the first ten addresses out (router .1, S1 .2). So the pool starts at .11, and PC1 got 192.168.84.11. Sales is the same: .65-.74 excluded, the first one handed out is .75. The pool also gives the default-router (.1 / .65), the dns-server 192.168.84.126 and the domain-name company84.local. Check with `show ip dhcp binding`.

## 8. Add a PC5 to the Sales LAN. What address will it get and what do you do?

*Konu: Live change: new host*

Connect PC5 to S2 with a straight-through cable and set it to DHCP on the Desktop > IP Configuration screen. It gets the first free address in SALES-POOL. PC3 probably holds .75, so PC5 gets .76, with mask 255.255.255.224, gateway 192.168.84.65 and DNS .126. Check on HQ-R1 with `show ip dhcp binding`. A static host in Support would be e.g. 192.168.84.109 /28, gateway .97, DNS .126.

## 9. Change the Engineering pool to exclude the first 20 addresses / change the DNS server.

*Konu: Live change: DHCP pool*

`HQ-R1(config)# ip dhcp excluded-address 192.168.84.11 192.168.84.20` (or remove the old line with `no ip dhcp excluded-address 192.168.84.1 192.168.84.10` and write `... .1 .20`). For DNS: `ip dhcp pool ENG-POOL` then `dns-server <new address>`. Old clients keep their old address; on PC1 switch DHCP to Static and back to DHCP and it gets the new values (.21 or later). Save at the end with `copy running-config startup-config`.

## 10. Why is TTL=126 in the ping to SRV1, and why did the first two requests time out?

*Konu: Ping TTL / ARP in Packet Tracer*

The reply leaves SRV1 with TTL 128. Each router lowers it by 1, and it crosses two routers (OPS-R2, HQ-R1), so 126. In the first ping, PC1 and the routers on the way did not yet know the MAC address of the next hop. While they learned it with ARP, the first packets timed out. On the second ping the ARP entries were ready, so 0% loss.

## 11. Why is the destination of the request ff:ff:ff:ff:ff:ff while the reply is unicast? What is 0x0806? Why are some requests in the file not broadcast?

*Konu: C1 ARP (E3)*

My computer (192.168.1.6) does not know the MAC of 192.168.1.1, so it asks everyone with a broadcast (ff:ff:ff:ff:ff:ff). The router knows who is asking (sender MAC ba:18:65:98:21:39), so it replies only to it. The target MAC in the request is 00:00:00:00:00:00 because it is not known yet. EtherType 0x0806 = ARP (IPv4 is 0x0800). In the file, file no. 3, 5 and 12 are requests sent to a MAC that is already known, to check the entry, so they are unicast. 'ARP Announcement' is the phone telling everyone its own address. Only 8 and 9 belong to my ping.

## 12. Explain DORA. Why is the Request still sent from 0.0.0.0 to broadcast? Why are there two Discovers?

*Konu: C2 DHCP (E3)*

Discover (client looks for a server) -> Offer (192.168.1.1 offers 192.168.1.6) -> Request (client says 'I want this address') -> ACK (server confirms, lease 86400 s = 1 day). Client port 68, server port 67, UDP. Until the ACK arrives the address is not confirmed, so the Request also goes from 0.0.0.0 to broadcast. That way, if there are other servers, they also learn which offer was chosen. The first Discover (file no. 2) got no answer, so the computer sent it again about 1.5 s later. The Transaction ID 0x88f7bbaa is the same in all of them: it shows they belong to the same exchange. Option 54 = DHCP server identifier.

## 13. What is the CNAME in the answer, and what does TTL mean? Why do the query and the response have the same ID?

*Konu: C3 DNS (E3)*

www.mu.edu.tr is an alias (CNAME) of main.mu.edu.tr. The real IPv4 address comes in the A record of main.mu.edu.tr: 194.27.32.173. TTL is how many seconds the answer may be kept in the cache (824 s and 1996 s). The Transaction ID 0x4a29 is the same so the client can match the response to its own query. UDP, server port 53, client port 60731.

## 14. Read the relative seq/ack numbers in the three packets. What are MSS and SACK? How does the connection end?

*Konu: C4 TCP (E3)*

SYN Seq=0. SYN-ACK Seq=0, Ack=1 (the client's 0 + 1: 'I got your SYN'). ACK Seq=1, Ack=1. A SYN counts as 1 byte, so it adds 1. MSS = the most TCP data that fits in one segment (1460 bytes for me). Window Scale lets the receive window be larger. SACK = the receiver can say which pieces arrived, so only the missing ones are sent again. Timestamps are used to measure the round-trip time. NOP is only padding. At the end, file no. 9-11: FIN,ACK from the client, FIN,ACK from the server, then a final ACK, and the connection closes. Client port 51105 is ephemeral; server port 80 is HTTP.

## 15. How does PC1 get an IPv6 address with SLAAC, and where does SRV1's link-local FE80::2D0:BCFF:FE37:3AD7 come from?

*Konu: IPv6 (Q / E1)*

`ipv6 unicast-routing` makes HQ-R1 send Router Advertisements (RA). PC1 takes the prefix 2001:DB8:184:1::/64 from the RA and makes its own 64-bit interface ID. Its gateway is the router's link-local FE80::1. SRV1's link-local is EUI-64: MAC 00D0.BC37.3AD7, FFFE is put in the middle, and the 7th bit of the first byte is flipped (00 -> 02), giving 02D0:BCFF:FE37:3AD7. The subnet ID is the fourth group: 1 Eng, 2 Sales, 3 Support, 4 Servers, 5 WAN.
