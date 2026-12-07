# Topologi Cisco Packet Tracer — UNPAM Skala Nyata (Versi 2)
# Menyertakan WLC, Multi-VLAN, Load-Balanced RADIUS

Versi PT yang direkomendasikan: **8.2.x**
Presentasi: Infrastruktur Inti vs Implementasi RF di 4 Kampus UNPAM

---

## Diagram Topologi Lengkap

```
                          ┌──────────────────┐
                          │    INTERNET      │
                          │   (Cloud-PT)     │
                          └────────┬─────────┘
                                   │ 203.0.113.0/30
                          ┌────────┴─────────┐
                          │   ISP-Router     │
                          │  (Router 2911)   │
                          └────────┬─────────┘
                                   │
                    ┌──────────────┴───────────────────┐
                    │      Core-Router-UNPAM           │
                    │  (Cisco 4321 / Router-PT-AC)     │
                    │  OSPF | NAT | QoS Gold/Premium   │
                    └──────┬───────────────────────────┘
                           │ Gi0/1
                    ┌──────┴──────────────────┐
                    │    Core-Switch (L3)      │
                    │    (Cisco 3650/3850)     │
                    │    Multi-VLAN Trunk      │
                    └──┬────────┬─────────────┘
                       │        │
            ┌──────────┘        └──────────────────┐
            │                                      │
   ┌────────┴───────┐                   ┌──────────┴───────┐
   │  Server Farm   │                   │   WLC-Central    │
   │  VLAN 10       │                   │  (Wireless LAN   │
   │                │                   │   Controller)    │
   │ [RADIUS-1]     │                   │  Kelola semua AP │
   │ 10.0.1.100     │                   │  di 4 kampus via │
   │ [RADIUS-2]     │                   │  WAN tunnel      │
   │ 10.0.1.101     │                   └──────────────────┘
   │ [DNS/NTP]      │
   │ 10.0.1.102     │
   └────────────────┘

   WAN Links (Serial DCE dari Core ke tiap kampus):
   
   Core Se0/3/0 ─────────────────── Router-Viktor Se0/3/0
   Core Se0/3/1 ─────────────────── Router-Pusat  Se0/3/0
   Core Se0/2/0 ─────────────────── Router-Witana Se0/3/0
   Core Se0/2/1 ─────────────────── Router-Serang Se0/3/0

═══════════════════════════════════════════════════════════
   DETAIL KAMPUS VIKTOR (representasi skala terbesar)
═══════════════════════════════════════════════════════════

   Router-Viktor (2911)
        │ Gi0/0
   ┌────┴───────────────────────┐
   │  Dist-Switch-Viktor (L3)   │
   │  (Cisco 3560 / 3650)       │
   │  Trunk ke semua VLAN       │
   └──┬──────┬────────┬─────────┘
      │      │        │
   VLAN      VLAN     VLAN
   10(GdgA)  20(GdgB)  30(GdgC)
      │        │          │
  [Acc-Sw A]  [Acc-Sw B] [Acc-Sw C]
  (2960-24TT) (2960-24TT)(2960-24TT)
      │           │          │
  [AP-Vkt-A]  [AP-Vkt-B] [AP-Vkt-C]
  SSID: Kampus-Mahasiswa (semua)
  Channel: 1 / 6 / 11 (bergantian per AP)
      │
  [Laptop-TI]  [Laptop-SI]  [Laptop-DKV]
  (DHCP dari VLAN masing-masing)

═══════════════════════════════════════════════════════════
   DETAIL KAMPUS SERANG (pembanding/benchmark)
═══════════════════════════════════════════════════════════

   Router-Serang (2911)
        │ Gi0/0
   [Switch-Serang (2960-24TT)]
        │
   [AP-Serang]
   SSID: Kampus-Mahasiswa
   Channel: 1
   WPA2-Enterprise → RADIUS 10.0.1.100
        │
   [Laptop-Mhs-Serang]
```

---

## Daftar Perangkat (Versi Lengkap)

