# 4 - Rapor, teslim ve mülakat (Part D, Bölüm 8)

Bu dosya bir kontrol listesidir. Rapor İngilizce yazılır, tek PDF olur, en fazla 15 sayfa. Teslim: course LMS (dys.mu.edu.tr), son tarih 14.12.2026. Mülakat 17'sinde.

## 1. Rapor iskeleti

| Bölüm (başlık İngilizce) | Ne yazılır | Sayfa |
|---|---|---|
| **Cover Page** | Ad soyad, öğrenci numarası, **N** ve **X**. İlk sayfada, net. N ya da X yanlışsa bütün adres planı yanlış anahtarla notlanır. | 1 |
| **Part A - Addressing Design** | A1 IPv4 VLSM ve A2 IPv6 tabloların, `degerlerim.md`'deki sütunlarla. | 2 |
| **Network Topology** | Packet Tracer topoloji ekran görüntüsü: cihaz adları (`-84` son ekiyle) ve iki site notu okunur. Bir cümleyle 2911 kullandığını, nedenini (4331'in modül listesinde yönergedeki `G0/1/0` portunu veren bir NIM yok) ve arayüz adlarını (yönergedeki G0/0/0 → G0/0, G0/0/1 → G0/1, G0/1/0 → G0/2) yaz. | 1 |
| **Part B - Verification** | B5 ve B6'nın altı ekran görüntüsü (aşağıdaki liste), her birinin altında bir satır açıklama. | 3 |
| **Part C - Protocol Analysis** | C1-C4: her soruya kendi capture'ından, kendi cümlelerinle cevap ve ekran görüntüsü. | 6 |
| **AI Use Statement** | Bölüm 3'teki çerçeve. | 1 |

Sayfa sütunu bir öneridir. Toplam 15'i geçmesin; PDF'i bitirince sayfa sayısına bak. Ekran görüntülerini küçült ama okunur tut.

## 2. Ekran görüntüsü listesi

Packet Tracer:

- [ ] Topoloji: iki router, dört switch, dört PC, bir server, WAN hattı (iki router'ın G0/2 portları arasında), `HQ site` ve `OPS site` notları
- [ ] PC1'den SRV1'e ping (B5)
- [ ] PC4'ten PC1'e ping (B5)
- [ ] PC3'ten `ssh -l admin 192.168.84.2` ve başarılı giriş (`S1-84>` prompt'u) (B5)
- [ ] PC2 Web Browser'ında `http://www.company84.local` açılmış (B5)
- [ ] PC1'den SRV1'e IPv6 ping (B6)
- [ ] HQ-R1'de `show ipv6 interface brief` (B6)

Wireshark. **Kimlik kuralı:** her Wireshark ekran görüntüsünde ya Wireshark başlık çubuğu (title bar) ya da aynı ekranda `hostname` ve `whoami` çıktısını gösteren bir terminal görünmeli. Bir tanesinde bile eksikse R3'ten puan gider. Ayrıntı `3-wireshark.md` Hazırlık'ta.

- [ ] C1: `arp` filtresi, request ve reply
- [ ] C2: `dhcp` filtresi, dört DORA mesajı
- [ ] C3: `dns` filtresi, query ve response
- [ ] C4: `tcp.port == 80` filtresi, SYN, SYN-ACK, ACK
- [ ] C4: Follow > TCP Stream penceresi (HTTP isteğinin ve cevabının ilk satırı)
- [ ] Cevabını bir alandan okuduysan (Type, Transaction ID, lease time, flags, options) o paketin açık detay paneli

Part C cevaplarını kendi capture'ından, kendi kelimelerinle yaz. Yapmadığın bir capture hakkında AI cevabı teslim etmek yasak.

## 3. AI Use Statement

Zorunlu bölüm. Hiç AI kullanmasan bile yazılır ("No AI tools were used"). Üç şey içerir:

1. Hangi araçları kullandın
2. Hangi bölümler için
3. Bir veya iki örnek prompt

Açıkça yazılan kullanım cezalandırılmaz. Gizlenen kullanım mülakatta ortaya çıkarsa akademik dürüstlük kuralları işler. Yönergeye göre izinli: kavramları anlamak, hata mesajlarında yardım, raporun İngilizcesini düzeltmek. Yasak: yapmadığın capture hakkında AI cevabı, kendin kurmadığın `.pkt` ya da kendin almadığın `.pcapng`.

Bu projede Claude (Claude Code üzerinden) üç iş yaptı; üçünü de yaz: çalışma rehberlerini yazdı, Part A adres planını hesapladı, Part B komutlarını hazırlayıp satır satır açıkladı. Senin yaptıklarını da yaz: `.pkt` dosyasını sen kurdun ve komutları sen yazdın, capture'ları sen aldın, Part C cevaplarını kendi capture'larından sen yazdın. Sonradan başka bir iş için de kullanırsan (ör. raporun İngilizcesi) onu ekle; yapmadığın bir şeyi ekleme. Örnek prompt olarak gerçekten yazdığın bir mesajı İngilizceye çevirip koy.

```
AI Use Statement
Tools used: <araç adı>
Used for: <hangi bölümler, ne için>
Example prompts:
1. "<gerçekten yazdığın bir prompt>"
2. "<gerçekten yazdığın ikinci bir prompt>"
```

## 4. ZIP paketi

Ad: **ITN_<öğrenci numarası>.zip** (biçim: `ITN_20210802037.zip`, kendi numaranla).

| Dosya | Nereden gelir |
|---|---|
| `<öğrenci numarası>.pkt` | Packet Tracer, File > Save. Önce her cihazda `copy running-config startup-config`. |
| `<öğrenci numarası>_report.pdf` | Raporu yazdığın programdan PDF olarak dışa aktar. |
| `HQ-R1.txt`, `OPS-R2.txt`, `S1.txt` | Her cihazda `show running-config` çıktısının tamamı, düz metin. Nasıl alınacağı `2-packet-tracer.md` Kapanış'ta. Adlar tam olarak bunlar. |
| `C1_arp.pcapng`, `C2_dhcp.pcapng`, `C3_dns.pcapng`, `C4_tcp.pcapng` | Wireshark, File > Export Specified Packets > **Displayed**. |

Toplam 9 dosya. Mac'te Finder'da dokuzunu birlikte seç, sağ tık > Compress, oluşan `Archive.zip`'in adını değiştir. `.pkt` ya da capture dosyaları eksikse ilgili maddeler notlanamaz.

## 5. Teslim öncesi son kontrol

Rapor (20 puan):

- [ ] R1 (8): A1'de beş ağın hepsi, bütün sütunlar dolu (IPv4 6 puan). A2'de her router arayüzü ve SRV1 için global ve link-local (IPv6 2 puan).
- [ ] R2 (8): C1-C4'ün her alt sorusu cevaplı, ekran görüntüsü var (her biri 2).
- [ ] R3 (4): N ve X ilk sayfada ve doğru, bütün bölümler ve ekran görüntüleri var, her Wireshark görüntüsünde kimlik görünüyor, AI Use Statement var.
- [ ] Tek PDF, adı `<öğrenci numarası>_report.pdf`, en fazla 15 sayfa, İngilizce.

Çalışan proje (20 puan, asistan dosyalarını açıp bakar):

- [ ] W1 (5): HQ-R1, OPS-R2, S1'de hostname, banner, `enable secret`, şifrelenmiş parolalar; SSH v2 çalışıyor, Telnet reddediliyor; S1'e SVI adresinden ulaşılıyor.
- [ ] W2 (5): Router arayüzleri tabloya uygun ve up; PC4 ve SRV1 statik; iki DHCP pool doğru, PC1-PC3 doğru adres alıyor.
- [ ] W3 (5): İki default route, HQ ile OPS arası ping, `www.company84.local` çözülüyor, HTTP sayfası açılıyor.
- [ ] W4 (2): Bütün router arayüzlerinde IPv6 adresleri, PC1'den SRV1'e IPv6 ping.
- [ ] W5 (3): Dört capture Wireshark'ta açılıyor, istenen paketleri içeriyor.
- [ ] Altı ağ cihazının hepsinde `copy running-config startup-config` yapıldı, `.pkt` kaydedildi. Dosyayı kapatıp açınca ayarlar yerinde.
- [ ] `HQ-R1.txt`, `OPS-R2.txt`, `S1.txt` son değişiklikten sonra alındı.
- [ ] ZIP adı doğru, içinde 9 dosya. ZIP'i bir kez açıp dosyaları kontrol et.

Geç teslim cezası handout'ta boş bırakılmış ("__ % per day"). LMS'teki son saate bak, son saate bırakma.

## 6. Mülakat (60 puan)

**Kavram**
15 dakika, bir asistanla, kendi dosyaların üzerinden. Her madde tam, yarım ya da sıfır puan alır; yarım, kısmen doğru ya da ancak ipucuyla doğru demek. Anlatamadığın bir proje en fazla 40 puan alır, dosyalar ne kadar iyi olursa olsun. Mülakata gelmezsen bu 60 puan sıfır. Dört bölüm var:

| Madde | Puan | Ne istenir | Nereden çalışırsın |
|---|---|---|---|
| E1 | 10 | Topoloji ve adres planı: her alt ağ neden bu boyutta, hangi adres nerede, WAN hattı ne işe yarıyor | `1-adresleme.md` A1 ve A2 Anlat, `2-packet-tracer.md` B1 Anlat |
| E2 | 15 | Kendi `.pkt` dosyanda asistanın istediği küçük bir değişikliği canlı yapmak (10); güvenlik, DHCP ya da routing'den birini açıklamak (5) | `2-packet-tracer.md` B2, B4, B5 komut tabloları ve Anlat |
| E3 | 15 | Asistanın seçtiği capture'ını açıp paket paket anlatmak (10); içindeki bir alan hakkında bir soru (5) | `3-wireshark.md` Kavram, "Nereye bakarsın" tabloları ve Anlat |
| Q1-Q4 | 20 | Dört kısa kavram sorusu: switch ve router, ARP, DHCP, TCP ve UDP, subnetting, IPv6, SSH gibi | `0-temeller.md` Anlat, diğer dosyaların Anlat bölümleri |

**Yap**
1. Teslim ettiğin `.pkt`'nin bir kopyasını al (File > Save As, ör. `deneme.pkt`). Pratiği hep kopyada yap.
2. Kopyada küçük değişiklikler dene. Asistanın ne isteyeceğini bilmiyoruz; aşağıdakiler rehberdeki komutlarla yapılabilen olası örnekler:
   - Bir arayüzün `description`'ını değiştirmek (B3)
   - Banner metnini değiştirmek (B2)
   - Bir arayüzü `shutdown` yapıp `show ip interface brief`'te görmek, sonra `no shutdown` (B3)
   - Bir PC'yi DHCP'den Static'e almak ya da tersi (B3, B4)
   - Default route'u `no ip route ...` ile silip ping'in bozulduğunu görmek, sonra geri eklemek (B5)
   - DHCP hariç tutulan aralığı değiştirmek: eski satırı `no` ile silip yenisini yazmak (B4)
3. Her değişiklikte aynı sırayı izle: doğru moda gir, komutu yaz, bir `show` komutu ya da ping ile sonucu göster, ne yaptığını bir cümleyle söyle, `copy running-config startup-config`.
4. Dört capture'ının her birini Wireshark'ta aç, filtreyi uygula, her paketi sırayla sesli anlat: kim gönderdi, kime, neden, içinde önemli alan ne.
5. Projeni baştan sona sesli anlat (yönergenin tavsiyesi): topoloji, her alt ağın boyu, her konfigürasyon bloğunun işi, capture'lardaki her paketin anlamı.
6. Mülakatta `.pkt` dosyan, dört capture'ın ve raporun hemen açılabilir olsun. Mümkünse kendi Mac'inle git.

**Doğrula**
- Kâğıda bakmadan beş alt ağın network adresini, prefix'ini ve gateway'ini söyleyebiliyorsun.
- Kopya dosyada istenen bir değişikliği bir dakika içinde yapıp `show` ile gösterebiliyorsun.
- Her capture'da her paketin ne olduğunu, raporuna bakmadan anlatabiliyorsun.

**Anlat**
1. Topolojini ve adres planını iki dakikada anlat.
2. HQ-R1'in config'inden DHCP bölümünü satır satır açıkla.
3. C2 capture'ını aç ve dört mesajı sırayla anlat.

## Anlat cevapları

1. İki site: HQ (HQ-R1) ve OPS (OPS-R2). Beş ağ, hepsi `192.168.84.0/24` içinden. Engineering 60 host: `192.168.84.0/26`, gateway .1. Sales 25: `.64/27`, gateway .65. Support 12: `.96/28`, gateway .97. Server 10: `.112/28`, gateway .113. WAN 2: `.128/30`, HQ-R1 .129, OPS-R2 .130. Boyların nedeni `1-adresleme.md` Anlat cevapları A1'de.
2. Kendi config'inle cevapla. Satırların anlamı `2-packet-tracer.md` B4 komut tablosunda.
3. Kendi capture'ınla cevapla. Mesajların anlamı `3-wireshark.md` C2 Kavram'da.
