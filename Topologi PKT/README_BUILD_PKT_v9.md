# Panduan Build Topologi UNPAM — Cisco Packet Tracer 9.x

Target: **Cisco Packet Tracer 9.x** (rilis NetAcad 2025+).
Estimasi waktu rakit: **45–75 menit**.

> **Kenapa tidak ada file `.pkt` siap pakai?**
> Format `.pkt` adalah biner proprietary Cisco (zlib + header checksum) yang hanya bisa ditulis oleh aplikasi Packet Tracer resmi. Tidak ada generator pihak ketiga yang stabil untuk PT 9.x. Panduan ini + file `configs/*.txt` + `TOPOLOGI_UNPAM_reference.xml` adalah bahan baku untuk kamu rakit sendiri di PT 9.x — hasilnya akan tersimpan native `.pkt` yang pasti bisa dibuka ulang.

---

## 0. Perbedaan penting PT 9.x vs 8.2.x

| Hal | PT 8.2.x | PT 9.x | Catatan |
|---|---|---|---|
| Device picker | Kiri-bawah ikon | Panel kiri yang bisa di-pin | Kategori sama: `[Network Devices]` → `[Routers/Switches/Wireless]` |
| Router default | 1941, 2911, 4321 | **ISR 4321**, ISR 4331, 2911 masih ada | Pakai **4321** untuk Core, **2911** untuk kampus (keduanya tersedia di PT 9) |
| Switch L3 | 3650-24PS | 3650-24PS / **9300** | Pakai 3650 (lebih ringan) atau 9300 kalau mau "modern" |
| AP wireless | WAP (Access-Point-PT) | AP **AC** + WAP lama | Pakai `Access-Point-PT-AC` (Wi-Fi 5/6 akurat) |
| WLC | Tidak ada native | **WLC 2504** tersedia di PT 9.x | Pakai ini menggantikan "Server-PT berlabel WLC" dari v2 |
| CLI | Sama (IOS-based) | Sama | Semua config di `configs/*.txt` **kompatibel 100%** |
| Simpan file | `.pkt` | `.pkt` (sedikit berbeda header) | File PT 8.2 bisa dibuka PT 9; sebaliknya **TIDAK** |

---

## 1. Siapkan canvas

1. Buka Packet Tracer 9.x → `File > New`.
2. `Options > Preferences > Interface`: centang **Show Device Model Labels** dan **Show Port Labels Always**.
3. Set ukuran workspace (klik `Resize` di toolbar kanan atas) → **1600 × 1100**.

---

## 2. Drag-and-drop perangkat

Ikuti tabel. Nama **harus sama persis** supaya cocok dengan konfig di `configs/`.

### 2.1 Infrastruktur inti (bagian atas canvas)

| Nama device | Kategori PT 9.x | Posisi (X,Y) |
|---|---|---|
| `Cloud-PT` | End Devices → Cloud-PT | 760, 50 |
| `ISP-Router` | Network Devices → Routers → **2911** | 760, 180 |
| `Core-Router-UNPAM` | Network Devices → Routers → **ISR 4321** | 760, 320 |
| `Core-Switch-HQ` | Network Devices → Switches → **3650-24PS** | 760, 440 |
| `RADIUS-Server-1` | End Devices → Server-PT | 500, 560 |
| `RADIUS-Server-2` | End Devices → Server-PT | 620, 560 |
| `DNS-NTP-Server` | End Devices → Server-PT | 740, 560 |
| `WLC-Central` | Network Devices → Wireless → **WLC 2504** | 1000, 560 |

### 2.2 Kampus Viktor (kanan bawah, skala terbesar — multi-VLAN)

| Nama | Tipe | Posisi |
|---|---|---|
| `Router-Viktor` | Router 2911 | 1300, 320 |
| `Dist-Switch-Viktor` | Switch 3650-24PS | 1300, 440 |
| `Acc-Switch-Viktor-A` | Switch 2960-24TT | 1150, 560 |
| `Acc-Switch-Viktor-B` | Switch 2960-24TT | 1300, 560 |
| `Acc-Switch-Viktor-C` | Switch 2960-24TT | 1450, 560 |
| `AP-Viktor-A` | Wireless → **Access-Point-PT-AC** | 1150, 680 |
| `AP-Viktor-B` | Wireless → Access-Point-PT-AC | 1300, 680 |
| `AP-Viktor-C` | Wireless → Access-Point-PT-AC | 1450, 680 |
| `Laptop-TI` | End Devices → Laptop | 1150, 800 |
| `Laptop-SI` | End Devices → Laptop | 1300, 800 |
| `Laptop-DKV` | End Devices → Laptop | 1450, 800 |

