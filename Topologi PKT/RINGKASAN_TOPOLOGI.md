# Ringkasan Topologi UNPAM — Daftar Device & Link

Ekstrak dari `TOPOLOGI_UNPAM_reference.xml`.
Total: **30 device**, **29 link**.

Untuk langkah detail konfig per device, lihat [`README_BUILD_PKT_v9.md`](README_BUILD_PKT_v9.md).

---

## Langkah build (ringkas)

1. **Buka PT 9.x** → `File > New` → resize canvas ke 1600×1100.
2. **Drag 30 device** sesuai Tabel A di posisi (X,Y) yang tertera.
3. **Pasang modul**: HWIC-2T di semua Router 2911/4321 (serial WAN); WPC300N di semua Laptop (wireless NIC).
4. **Pasang kabel** sesuai Tabel B — 29 koneksi total.
5. **Tempel startup-config** dari `configs/*.txt` ke CLI tiap router.
6. **Konfig server lewat GUI**: RADIUS (AAA + user), DNS/NTP.
7. **Set SSID & channel** tiap AP (`Kampus-Mahasiswa`, kanal 1/6/11).
8. **Join laptop** ke SSID lewat Desktop → PC Wireless.
9. **Verifikasi**: `ipconfig`, `ping 10.0.1.102`, `ping 8.8.8.8`.
10. **Save As** → `TOPOLOGI_UNPAM.pkt` (biner asli).

---

## Tabel A — 30 Device & posisi

### A.1 Infrastruktur inti (zona atas)

| # | Nama | Model PKT 9.x | X | Y |
|---|---|---|---|---|
| 1 | Cloud-PT | Cloud-PT | 760 | 50 |
| 2 | ISP-Router | Router 2911 | 760 | 165 |
| 3 | Core-Router-UNPAM | ISR 4321 (Router-PT-AC) | 760 | 290 |
| 4 | Core-Switch-HQ | Switch 2960-24TT* | 1080 | 390 |
| 5 | RADIUS-Server-1 | Server-PT | 990 | 510 |
| 6 | RADIUS-Server-2 | Server-PT | 1100 | 510 |
| 7 | DNS-NTP-Server | Server-PT | 1210 | 510 |

\* Disarankan upgrade ke **3650-24PS** supaya mendukung L3/multi-VLAN sesuai `README_BUILD_PKT_v9.md`.

### A.2 Kampus Pusat (kiri)

| # | Nama | Model | X | Y |
|---|---|---|---|---|
| 8 | Router-Pusat | Router 2911 | 100 | 440 |
| 9 | Switch-Pusat | 2960-24TT | 100 | 570 |
| 10 | AP-Pusat | Access-Point-PT-AC | 60 | 700 |
| 11 | Laptop-Mhs-Pusat | Laptop-PT | 40 | 830 |
| 12 | Laptop-Dosen-Pusat | Laptop-PT | 155 | 830 |

### A.3 Kampus Witana (tengah-kiri)

| # | Nama | Model | X | Y |
|---|---|---|---|---|
| 13 | Router-Witana | Router 2911 | 330 | 440 |
| 14 | Switch-Witana | 2960-24TT | 330 | 570 |
| 15 | AP-Witana | AP-PT-AC | 330 | 700 |
| 16 | Laptop-Mhs-Witana | Laptop-PT | 270 | 830 |

### A.4 Kampus Viktor (tengah, multi-VLAN)

| # | Nama | Model | X | Y |
|---|---|---|---|---|
| 17 | Router-Viktor | ISR 4321 | 620 | 440 |
| 18 | Dist-Switch-Viktor | 3560-24PS (L3) | 620 | 570 |
| 19 | Acc-Switch-Viktor-A | 2960-24TT | 490 | 700 |
| 20 | Acc-Switch-Viktor-B | 2960-24TT | 620 | 700 |
| 21 | Acc-Switch-Viktor-C | 2960-24TT | 750 | 700 |
| 22 | AP-Viktor-A | AP-PT-AC | 490 | 830 |
| 23 | AP-Viktor-B | AP-PT-AC | 620 | 830 |
| 24 | AP-Viktor-C | AP-PT-AC | 750 | 830 |
| 25 | Laptop-Mhs-Viktor | Laptop-PT | 490 | 960 |
| 26 | Laptop-Dosen-Viktor | Laptop-PT | 750 | 960 |

### A.5 Kampus Serang (kanan)

