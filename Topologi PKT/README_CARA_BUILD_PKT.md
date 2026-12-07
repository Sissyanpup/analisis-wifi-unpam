# Panduan Build Topologi di Cisco Packet Tracer
# UNPAM Wi-Fi Infrastructure — Multi-Campus

Versi PT yang direkomendasikan: **8.2.x** ke atas
File konfigurasi tersedia di folder `configs/`

---

## Diagram Topologi (ASCII)

```
                        ┌──────────────┐
                        │   INTERNET   │
                        │  (Cloud-PT)  │
                        └──────┬───────┘
                               │ 203.0.113.1/30
                               │
                        ┌──────┴───────┐
                        │  ISP-Router  │
                        │  (2911-PT)   │
                        │ .113.1 ↔ .2  │
                        └──────┬───────┘
                               │ 203.0.113.2/30
                               │
              ┌────────────────┴─────────────────────┐
              │        Core-Router-UNPAM              │
              │          (Cisco 4321)                 │
              │  Gi0/0: ISP  |  Gi0/1: 10.0.1.1/24  │
              └──┬──────┬──────────┬────────┬─────────┘
                 │  Se0/3/0  Se0/3/1  Se0/2/0  Se0/2/1
                 │      │      │      │      │
         Gi0/1   │      │      │      │      │
    ┌────────────┘      │      │      │      │
    │                   │      │      │      │
┌───┴──────────┐        │      │      │      │
│ Server Farm  │        │      │      │      │
│ 10.0.1.0/24 │        │      │      │      │
│              │        │      │      │      │
│ [RADIUS-Svr] │        │      │      │      │
│ 10.0.1.100  │        │      │      │      │
│ [DNS-Server] │        │      │      │      │
│ 10.0.1.101  │        │      │      │      │
└──────────────┘        │      │      │      │
                        │      │      │      │
              ┌─────────┘      │      │      └─────────┐
              │                │      │                │
     ┌────────┴───┐    ┌───────┴──┐  ┌┴──────────┐  ┌─┴──────────┐
     │Router-Pusat│    │Router-   │  │Router-    │  │Router-     │
     │  (2911)    │    │Witana    │  │Viktor     │  │Serang      │
     │192.168.1.1 │    │(2911)    │  │(2911)     │  │(2911)      │
     │            │    │.168.2.1  │  │.168.3.1   │  │.168.4.1    │
     └─────┬──────┘    └────┬─────┘  └─────┬─────┘  └──────┬─────┘
           │               │              │               │
     ┌─────┴──────┐  ┌─────┴──────┐  ┌───┴────────┐  ┌───┴────────┐
     │ Switch-Pst │  │Switch-Wtn  │  │Switch-Vkt  │  │Switch-Srg  │
     │(2960-24TT) │  │(2960-24TT) │  │(2960-24TT) │  │(2960-24TT) │
     └──┬──────┬──┘  └──┬──────┬──┘  └──┬──────┬──┘  └──┬──────┬──┘
        │      │        │      │        │      │        │      │
   ┌────┴─┐ ┌──┴───┐  ┌─┴────┐ ┌┴────┐ ┌┴────┐ ┌┴────┐ ┌┴────┐ ┌┴────┐
   │ AP-  │ │Laptop│  │ AP-  │ │Lap- │ │ AP- │ │Lap- │ │ AP- │ │Lap- │
   │Pusat │ │Mhs   │  │Witana│ │top  │ │Vkt  │ │top  │ │Srng │ │top  │
   │(WAP) │ │+Dosen│  │(WAP) │ │     │ │(WAP)│ │     │ │(WAP)│ │     │
   └──────┘ └──────┘  └──────┘ └─────┘ └─────┘ └─────┘ └─────┘ └─────┘
```

---

## Daftar Perangkat yang Harus Ditempatkan

| No | Nama di PKT          | Tipe Perangkat PKT          | Keterangan                   |
|----|----------------------|-----------------------------|------------------------------|
| 1  | Cloud-PT             | Cloud-PT                    | Simulasi Internet             |
| 2  | ISP-Router           | Router 2911 / Router-PT     | Uplink ISP                   |
| 3  | Core-Router-UNPAM    | Router 4321 / Router-PT-AC  | Hub sentral                  |
| 4  | RADIUS-Server        | Server-PT                   | AAA autentikasi              |
| 5  | DNS-Server           | Server-PT                   | DNS & NTP                    |
| 6  | Router-Pusat         | Router 2911                 | Kampus Pusat                 |
| 7  | Router-Witana        | Router 2911                 | Kampus Witana                |
| 8  | Router-Viktor        | Router 2911                 | Kampus Viktor                |
| 9  | Router-Serang        | Router 2911                 | Kampus Serang                |
| 10 | Switch-Pusat         | Switch 2960-24TT            | Access layer Pusat           |
| 11 | Switch-Witana        | Switch 2960-24TT            | Access layer Witana          |
| 12 | Switch-Viktor        | Switch 2960-24TT            | Access layer Viktor          |
| 13 | Switch-Serang        | Switch 2960-24TT            | Access layer Serang          |
| 14 | AP-Pusat             | Access Point (WAP)          | Wi-Fi Pusat                  |
| 15 | AP-Witana            | Access Point (WAP)          | Wi-Fi Witana                 |
| 16 | AP-Viktor            | Access Point (WAP)          | Wi-Fi Viktor                 |
| 17 | AP-Serang            | Access Point (WAP)          | Wi-Fi Serang                 |
| 18 | Laptop-Mahasiswa-Pst | Laptop-PT                   | End user Gold                |
| 19 | Laptop-Dosen-Pst     | Laptop-PT                   | End user Premium             |
| 20 | Laptop-Mhs-Viktor    | Laptop-PT                   | End user Viktor              |
| 21 | Laptop-Mhs-Serang    | Laptop-PT                   | End user Serang              |