### 2.3 Kampus Pusat, Witana, Serang (kiri bawah)

| Nama | Tipe | Posisi |
|---|---|---|
| `Router-Pusat` | Router 2911 | 220, 320 |
| `Switch-Pusat` | Switch 2960-24TT | 220, 440 |
| `AP-Pusat` | Access-Point-PT-AC | 220, 560 |
| `Laptop-Pusat` | Laptop | 220, 680 |
| `Router-Witana` | Router 2911 | 220, 800 |
| `Switch-Witana` | Switch 2960-24TT | 100, 920 |
| `AP-Witana` | Access-Point-PT-AC | 100, 1040 |
| `Router-Serang` | Router 2911 | 400, 920 |
| `Switch-Serang` | Switch 2960-24TT | 550, 920 |
| `AP-Serang` | Access-Point-PT-AC | 550, 1040 |
| `Laptop-Serang` | Laptop | 550, 1060 |

> **Tip PT 9.x**: tahan `Ctrl` saat drag device yang sama untuk clone cepat.

---

## 3. Pasang modul tambahan (penting!)

PT 9.x tetap butuh modul manual untuk hal-hal berikut. Klik device → tab **Physical** → drag modul dari rak kanan.

- **Core-Router-UNPAM (ISR 4321)**: modul yang tersedia hanya `NIM-2T`, `NIM-COVER`, `NIM-ES2-4`, `GLC-GE-100FX`, dan `GLC-LH-SMD`. HWIC-2T **tidak** tersedia di 4321.
  - Matikan dulu power (klik switch I/O di chassis).
  - Lepas kedua **NIM-COVER** (penutup bay kosong).
  - Pasang **NIM-2T** di bay **0/1** dan bay **0/2**. Hasilnya 4 port serial: `Se0/1/0`, `Se0/1/1`, `Se0/2/0`, `Se0/2/1`, satu per kampus.
  - Nyalakan lagi, lalu cek dengan `show ip interface brief` bahwa keempat port serial itu muncul.
  - Port Ethernet bawaan 4321 hanya dua: `Gi0/0/0` (ke ISP) dan `Gi0/0/1` (ke Core-Switch-HQ). `GLC-GE-100FX`/`GLC-LH-SMD` adalah transceiver SFP fiber dan tidak dipakai di topologi ini. `NIM-ES2-4` juga tidak dipakai, karena kedua bay sudah terisi NIM-2T.
- **Router kampus (2911)**:
  - Matikan power, pasang **HWIC-2T** di slot HWIC yang menghasilkan `Serial0/3/x` (nomor tengah = nomor slot). Konfig kampus memakai `Se0/3/0`.
  - Nyalakan lagi, lalu cek dengan `show ip interface brief`. Kalau yang muncul `Se0/0/0`, pindahkan modul ke slot 3.
- **Semua Laptop**: lepas modul Ethernet default, pasang **WPC300N** (wireless NIC).

---

## 4. Kabel

Pakai mode **Automatically Choose Connection Type** (ikon petir) untuk sebagian besar. Untuk Serial & Console, pilih manual.

### 4.1 Backbone WAN (serial)

| Dari | Port | Ke | Port | Jenis |
|---|---|---|---|---|
| Cloud-PT | Ethernet6 | ISP-Router | Gi0/0 | Copper straight |
| ISP-Router | Gi0/1 | Core-Router-UNPAM | Gi0/0/0 | Copper straight |
| Core-Router-UNPAM | Gi0/0/1 | Core-Switch-HQ | Gi1/0/1 | Copper straight |
| Core-Router-UNPAM | Se0/1/0 (NIM-2T bay 0/1) | Router-Pusat | Se0/3/0 | **Serial DCE** (clock di Core) |
| Core-Router-UNPAM | Se0/1/1 (NIM-2T bay 0/1) | Router-Witana | Se0/3/0 | Serial DCE |
| Core-Router-UNPAM | Se0/2/0 (NIM-2T bay 0/2) | Router-Viktor | Se0/3/0 | Serial DCE |
| Core-Router-UNPAM | Se0/2/1 (NIM-2T bay 0/2) | Router-Serang | Se0/3/0 | Serial DCE |

