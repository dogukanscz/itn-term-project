#!/usr/bin/env python3
"""Raporu HTML'den PDF'e cevirir.

Girdiler (hepsi rapor/ altinda, git'e girmez):
  bilgi.txt      ad, ogrenci numarasi, SRV1 link-local, PC1 adresi
  partc.html     Part C soru ve cevaplari (ogrencinin cevaplari, Ingilizce)
  ai.html        AI Use Statement
  ss/NN.jpg      ekran goruntuleri (01..15)
Cikti: rapor/rapor.html ve teslim/<numaradaki rakamlar>_report.pdf (numarada rakam yoksa teslim/rapor_taslak.pdf)
Calistirma: python3 -I araclar/rapor_yap.py
"""
import html
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAPOR = ROOT / "rapor"
TESLIM = ROOT / "teslim"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def bilgi():
    out = {"ad": "", "no": "", "srv1_ll": "", "pc1": ""}
    keys = [("Ad Soyad", "ad"), ("Öğrenci No", "no"), ("SRV1 Link Local", "srv1_ll"), ("PC1 IPv4", "pc1")]
    p = RAPOR / "bilgi.txt"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if ":" not in line:
                continue
            for prefix, key in keys:
                if line.startswith(prefix):
                    # deger son ':' den sonra degil, ilk "): " ya da ": " den sonra gelir
                    m = re.match(r"^[^:]*?(?:\([^)]*\))?\s*:\s*(.*)$", line)
                    out[key] = (m.group(1) if m else "").strip()
    return out


def px_width(f):
    """PNG/JPEG piksel genisligi (bulunamazsa 0)."""
    d = f.read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(d[16:20], "big")
    i = 2
    while i + 9 < len(d) and d[i] == 0xFF:
        if d[i + 1] in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(d[i + 7:i + 9], "big")
        i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    return 0


def fig(num, caption, cls=""):
    """Ekran goruntusu; dosya yoksa gri kutu. 'full' sinifi: tam genislik, en fazla ~200 px/inc."""
    for ext in ("jpg", "png"):
        f = RAPOR / "ss" / f"{num}.{ext}"
        if f.exists():
            w = px_width(f) if "full" in cls else 0
            style = f' style="max-width:min(100%,{w * 25.4 / 200:.1f}mm)"' if w else ""
            body = f'<img src="ss/{num}.{ext}" alt=""{style}>'
            break
    else:
        body = f'<div class="missing">screenshot {num} missing</div>'
    return f'<figure class="{cls}">{body}<figcaption>{caption}</figcaption></figure>'


def expand(fragment):
    """{{fig:NN|caption}} ve {{fig:NN|caption|sinif}} isaretlerini acar."""
    def rep(m):
        parts = m.group(1).split("|")
        return fig(parts[0].strip(), parts[1].strip() if len(parts) > 1 else "", parts[2].strip() if len(parts) > 2 else "")
    return re.sub(r"\{\{fig:(.*?)\}\}", rep, fragment, flags=re.S)


def read(name, default):
    p = RAPOR / name
    return p.read_text(encoding="utf-8") if p.exists() else default