---

## Urutan Koneksi Kabel (Cable Connections)

Gunakan kabel **Automatic** untuk koneksi umum, **Serial DCE** untuk WAN.

```
ISP-Router Gi0/0            ←→  Cloud-PT  (Copper Straight-Through)
ISP-Router Gi0/1            ←→  Core-Router-UNPAM Gi0/0  (Cross-Over)

Core-Router Gi0/1           ←→  Switch-Server Fa0/1       (Straight)
Core-Router Gi0/2           ←→  (Management — opsional)
Core-Router Se0/3/0 (DCE)   ←→  Router-Pusat Se0/3/0 (DTE)   [Serial]
Core-Router Se0/3/1 (DCE)   ←→  Router-Witana Se0/3/0 (DTE)  [Serial]
Core-Router Se0/2/0 (DCE)   ←→  Router-Viktor Se0/3/0 (DTE)  [Serial]
Core-Router Se0/2/1 (DCE)   ←→  Router-Serang Se0/3/0 (DTE)  [Serial]

Switch-Server Fa0/1         ←→  RADIUS-Server Fa0           (Straight)
Switch-Server Fa0/2         ←→  DNS-Server Fa0              (Straight)

Router-Pusat Gi0/0          ←→  Switch-Pusat Fa0/1          (Straight)
Switch-Pusat Fa0/2          ←→  AP-Pusat Port0              (Straight)
Switch-Pusat Fa0/3          ←→  Laptop-Mahasiswa-Pst Fa0    (Straight)
Switch-Pusat Fa0/4          ←→  Laptop-Dosen-Pst Fa0        (Straight)
(Laptop wireless: connect via WiFi ke AP — tidak perlu kabel)

Router-Witana Gi0/0         ←→  Switch-Witana Fa0/1         (Straight)
Switch-Witana Fa0/2         ←→  AP-Witana Port0             (Straight)
Switch-Witana Fa0/3         ←→  Laptop-Mhs-Witana Fa0       (Straight)

Router-Viktor Gi0/0         ←→  Switch-Viktor Fa0/1         (Straight)
Switch-Viktor Fa0/2         ←→  AP-Viktor Port0             (Straight)
Switch-Viktor Fa0/3         ←→  Laptop-Mhs-Viktor Fa0       (Straight)

Router-Serang Gi0/0         ←→  Switch-Serang Fa0/1         (Straight)
Switch-Serang Fa0/2         ←→  AP-Serang Port0             (Straight)
Switch-Serang Fa0/3         ←→  Laptop-Mhs-Serang Fa0       (Straight)
```

---

## Konfigurasi Access Point (GUI di PKT)

Untuk **setiap AP**, klik → Config → Interface Wireless0:

```
AP-Pusat:
  SSID       : Kampus-Mahasiswa
  Channel    : 1  (atau 6 atau 11 — JANGAN pakai 2/5/9 !)
  Security   : WPA2 Enterprise
  RADIUS IP  : 10.0.1.100
  RADIUS Key : unpam@radius2024

AP-Witana:
  SSID       : Kampus-Mahasiswa
  Channel    : 6
  Security   : WPA2 Enterprise
  RADIUS IP  : 10.0.1.100
  RADIUS Key : unpam@radius2024

AP-Viktor:
  SSID       : Kampus-Mahasiswa
  Channel    : 11
  Security   : WPA2 Enterprise
  RADIUS IP  : 10.0.1.100
  RADIUS Key : unpam@radius2024

AP-Serang:
  SSID       : Kampus-Mahasiswa
  Channel    : 1
  Security   : WPA2 Enterprise
  RADIUS IP  : 10.0.1.100
  RADIUS Key : unpam@radius2024
```

---

## Konfigurasi Laptop Wireless (GUI di PKT)

1. Klik Laptop → Physical → ganti NIC ke **WPC300N** (wireless card)
2. Config → Wireless0:
   - SSID: `Kampus-Mahasiswa`
   - Auth: WPA2-Enterprise
   - Username: `mahasiswa01`
   - Password: `unpam2024`
3. IP Configuration → DHCP

---

## Cara Apply Config via CLI

Untuk tiap router, buka CLI lalu:
```
enable
configure terminal
[paste isi file configs/<nama-router>.txt]
```

---

## Tips Presentasi

1. **Demo alur autentikasi**: Ping dari Laptop-Pusat ke Laptop-Viktor → tunjukkan bahwa koneksi berhasil melewati RADIUS sentral (1 credential, 4 kampus)
2. **Demo disconnect simulation**: Matikan link WAN Core ↔ Pusat → Laptop Pusat kehilangan akses internet (tapi DHCP lokal masih jalan)
3. **Tunjukkan perbedaan SSID**: AP-Viktor bisa dibuat 2 SSID (satu Kampus-Mahasiswa, satu UNPAM-VIKTOR publik) untuk ilustrasi fragmentasi
4. **Bandingkan kanal**: AP-Pusat = channel 2 (masalah), AP-Serang = channel 1 (ideal) → ilustrasi rekomendasi