> Pemetaan port serial di atas mengikuti `configs/Core-Router-UNPAM.txt` dan `IP_ADDRESSING.md` (Pusat 10.10.1.0/30, Witana 10.10.2.0/30, Viktor 10.10.3.0/30, Serang 10.10.4.0/30). Pasang ujung DCE kabel di sisi Core.

### 4.2 Server farm → Core-Switch-HQ

| Dari | Ke | Port Switch |
|---|---|---|
| RADIUS-Server-1 | Core-Switch-HQ | Gi1/0/2 |
| RADIUS-Server-2 | Core-Switch-HQ | Gi1/0/3 |
| DNS-NTP-Server | Core-Switch-HQ | Gi1/0/4 |
| WLC-Central | Core-Switch-HQ | Gi1/0/5 |

### 4.3 Viktor (multi-VLAN trunk)

| Dari | Ke | Catatan |
|---|---|---|
| Router-Viktor Gi0/0 | Dist-Switch-Viktor Gi1/0/1 | Trunk |
| Dist-Switch-Viktor Gi1/0/2 | Acc-Switch-Viktor-A Gi0/1 | Trunk VLAN 10,50 |
| Dist-Switch-Viktor Gi1/0/3 | Acc-Switch-Viktor-B Gi0/1 | Trunk VLAN 20,50 |
| Dist-Switch-Viktor Gi1/0/4 | Acc-Switch-Viktor-C Gi0/1 | Trunk VLAN 30,40,50 |
| Acc-Switch-Viktor-A Fa0/1 | AP-Viktor-A Port0 | Access VLAN 10 |
| Acc-Switch-Viktor-B Fa0/1 | AP-Viktor-B Port0 | Access VLAN 20 |
| Acc-Switch-Viktor-C Fa0/1 | AP-Viktor-C Port0 | Access VLAN 30 |

### 4.4 Pusat / Witana / Serang (single-VLAN)

Pola: Router Gi0/0 → Switch Gi0/1 → AP Port0. Laptop connect wireless ke AP.

---

## 5. Tempel startup-config

Untuk setiap router/switch berikut:

1. Klik device → tab **CLI**.
2. Tekan Enter untuk lewat dialog awal.
3. Masuk privileged: `enable`
4. Masuk global config: `configure terminal`
5. Buka file konfig di `configs/` (contoh `configs/Core-Router-UNPAM.txt`), **copy seluruh isi**, paste di CLI PT.
6. Keluar: `end` lalu `write memory`.

| Device di PKT | File konfig |
|---|---|
| Core-Router-UNPAM | `configs/Core-Router-UNPAM.txt` |
| Router-Pusat | `configs/Router-Pusat.txt` |
| Router-Witana | `configs/Router-Witana.txt` |
| Router-Viktor | `configs/Router-Viktor-v2.txt` (versi multi-VLAN) |
| Router-Serang | `configs/Router-Serang.txt` |
| Dist-Switch-Viktor | VLAN & SVI → lihat `README_CARA_BUILD_PKT_v2.md` §Konfigurasi Dist-Switch |
| RADIUS-Server-1 & 2 | `configs/RADIUS-Server-setup.txt` (langkah GUI) |

> ISP-Router cukup konfig dasar interface + default route (lihat bagian `CFG_ISP` di `generate_pkt.py`).

---

## 6. Konfig Server (GUI, bukan CLI)

### RADIUS-Server-1 (10.0.1.100)
1. Klik server → tab **Desktop → IP Configuration**: `IP 10.0.1.100 / 255.255.255.0 / GW 10.0.1.1`.
2. Tab **Services → AAA**: Service `On`. Network Config:
   - Client Name: `Core-Router-UNPAM`, IP: `10.0.1.1`, Secret: `unpam@radius2024`, Type: `Radius`.