CSS = """
@page { size: A4; margin: 15mm 15mm 16mm 15mm; }
* { box-sizing: border-box; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10pt; line-height: 1.38; color: #111; margin: 0; }
h1 { font-size: 15pt; margin: 0 0 6pt; padding-bottom: 3pt; border-bottom: 1.2pt solid #222; break-after: avoid; }
h2 { font-size: 11.5pt; margin: 11pt 0 4pt; break-after: avoid; }
h3 { font-size: 10pt; margin: 8pt 0 2pt; break-after: avoid; }
p { margin: 0 0 5pt; }
ul { margin: 0 0 5pt; padding-left: 15pt; }
li { margin: 0 0 1.5pt; }
code, .mono { font-family: Menlo, Consolas, monospace; font-size: 8.6pt; }
table { border-collapse: collapse; width: 100%; margin: 3pt 0 7pt; font-size: 8.4pt; break-inside: avoid; }
th, td { border: 0.6pt solid #777; padding: 2.2pt 3.5pt; text-align: left; vertical-align: top; }
th { background: #e9edf2; font-weight: 600; }
td.n, th.n { text-align: right; }
section { break-before: page; }
section.first { break-before: auto; }
figure { margin: 5pt 0 8pt; break-inside: avoid; text-align: center; }
figure img { max-width: 100%; max-height: 118mm; border: 0.6pt solid #999; }
figure.half img { max-height: 78mm; }
figure.tall img { max-height: 150mm; }
figure.full img { max-height: 235mm; }
figcaption { font-size: 8.4pt; color: #333; margin-top: 2pt; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6pt 8pt; align-items: start; }
.grid2 figure { margin: 2pt 0 4pt; }
.missing { border: 0.8pt dashed #999; background: #f1f1f1; color: #777; height: 60mm; display: flex; align-items: center; justify-content: center; font-size: 9pt; }
.cover { height: 262mm; display: flex; flex-direction: column; justify-content: center; }
.cover .course { font-size: 11pt; color: #333; margin-bottom: 10pt; }
.cover .title { font-size: 23pt; font-weight: 700; line-height: 1.2; margin-bottom: 22pt; }
.cover table { width: 118mm; font-size: 11pt; margin: 0; }
.cover td { border: none; border-bottom: 0.6pt solid #bbb; padding: 5pt 4pt; }
.cover td:first-child { color: #444; width: 44mm; }
.cover .key { font-size: 15pt; font-weight: 700; }
.q { font-weight: 600; margin: 7pt 0 2pt; break-after: avoid; }
.note { font-size: 8.8pt; color: #222; }
"""


def build():
    b = bilgi()
    e = html.escape
    srv1_ll = e(b["srv1_ll"]) or "(read from SRV1)"
    pc1 = e(b["pc1"]) or "192.168.84.11"
    partc = expand(read("partc.html", "<p>(Part C answers are not written yet.)</p>").replace("{{PC1}}", pc1))
    ai = read("ai.html", "<p>(AI Use Statement is not written yet.)</p>")

    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>ITN Term Project Report</title><style>{CSS}</style></head><body>

<div class="cover">
  <div class="course">CCNA: Introduction to Networks (ITN) · Computer Engineering, MSKÜ · Term Project Report</div>
  <div class="title">Design, Build and Analyse<br>a Two-Site Network</div>
  <table>
    <tr><td>Name</td><td>{e(b['ad']) or '&nbsp;'}</td></tr>
    <tr><td>Student number</td><td>{e(b['no']) or '&nbsp;'}</td></tr>
    <tr><td>N (last two digits)</td><td class="key">84</td></tr>
    <tr><td>X (N + 100)</td><td class="key">184</td></tr>
    <tr><td>IPv4 block</td><td class="mono">192.168.84.0/24</td></tr>
    <tr><td>IPv6 block</td><td class="mono">2001:DB8:184::/48</td></tr>
    <tr><td>Domain name</td><td class="mono">company84.local</td></tr>
    <tr><td>Instructor</td><td>Assoc. Prof. Dr. Enis Karaarslan</td></tr>
    <tr><td>Date</td><td>14 December 2026</td></tr>
  </table>
</div>