| No  | Nama di PKT         | Tipe PKT                | Kampus/Fungsi               |
|-----|---------------------|-------------------------|-----------------------------|
| 1   | Cloud-PT            | Cloud-PT                | Internet                    |
| 2   | ISP-Router          | Router 2911             | Uplink ISP                  |
| 3   | Core-Router-UNPAM   | Router 4321 / PT-AC     | Hub sentral 4 kampus        |
| 4   | Core-Switch-HQ      | Switch 3650              | Distribution HQ             |
| 5   | RADIUS-Server-1     | Server-PT               | AAA primary                 |
| 6   | RADIUS-Server-2     | Server-PT               | AAA backup/secondary        |
| 7   | DNS-NTP-Server      | Server-PT               | DNS & NTP                   |
| 8   | WLC-Central         | *lihat catatan*         | Wireless Controller         |
| 9   | Router-Viktor       | Router 2911             | Kampus Viktor               |
| 10  | Dist-Switch-Viktor  | Switch 3650              | Distribution Viktor         |
| 11  | Acc-Switch-Viktor-A | Switch 2960-24TT        | Access layer Gdg A          |
| 12  | Acc-Switch-Viktor-B | Switch 2960-24TT        | Access layer Gdg B          |
| 13  | Acc-Switch-Viktor-C | Switch 2960-24TT        | Access layer Gdg C          |
| 14  | AP-Viktor-A         | Access Point (WAP)      | SSID Kampus-Mahasiswa Ch1   |
| 15  | AP-Viktor-B         | Access Point (WAP)      | SSID Kampus-Mahasiswa Ch6   |
| 16  | AP-Viktor-C         | Access Point (WAP)      | SSID Kampus-Mahasiswa Ch11  |
| 17  | Router-Pusat        | Router 2911             | Kampus Pusat                |
| 18  | Switch-Pusat        | Switch 2960-24TT        | Access layer Pusat          |
| 19  | AP-Pusat            | Access Point (WAP)      | SSID Kampus-Mahasiswa       |
| 20  | Router-Witana       | Router 2911             | Kampus Witana               |
| 21  | Switch-Witana       | Switch 2960-24TT        | Access layer Witana         |
| 22  | AP-Witana           | Access Point (WAP)      | SSID Kampus-Mahasiswa       |
| 23  | Router-Serang       | Router 2911             | Kampus Serang               |
| 24  | Switch-Serang       | Switch 2960-24TT        | Access layer Serang         |
| 25  | AP-Serang           | Access Point (WAP)      | SSID Kampus-Mahasiswa       |
| 26  | Laptop-TI           | Laptop-PT + WPC300N     | End user Viktor (TI)        |
| 27  | Laptop-DKV          | Laptop-PT + WPC300N     | End user Viktor (DKV)       |
| 28  | Laptop-Dosen        | Laptop-PT + WPC300N     | End user Premium            |
| 29  | Laptop-Serang       | Laptop-PT + WPC300N     | End user benchmark          |

> **WLC di PKT**: Packet Tracer tidak memiliki device WLC dedicated.
> Gunakan Server-PT berlabel "WLC-Central" sebagai representasi konseptual,
> dan jelaskan saat presentasi bahwa di dunia nyata ini adalah Cisco WLC 3504/5520.
> Fungsinya divisualisasikan lewat konfigurasi AP yang seragam.

---

## VLAN Plan — Kampus Viktor (Multi-VLAN)

| VLAN ID | Nama          | Subnet            | Peruntukannya              |
|---------|---------------|-------------------|----------------------------|
| 10      | Mahasiswa-GdgA| 192.168.10.0/22   | Mahasiswa Gedung A         |
| 20      | Mahasiswa-GdgB| 192.168.20.0/22   | Mahasiswa Gedung B         |
| 30      | Mahasiswa-GdgC| 192.168.30.0/22   | Mahasiswa Gedung C         |
| 40      | Dosen-Viktor  | 192.168.40.0/23   | Dosen semua gedung         |
| 50      | Management    | 10.3.0.0/24       | AP, Switch management      |
| 99      | Native        | —                 | Trunk native VLAN          |

Setiap VLAN punya DHCP pool sendiri → total pool = 3 × 1022 + 510 = 3.566 alamat
Masih kurang untuk 22.500 device? Tambah VLAN per lantai gedung.

---

## Konfigurasi Dist-Switch Viktor (Multi-VLAN Trunk)