3. User Setup: tambahkan `mahasiswa01 / unpam2024`, `dosen01 / dosen@2024`.

RADIUS-Server-2 (10.0.1.101) = replika; isi user yang sama.

### DNS-NTP-Server (10.0.1.102)
- IP `10.0.1.102/24`, GW `10.0.1.1`.
- **DNS**: `On`, tambahkan A record `unpam.ac.id → 10.0.1.102`.
- **NTP**: `On`, Authentication Off.

### WLC-Central
- Hanya representasi. Beri IP management di VLAN 50 (`10.3.0.10/24`). Fungsi RRM/koordinasi kanal dijelaskan di slide, bukan di konfig PKT (PT tidak mensimulasikan RRM nyata).

---

## 7. AP Wireless — set SSID & channel

Klik tiap AP → tab **Config → Port 1**.

| AP | SSID | Channel | Authentication |
|---|---|---|---|
| AP-Viktor-A | `Kampus-Mahasiswa` | **1** | WPA2-Enterprise, RADIUS 10.0.1.100, secret `unpam@radius2024` |
| AP-Viktor-B | `Kampus-Mahasiswa` | **6** | sama |
| AP-Viktor-C | `Kampus-Mahasiswa` | **11** | sama |
| AP-Pusat | `Kampus-Mahasiswa` | 1 | sama |
| AP-Witana | `Kampus-Mahasiswa` | 6 | sama |
| AP-Serang | `Kampus-Mahasiswa` | 11 | sama |

> Di PT 9.x, tab authentication AP-AC sudah mendukung dropdown WPA2-Enterprise lengkap dengan field RADIUS IP + shared secret.

---

## 8. Laptop — join SSID

Klik tiap laptop → tab **Desktop → PC Wireless** → tab **Connect** → pilih `Kampus-Mahasiswa` → Connect → masukkan username/password RADIUS.

---

## 9. Verifikasi (buka Simulation Mode)

- `Laptop-TI` → **Command Prompt** → `ipconfig` (harus dapat IP dari VLAN 10 `192.168.10.x`).
- `ping 10.0.1.102` (DNS server) → harus balas.
- `ping 8.8.8.8` → harus balas (NAT di Core).
- Ganti Laptop ke area Serang → login ulang dengan user yang sama → **berhasil** = demo "single auth, 4 kampus".

---

## 10. Simpan

`File > Save As` → `TOPOLOGI_UNPAM.pkt`. Ini akan menjadi `.pkt` **asli** (biner) yang bisa kamu buka ulang di PT 9.x.

---

## Troubleshooting cepat

| Gejala | Penyebab biasa | Fix |
|---|---|---|
| Serial link down | Clock rate belum di-set di DCE | Di Core: `int Se0/1/0` (dan port serial lain) → `clock rate 2000000` |
| Laptop tidak dapat IP | DHCP pool belum ada / excluded address salah | Cek `ip dhcp pool` di router kampus |
| RADIUS auth gagal | Shared secret beda / port salah | Harus `1812` (auth) & `1813` (acct), secret sama persis |
| OSPF neighbor tidak terbentuk | Area number beda atau network statement kurang | Semua router: `router ospf 1` → `network … area 0` |
| Ping 8.8.8.8 timeout | NAT belum di-apply di Core atau default route hilang | `ip nat inside source list NAT_TRAFFIC interface Gi0/0/0 overload` + `ip route 0.0.0.0 0.0.0.0 203.0.113.1` |

---

## File pendukung di folder ini

- `TOPOLOGI_UNPAM_reference.xml` — dump XML topologi (dulu bernama `.pkt`, bukan file PT valid; hanya referensi posisi/koneksi).
- `configs/*.txt` — startup-config siap tempel.
- `IP_ADDRESSING.md` — rencana subnet lengkap.
- `ANALISIS_KAPASITAS_SKALA_NYATA.md` — dasar justifikasi desain.
- `ANALISIS_PENYEBAB_LAG_DISCONNECT.md` — konteks masalah yang disimulasikan.
- `README_CARA_BUILD_PKT_v2.md` — versi 8.2.x (konteks sejarah; isi detail per-VLAN masih berlaku).