| # | Nama | Model | X | Y |
|---|---|---|---|---|
| 27 | Router-Serang | Router 2911 | 900 | 440 |
| 28 | Switch-Serang | 2960-24TT | 900 | 570 |
| 29 | AP-Serang | AP-PT-AC | 900 | 700 |
| 30 | Laptop-Mhs-Serang | Laptop-PT | 840 | 830 |

---

## Tabel B — 29 Link (kabel)

### B.1 Backbone (6 link)

| # | Dari | Port | Ke | Port | Jenis |
|---|---|---|---|---|---|
| 1 | Cloud-PT | Coax0 | ISP-Router | Gi0/0 | Coaxial |
| 2 | ISP-Router | Gi0/1 | Core-Router-UNPAM | Gi0/0 | Copper straight |
| 3 | Core-Router-UNPAM | Gi0/1 | Core-Switch-HQ | Fa0/1 | Copper straight |
| 4 | Core-Switch-HQ | Fa0/2 | RADIUS-Server-1 | Fa0 | Copper straight |
| 5 | Core-Switch-HQ | Fa0/3 | RADIUS-Server-2 | Fa0 | Copper straight |
| 6 | Core-Switch-HQ | Fa0/4 | DNS-NTP-Server | Fa0 | Copper straight |

### B.2 WAN serial Core → 4 kampus (4 link)

| # | Dari | Port | Ke | Port | Jenis |
|---|---|---|---|---|---|
| 7 | Core-Router-UNPAM | Se0/3/0 | Router-Viktor | Se0/3/0 | Serial DCE (clock di Core) |
| 8 | Core-Router-UNPAM | Se0/3/1 | Router-Pusat | Se0/3/0 | Serial DCE |
| 9 | Core-Router-UNPAM | Se0/2/0 | Router-Witana | Se0/3/0 | Serial DCE |
| 10 | Core-Router-UNPAM | Se0/2/1 | Router-Serang | Se0/3/0 | Serial DCE |

### B.3 Kampus Pusat (4 link)

| # | Dari | Port | Ke | Port |
|---|---|---|---|---|
| 11 | Router-Pusat | Gi0/0 | Switch-Pusat | Fa0/1 |
| 12 | Switch-Pusat | Fa0/2 | AP-Pusat | Port0 |
| 13 | Switch-Pusat | Fa0/3 | Laptop-Mhs-Pusat | Fa0 |
| 14 | Switch-Pusat | Fa0/4 | Laptop-Dosen-Pusat | Fa0 |

### B.4 Kampus Witana (3 link)

| # | Dari | Port | Ke | Port |
|---|---|---|---|---|
| 15 | Router-Witana | Gi0/0 | Switch-Witana | Fa0/1 |
| 16 | Switch-Witana | Fa0/2 | AP-Witana | Port0 |
| 17 | Switch-Witana | Fa0/3 | Laptop-Mhs-Witana | Fa0 |

### B.5 Kampus Viktor (9 link)

| # | Dari | Port | Ke | Port | Catatan |
|---|---|---|---|---|---|
| 18 | Router-Viktor | Gi0/0 | Dist-Switch-Viktor | Gi1/0/1 | Trunk |
| 19 | Dist-Switch-Viktor | Gi1/0/2 | Acc-Switch-Viktor-A | Fa0/1 | Trunk VLAN 10,50 |
| 20 | Dist-Switch-Viktor | Gi1/0/3 | Acc-Switch-Viktor-B | Fa0/1 | Trunk VLAN 20,50 |
| 21 | Dist-Switch-Viktor | Gi1/0/4 | Acc-Switch-Viktor-C | Fa0/1 | Trunk VLAN 30,40,50 |
| 22 | Acc-Switch-Viktor-A | Fa0/2 | AP-Viktor-A | Port0 | Access VLAN 10 |
| 23 | Acc-Switch-Viktor-B | Fa0/2 | AP-Viktor-B | Port0 | Access VLAN 20 |
| 24 | Acc-Switch-Viktor-C | Fa0/2 | AP-Viktor-C | Port0 | Access VLAN 30 |
| 25 | Acc-Switch-Viktor-A | Fa0/3 | Laptop-Mhs-Viktor | Fa0 | |
| 26 | Acc-Switch-Viktor-C | Fa0/3 | Laptop-Dosen-Viktor | Fa0 | VLAN 40 |

### B.6 Kampus Serang (3 link)

| # | Dari | Port | Ke | Port |
|---|---|---|---|---|
| 27 | Router-Serang | Gi0/0 | Switch-Serang | Fa0/1 |
| 28 | Switch-Serang | Fa0/2 | AP-Serang | Port0 |
| 29 | Switch-Serang | Fa0/3 | Laptop-Mhs-Serang | Fa0 |