```
! Dist-Switch-Viktor — Cisco 3650 / Multilayer Switch
enable
configure terminal
hostname Dist-Switch-Viktor

! Buat VLAN
vlan 10
 name Mahasiswa-GdgA
vlan 20
 name Mahasiswa-GdgB
vlan 30
 name Mahasiswa-GdgC
vlan 40
 name Dosen-Viktor
vlan 50
 name Management

! SVI (interface untuk routing antar-VLAN)
interface Vlan10
 ip address 192.168.10.1 255.255.252.0
 no shutdown
interface Vlan20
 ip address 192.168.20.1 255.255.252.0
 no shutdown
interface Vlan30
 ip address 192.168.30.1 255.255.252.0
 no shutdown
interface Vlan40
 ip address 192.168.40.1 255.255.254.0
 no shutdown
interface Vlan50
 ip address 10.3.0.1 255.255.255.0
 no shutdown

! Uplink ke Router-Viktor (trunk)
interface GigabitEthernet1/0/1
 description UPLINK-TO-ROUTER-VIKTOR
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50
 no shutdown

! Downlink ke Access Switch per gedung (trunk)
interface GigabitEthernet1/0/2
 description TO-ACC-SWITCH-GDGA
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 no shutdown
interface GigabitEthernet1/0/3
 description TO-ACC-SWITCH-GDGB
 switchport mode trunk
 switchport trunk allowed vlan 20,50
 no shutdown
interface GigabitEthernet1/0/4
 description TO-ACC-SWITCH-GDGC
 switchport mode trunk
 switchport trunk allowed vlan 30,40,50
 no shutdown

ip routing
end
write memory
```

---

## Demonstrasi untuk Presentasi

### Demo 1 — Satu login, 4 kampus
1. Laptop-TI connect ke AP-Viktor → username `mahasiswa01` / `unpam2024`
2. Ping ke Laptop-Serang (192.168.4.x) → berhasil
3. Pindahkan Laptop ke jaringan Serang → login sama → tetap berhasil
4. **Pesan**: 1 RADIUS server sentral = seamless multi-campus auth

### Demo 2 — Perbedaan kanal (simulasi co-channel)
1. AP-Viktor-A: channel 1, AP-Viktor-B: channel 1 (sama!) → "masalah"
2. Ubah AP-Viktor-B ke channel 6 → "perbaikan"
3. **Pesan**: visualisasi rekomendasi kanal 1/6/11

### Demo 3 — DHCP exhaustion simulation
1. Set DHCP pool Viktor ke /29 (6 alamat saja)
2. Connect 7 laptop → laptop ke-7 gagal dapat IP
3. **Pesan**: ilustrasi pool exhaustion yang terjadi di skala nyata

### Demo 4 — WAN link failure (resiliensi)
1. Delete kabel WAN Core ↔ Viktor
2. Laptop Viktor tidak bisa ping 8.8.8.8 (internet mati)
3. DHCP lokal masih jalan (ping ke 192.168.3.1 tetap OK)
4. **Pesan**: infrastruktur WAN single point of failure — rekomendasi backup link

---

## Kesimpulan Desain untuk Slide Rekomendasi

```
KONDISI SAAT INI (dugaan dari data survei):
  ┌─────────────────────────────────────────────────┐
  │  Autonomous AP → tidak ada koordinasi kanal     │
  │  Single SSID atau terlalu banyak SSID (Viktor)  │
  │  DHCP /24 → pool habis jam sibuk               │
  │  Single RADIUS → auth storm saat masuk kelas    │
  │  Lease 24 jam → IP tidak recycle                │
  └─────────────────────────────────────────────────┘

REKOMENDASI ARSITEKTUR TARGET:
  ┌─────────────────────────────────────────────────┐
  │  WLC per kampus → channel/power otomatis (RRM) │
  │  Maks 2 SSID: Kampus-Mahasiswa + Guest          │
  │  Multi-VLAN per gedung → pool /22 per zona      │
  │  2 RADIUS server (primary + secondary)          │
  │  Lease 4–8 jam, Idle-Timeout 1800 detik         │
  │  802.11r Fast BSS Transition untuk roaming      │
  └─────────────────────────────────────────────────┘
```