<section>
<h1>Part A: Addressing Design</h1>
<h2>A1. IPv4 VLSM plan (192.168.84.0/24)</h2>
<p>Subnets are allocated largest first, starting from 192.168.84.0. Each network gets the smallest block that holds its required hosts plus the network and broadcast addresses. The router interface takes the first usable address of every LAN.</p>
<table>
<tr><th>Network</th><th class="n">Required hosts</th><th>Network address</th><th>Prefix and subnet mask</th><th>First usable</th><th>Last usable</th><th>Broadcast</th><th class="n">Usable hosts</th><th>Default gateway (router interface)</th></tr>
<tr><td>Engineering LAN</td><td class="n">60</td><td>192.168.84.0</td><td>/26, 255.255.255.192</td><td>192.168.84.1</td><td>192.168.84.62</td><td>192.168.84.63</td><td class="n">62</td><td>192.168.84.1 (HQ-R1 G0/0)</td></tr>
<tr><td>Sales LAN</td><td class="n">25</td><td>192.168.84.64</td><td>/27, 255.255.255.224</td><td>192.168.84.65</td><td>192.168.84.94</td><td>192.168.84.95</td><td class="n">30</td><td>192.168.84.65 (HQ-R1 G0/1)</td></tr>
<tr><td>Support LAN</td><td class="n">12</td><td>192.168.84.96</td><td>/28, 255.255.255.240</td><td>192.168.84.97</td><td>192.168.84.110</td><td>192.168.84.111</td><td class="n">14</td><td>192.168.84.97 (OPS-R2 G0/0)</td></tr>
<tr><td>Server LAN</td><td class="n">10</td><td>192.168.84.112</td><td>/28, 255.255.255.240</td><td>192.168.84.113</td><td>192.168.84.126</td><td>192.168.84.127</td><td class="n">14</td><td>192.168.84.113 (OPS-R2 G0/1)</td></tr>
<tr><td>WAN link HQ-OPS</td><td class="n">2</td><td>192.168.84.128</td><td>/30, 255.255.255.252</td><td>192.168.84.129</td><td>192.168.84.130</td><td>192.168.84.131</td><td class="n">2</td><td>HQ-R1 G0/2: 192.168.84.129<br>OPS-R2 G0/2: 192.168.84.130</td></tr>
</table>
<p class="note">Fixed host addresses: S1 management SVI (VLAN 1) 192.168.84.2, the second usable address of Engineering; PC4 192.168.84.110 and SRV1 192.168.84.126, the last usable addresses of their subnets. DHCP excluded ranges on HQ-R1: 192.168.84.1 to 192.168.84.10 and 192.168.84.65 to 192.168.84.74. Addresses 192.168.84.132 to 192.168.84.255 are unused.</p>

<h2>A2. IPv6 plan (2001:DB8:184::/48)</h2>
<p>Every network is a /64 whose subnet ID is the fourth group: 1 Engineering, 2 Sales, 3 Support, 4 Servers, 5 WAN.</p>
<table>
<tr><th>Device</th><th>Interface</th><th>Network</th><th>Global unicast address</th><th>Link-local address</th></tr>
<tr><td>HQ-R1</td><td>G0/0</td><td>Engineering, 2001:DB8:184:1::/64</td><td>2001:DB8:184:1::1/64</td><td>FE80::1</td></tr>
<tr><td>HQ-R1</td><td>G0/1</td><td>Sales, 2001:DB8:184:2::/64</td><td>2001:DB8:184:2::1/64</td><td>FE80::1</td></tr>
<tr><td>HQ-R1</td><td>G0/2</td><td>WAN, 2001:DB8:184:5::/64</td><td>2001:DB8:184:5::1/64</td><td>FE80::1</td></tr>
<tr><td>OPS-R2</td><td>G0/0</td><td>Support, 2001:DB8:184:3::/64</td><td>2001:DB8:184:3::1/64</td><td>FE80::2</td></tr>
<tr><td>OPS-R2</td><td>G0/1</td><td>Servers, 2001:DB8:184:4::/64</td><td>2001:DB8:184:4::1/64</td><td>FE80::2</td></tr>
<tr><td>OPS-R2</td><td>G0/2</td><td>WAN, 2001:DB8:184:5::/64</td><td>2001:DB8:184:5::2/64</td><td>FE80::2</td></tr>
<tr><td>SRV1</td><td>FastEthernet0</td><td>Servers, 2001:DB8:184:4::/64</td><td>2001:DB8:184:4::A/64</td><td>{srv1_ll} (generated by SRV1)</td></tr>
</table>
<p class="note">PC4 uses 2001:DB8:184:3::B/64. PC4 and SRV1 use FE80::2 as their IPv6 default gateway; PC1 to PC3 use SLAAC.</p>
<p class="note"><b>Router model and interface names.</b> The routers are Cisco 2911, which the handout allows when Packet Tracer has no NIM with a routed Gigabit Ethernet port for the ISR 4331. In Packet Tracer 9.0.1 the NIM slot of the 4331 takes only the NIM-2T (serial ports) and the NIM-ES2-4 (switch ports, which cannot take an IP address), so GigabitEthernet0/1/0 cannot be added. Interface mapping: handout G0/0/0 = G0/0, G0/0/1 = G0/1, G0/1/0 = G0/2 (WAN link).</p>
</section>

<section>
<h1>Network Topology</h1>
{fig('01', 'Packet Tracer topology: HQ site (HQ-R1-84, S1-84, S2-84, PC1 to PC3) and OPS site (OPS-R2-84, S3-84, S4-84, PC4, SRV1), joined by a cross-over cable (Cisco 2911 routers, see the note in Part A).', 'tall')}
<p class="note">The MOTD banner on HQ-R1, OPS-R2 and S1 reads "Authorized access only - TechPark 84"; it is typed with a plain hyphen.</p>
</section>

<section class="first">
<h1>Part B: Verification</h1>
{fig('02', 'B5. Ping from PC1 (Engineering, DHCP client) to SRV1, 192.168.84.126. In the first run two requests time out because the devices on the way first have to learn MAC addresses with ARP; the repeated ping has 0% loss.', 'full')}
{fig('03', f'B5. Ping from PC4 (192.168.84.110, Support) to PC1 ({pc1}).', 'full')}
{fig('04', 'B5. <code>ssh -l admin 192.168.84.2</code> from PC3 (Sales): the first password attempt is rejected, the second one succeeds and the S1-84 prompt appears.', 'full')}
{fig('05', 'B5. PC2 web browser opens http://www.company84.local: SRV1 resolves the name (DNS A record) and serves the page (HTTP).', 'full')}
{fig('06', 'B6. IPv6 ping from PC1 to SRV1, 2001:DB8:184:4::A.', 'full')}
{fig('07', 'B6. <code>show ipv6 interface brief</code> on HQ-R1: three interfaces up, each with FE80::1 and its global address.', 'full')}
</section>

<section>
<h1>Part C: Protocol Analysis with Wireshark</h1>
<p class="note">All captures were made on my own computer on the Wi-Fi interface (en0). Each screenshot shows a terminal with the output of <code>hostname</code> and <code>whoami</code>.</p>
{partc}
</section>

<section>
<h1>AI Use Statement</h1>
{ai}
</section>
</body></html>"""
    out_html = RAPOR / "rapor.html"
    out_html.write_text(doc, encoding="utf-8")
    TESLIM.mkdir(exist_ok=True)
    no = re.sub(r"\D", "", b["no"])
    pdf = TESLIM / (f"{no}_report.pdf" if no else "rapor_taslak.pdf")
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", out_html.as_uri()], capture_output=True, text=True, timeout=120)
    if not pdf.exists():
        print("PDF olusmadi:", r.stderr[-600:])
        sys.exit(1)
    data = pdf.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", data))
    print(f"PDF: {pdf}  sayfa: {pages}  boyut: {len(data) // 1024} KB")
    missing = sorted(set(re.findall(r"screenshot (\d+) missing", doc)))
    if missing:
        print("Eksik ekran goruntuleri:", ", ".join(missing))
    if not b["ad"]:
        print("Uyari: rapor/bilgi.txt icinde ad bos; kapakta isim yok.")


if __name__ == "__main__":
    build()
