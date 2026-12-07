# Desain WiFi UNPAM: Captive Portal + RADIUS Terpusat
### Panduan build lengkap di Cisco Packet Tracer 9.x, dari kanvas kosong

Dokumen ini **menggantikan** desain lama (WPA2-Enterprise per AP dan VLAN per prodi). Isi `configs/*.txt`, `IP_ADDRESSING.md`, dan `README_BUILD_PKT_v9.md` yang lama tidak berlaku lagi untuk bagian LAN, AP, dan autentikasi.

**Revisi 2:** kode kampus mengikuti urutan **1 = Pusat, 2 = Viktor, 3 = Witana, 4 = Serang**, berlaku untuk subnet WAN, subnet LAN, dan Router-ID OSPF. Kalau kamu sudah membangun dengan urutan lama, lihat [bagian 16](#16-melanjutkan-dari-build-lama).

---

## Daftar isi

0. [Konsep desain](#0-konsep-desain)
1. [Rencana pengalamatan](#1-rencana-pengalamatan)
2. [Daftar perangkat](#2-daftar-perangkat)
3. [Persiapan kanvas & modul](#3-persiapan-kanvas--modul)
4. [Kabel](#4-kabel)
5. [Konfigurasi backbone (ISP, Core, Core-Switch)](#5-konfigurasi-backbone)
6. [Server farm HQ (GUI)](#6-server-farm-hq-gui)
7. [Kampus 1: Pusat](#7-kampus-1-pusat)
8. [Kampus 2: Viktor (multi-gedung)](#8-kampus-2-viktor-multi-gedung)
9. [Kampus 3: Witana](#9-kampus-3-witana)
10. [Kampus 4: Serang](#10-kampus-4-serang)
11. [Access Point & Laptop](#11-access-point--laptop)
12. [Verifikasi](#12-verifikasi)
13. [Skenario demo presentasi](#13-skenario-demo-presentasi)
14. [Batasan Packet Tracer vs dunia nyata](#14-batasan-packet-tracer-vs-dunia-nyata)
15. [Troubleshooting](#15-troubleshooting)
16. [Melanjutkan dari build lama](#16-melanjutkan-dari-build-lama)
17. [Melihat config yang tersimpan](#17-melihat-config-yang-tersimpan)

---

## 0. Konsep desain

Di UNPAM, **paket WiFi melekat pada akun, bukan pada lokasi**. Satu akun (misalnya Gold) bisa dipakai di AP, lantai, gedung, atau kampus mana pun, dengan halaman login yang sama.

| Paket | Kecepatan | Untuk |
|---|---|---|
| Silver | 2 Mbps | Mahasiswa, semua prodi |
| Gold | 5–7 Mbps | Mahasiswa, semua prodi |
| Dosen | belasan–puluhan Mbps | Dosen |

**Alur login:**

```
Laptop ──(SSID terbuka "UNPAM-WiFi")──► AP ──► Switch kampus ──► Router kampus
   │                                                                │ (DHCP: dapat IP lokal kampus)
   │                                                                ▼
   │                                                     Serial WAN ──► Core-Router-UNPAM (HQ)
   │                                                                     = gateway portal + NAT
   │   1. Buka browser → diarahkan ke wifi.unpam.ac.id/login             │
   │   2. Kirim username + password ──────────────────────────────────► Portal-Server
   │                                                                     │
   │                                                                     ▼
   │                                                             RADIUS-Server-1/2
   │   3. RADIUS: "Diterima, akun ini paket Gold = 7 Mbps" ◄─────────────┘
   │   4. Gateway memasang batas 7 Mbps untuk perangkat ini
   ▼
Internet (via ISP)
```

**Kenapa pindah kampus tidak mengubah paket:** akun, RADIUS, dan gateway semuanya **terpusat di HQ**. Semua trafik internet dari keempat kampus memang lewat Core (tempat NAT berada), jadi batas kecepatan diterapkan di satu titik yang sama, dari mana pun perangkat tersambung.

**Prinsip VLAN:** VLAN dibagi **per lokasi** (kampus/gedung), **bukan per paket**. Pindah gedung berarti IP berubah, tapi akun dan paket tetap sama.

---

## 1. Rencana pengalamatan

### 1.1 Kode kampus

| Kode | Kampus |
|---|---|
| **1** | Pusat |
| **2** | Viktor |
| **3** | Witana |
| **4** | Serang |

Kode ini dipakai di subnet WAN (10.10.**kode**.0/30), subnet LAN (10.**kode**.VLAN.0/24), dan Router-ID (2.2.2.**kode**).

### 1.2 Backbone & server farm

| Segmen | Subnet | Perangkat & IP |
|---|---|---|
| ISP ↔ Core | 203.0.113.0/30 | ISP-Router Gi0/1 = .1, Core Gi0/0/0 = .2 |
| "Internet" simulasi | 8.8.8.8/32 | Loopback0 di ISP-Router |
| Server farm HQ | 10.0.1.0/24 | Core Gi0/0/1 = **.1** (gateway) |
| | | Core-Switch-HQ (mgmt) = .2 |
| | | RADIUS-Server-1 = .100 |
| | | RADIUS-Server-2 = .101 |
| | | DNS-NTP-Server = .102 |
| | | WLC-Central = .103 |
| | | Portal-Server = .104 |

### 1.3 WAN serial (Core → kampus)

| Kode | Kampus | Port Core | Port kampus | Subnet | IP Core | IP kampus | Router-ID OSPF |
|---|---|---|---|---|---|---|---|
| 1 | Pusat | Se0/1/0 | Se0/3/0 | 10.10.1.0/30 | .1 | .2 | 2.2.2.1 |
| 2 | Viktor | Se0/2/0 | Se0/3/0 | 10.10.2.0/30 | .1 | .2 | 2.2.2.2 |
| 3 | Witana | Se0/1/1 | Se0/3/0 | 10.10.3.0/30 | .1 | .2 | 2.2.2.3 |
| 4 | Serang | Se0/2/1 | Se0/3/0 | 10.10.4.0/30 | .1 | .2 | 2.2.2.4 |

Router-ID Core = **1.1.1.1**.

Port fisik di Core sengaja tidak diurutkan ulang (Viktor tetap di Se0/2/0, Witana di Se0/1/1). Dengan begitu, kabel yang sudah terpasang tidak perlu dibongkar. Yang mengikuti kode kampus hanya IP dan Router-ID.

### 1.4 LAN kampus

Pola subnet: **10.<kode kampus>.<VLAN>.0/24**.

| Kode | Kampus | VLAN | Nama | Subnet | Gateway | DHCP pool |
|---|---|---|---|---|---|---|
| 1 | Pusat | 10 | USER | 10.1.10.0/24 | 10.1.10.1 | .11–.254 |
| 1 | Pusat | 50 | MGMT | 10.1.50.0/24 | 10.1.50.1 | – |
| 2 | Viktor | 10 | GEDUNG-A | 10.2.10.0/24 | 10.2.10.1 | .11–.254 |
| 2 | Viktor | 20 | GEDUNG-B | 10.2.20.0/24 | 10.2.20.1 | .11–.254 |
| 2 | Viktor | 30 | GEDUNG-C | 10.2.30.0/24 | 10.2.30.1 | .11–.254 |
| 2 | Viktor | 50 | MGMT | 10.2.50.0/24 | 10.2.50.1 | – |
| 3 | Witana | 10 | USER | 10.3.10.0/24 | 10.3.10.1 | .11–.254 |
| 3 | Witana | 50 | MGMT | 10.3.50.0/24 | 10.3.50.1 | – |
| 4 | Serang | 10 | USER | 10.4.10.0/24 | 10.4.10.1 | .11–.254 |
| 4 | Serang | 50 | MGMT | 10.4.50.0/24 | 10.4.50.1 | – |

Alamat .2 sampai .10 di setiap subnet dicadangkan untuk perangkat statis (switch, dan lain-lain).

**IP manajemen switch (VLAN 50):**

| Switch | IP |
|---|---|
| Switch-Pusat | 10.1.50.2 |
| Dist-Switch-Viktor | 10.2.50.2 |
| Acc-Switch-Viktor-A / B / C | 10.2.50.3 / .4 / .5 |
| Switch-Witana | 10.3.50.2 |
| Switch-Serang | 10.4.50.2 |

### 1.5 Akun WiFi (di RADIUS)

| Username | Password | Paket |
|---|---|---|
| silver01 | silver2024 | Silver (2 Mbps) |
| gold01 | gold2024 | Gold (5–7 Mbps) |
| dosen01 | dosen2024 | Dosen (belasan–puluhan Mbps) |

RADIUS shared secret: `unpam@radius2024`

### 1.6 Nama DNS

| Nama | IP |
|---|---|
| wifi.unpam.ac.id | 10.0.1.104 (Portal-Server) |
| unpam.ac.id | 10.0.1.102 |

---

## 2. Daftar perangkat

### 2.1 HQ / backbone

| Nama | Model PT 9.x | Modul tambahan |
|---|---|---|
| Cloud | Cloud-PT | – |
| ISP-Router | Router 2911 | – |
| Core-Router-UNPAM | ISR 4321 | 2× **NIM-2T** (bay 0/1 dan 0/2) |
| Core-Switch-HQ | Switch 3650-24PS | **AC-POWER-SUPPLY** |
| RADIUS-Server-1 | Server-PT | – |
| RADIUS-Server-2 | Server-PT | – |
| DNS-NTP-Server | Server-PT | – |
| WLC-Central | WLC-2504 | – |
| Portal-Server | Server-PT | – |

### 2.2 Kampus

| Kode | Kampus | Router | Switch | AP | Laptop |
|---|---|---|---|---|---|
| 1 | Pusat | Router-Pusat (2911 + HWIC-2T) | Switch-Pusat (2960-24TT) | AP-Pusat-1, AP-Pusat-2, AP-Pusat-3 | Laptop-Gold |
| 2 | Viktor | Router-Viktor (2911 + HWIC-2T) | Dist-Switch-Viktor (3650-24PS + AC-POWER-SUPPLY), Acc-Switch-Viktor-A/B/C (2960-24TT) | AP-Viktor-A, AP-Viktor-B, AP-Viktor-C | Laptop-Silver, Laptop-Dosen |
| 3 | Witana | Router-Witana (2911 + HWIC-2T) | Switch-Witana (2960-24TT) | AP-Witana | Laptop-Witana |
| 4 | Serang | Router-Serang (2911 + HWIC-2T) | Switch-Serang (2960-24TT) | AP-Serang | Laptop-Serang |

Semua AP memakai model **Access-Point-PT-AC**. Semua laptop memakai model **Laptop-PT** dengan modul **WPC300N**.

Nama laptop hanya label untuk demo. Paket sebenarnya ditentukan oleh **akun yang dipakai login**, bukan oleh perangkatnya.

### 2.3 Tata letak kanvas (saran)

```
                         [Cloud]
                            │
                       [ISP-Router]
                            │
 [RADIUS-1][RADIUS-2][DNS-NTP][WLC][Portal]
           └────[Core-Switch-HQ]────[Core-Router-UNPAM]
                                    ╱     │      │      ╲
                        [R-Pusat] [R-Witana] [R-Serang] [R-Viktor]
                            │         │          │           │
                        [SW-Pusat][SW-Witana][SW-Serang] [Dist-SW-Viktor]
                         ╱  │  ╲      │          │        ╱     │     ╲
                       AP1 AP2 AP3   AP          AP     Acc-A  Acc-B  Acc-C
                                                          │      │      │
                                                        AP-A   AP-B   AP-C
```

---

## 3. Persiapan kanvas & modul

### 3.1 Kanvas
1. **File > New**.
2. **Options > Preferences > Interface**: centang *Show Device Model Labels* dan *Show Port Labels Always*.
3. Letakkan semua perangkat dari bagian 2, lalu ganti nama setiap perangkat (klik perangkat → tab Config → Display Name).

### 3.2 Modul

Selalu **matikan power dulu** (tombol I/O di gambar chassis), pasang modul, lalu **nyalakan lagi**.

| Perangkat | Langkah |
|---|---|
| Core-Router-UNPAM (ISR 4321) | Lepas 2 NIM-COVER, pasang **NIM-2T** di bay 0/1 dan 0/2. Hasilnya: Se0/1/0, Se0/1/1, Se0/2/0, Se0/2/1. |
| Router kampus (2911) | Pasang **HWIC-2T** di slot yang menghasilkan **Se0/3/0**. Kalau yang muncul Se0/0/0, pindahkan modul ke slot lain, atau ganti `s0/3/0` di config dengan port yang muncul. |
| Core-Switch-HQ & Dist-Switch-Viktor (3650) | Pasang **AC-POWER-SUPPLY**. **Tanpa modul ini switch mati total** dan semua link-nya merah. |
| Semua Laptop | Lepas modul Ethernet bawaan, pasang **WPC300N**. |

✅ Cek di setiap router: `show ip interface brief`. Semua port serial harus sudah muncul di daftar.

---

## 4. Kabel

Gunakan **Copper Straight-Through** untuk semua kabel Ethernet. Untuk serial, gunakan **Serial DCE** dan **klik Core lebih dulu**, supaya ujung DCE (sumber clock) ada di sisi Core.

### 4.1 Backbone & server farm

| Dari | Port | Ke | Port | Jenis |
|---|---|---|---|---|
| Cloud | Ethernet6 | ISP-Router | Gi0/0 | Copper straight |
| ISP-Router | Gi0/1 | Core-Router-UNPAM | Gi0/0/0 | Copper straight |
| Core-Router-UNPAM | Gi0/0/1 | Core-Switch-HQ | Gi1/0/1 | Copper straight |
| Core-Switch-HQ | Gi1/0/2 | RADIUS-Server-1 | Fa0 | Copper straight |
| Core-Switch-HQ | Gi1/0/3 | RADIUS-Server-2 | Fa0 | Copper straight |
| Core-Switch-HQ | Gi1/0/4 | DNS-NTP-Server | Fa0 | Copper straight |
| Core-Switch-HQ | Gi1/0/5 | WLC-Central | Gi0/0/1 (atau port pertama) | Copper straight |
| Core-Switch-HQ | Gi1/0/6 | Portal-Server | Fa0 | Copper straight |

### 4.2 WAN serial

| Dari (DCE) | Port | Ke (DTE) | Port | Kode |
|---|---|---|---|---|
| Core-Router-UNPAM | Se0/1/0 | Router-Pusat | Se0/3/0 | 1 |
| Core-Router-UNPAM | Se0/2/0 | Router-Viktor | Se0/3/0 | 2 |
| Core-Router-UNPAM | Se0/1/1 | Router-Witana | Se0/3/0 | 3 |
| Core-Router-UNPAM | Se0/2/1 | Router-Serang | Se0/3/0 | 4 |

### 4.3 Pusat

| Dari | Port | Ke | Port |
|---|---|---|---|
| Router-Pusat | Gi0/0 | Switch-Pusat | Gi0/1 |
| Switch-Pusat | Fa0/1 | AP-Pusat-1 | Port0 |
| Switch-Pusat | Fa0/2 | AP-Pusat-2 | Port0 |
| Switch-Pusat | Fa0/3 | AP-Pusat-3 | Port0 |

### 4.4 Viktor

| Dari | Port | Ke | Port | Fungsi |
|---|---|---|---|---|
| Router-Viktor | Gi0/0 | Dist-Switch-Viktor | Gi1/0/1 | Trunk 10,20,30,50 |
| Dist-Switch-Viktor | Gi1/0/2 | Acc-Switch-Viktor-A | Gi0/1 | Trunk 10,50 |
| Dist-Switch-Viktor | Gi1/0/3 | Acc-Switch-Viktor-B | Gi0/1 | Trunk 20,50 |
| Dist-Switch-Viktor | Gi1/0/4 | Acc-Switch-Viktor-C | Gi0/1 | Trunk 30,50 |
| Acc-Switch-Viktor-A | Fa0/1 | AP-Viktor-A | Port0 | Access VLAN 10 |
| Acc-Switch-Viktor-B | Fa0/1 | AP-Viktor-B | Port0 | Access VLAN 20 |
| Acc-Switch-Viktor-C | Fa0/1 | AP-Viktor-C | Port0 | Access VLAN 30 |

### 4.5 Witana & Serang

| Dari | Port | Ke | Port |
|---|---|---|---|
| Router-Witana | Gi0/0 | Switch-Witana | Gi0/1 |
| Switch-Witana | Fa0/1 | AP-Witana | Port0 |
| Router-Serang | Gi0/0 | Switch-Serang | Gi0/1 |
| Switch-Serang | Fa0/1 | AP-Serang | Port0 |

Laptop **tidak** memakai kabel. Semuanya tersambung lewat WiFi.

**Membaca status link:** segitiga hijau = up, oranye = switch sedang menjalankan STP (tunggu sekitar 30 detik atau tekan ⏩), merah = down. **Garis serial memang selalu berwarna merah** (zig-zag); status link dilihat dari segitiganya.

---

## 5. Konfigurasi backbone

**Cara memasukkan config di setiap perangkat:** klik perangkat → tab **CLI** → tekan Enter. Kalau muncul pertanyaan *"initial configuration dialog?"*, jawab `no`. Lalu tempel blok config.

Semua perintah `show running-config`, `configure terminal`, dan `copy ...` hanya bisa dijalankan di mode **`#`** (setelah `enable`). Di mode `>`, hasilnya `% Invalid input`.

**Cara menyimpan setelah setiap perangkat selesai:**
```
copy running-config startup-config
```
Saat muncul `Destination filename [startup-config]?`, tekan **Enter**. Setelah itu tekan **Ctrl+S** di Packet Tracer.

> `write memory` hasilnya sama dengan `copy running-config startup-config`. NVRAM setiap perangkat tersimpan **di dalam file .pkt**, jadi tanpa Ctrl+S semuanya tetap hilang saat Packet Tracer ditutup.

### 5.1 Cloud
Tidak perlu dikonfigurasi. Cloud hanya simbol internet. "Internet" disimulasikan oleh Loopback 8.8.8.8 di ISP-Router.

### 5.2 ISP-Router

```
enable
configure terminal
hostname ISP-Router
no ip domain-lookup

interface g0/0
 description Ke-Cloud
 no shutdown
 exit

interface g0/1
 description Ke-Core-UNPAM
 ip address 203.0.113.1 255.255.255.252
 no shutdown
 exit

interface loopback0
 description Simulasi-Internet
 ip address 8.8.8.8 255.255.255.255
 exit
end
copy running-config startup-config
```

ISP tidak butuh rute ke jaringan 10.x, karena semua trafik UNPAM keluar dengan IP 203.0.113.2 (hasil NAT di Core).

### 5.3 Core-Router-UNPAM

```
enable
configure terminal
hostname Core-Router-UNPAM
no ip domain-lookup

interface g0/0/0
 description Ke-ISP
 ip address 203.0.113.2 255.255.255.252
 ip nat outside
 no shutdown
 exit

interface g0/0/1
 description Ke-Server-Farm-HQ
 ip address 10.0.1.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface s0/1/0
 description WAN-1-Pusat
 ip address 10.10.1.1 255.255.255.252
 clock rate 2000000
 ip nat inside
 no shutdown
 exit

interface s0/2/0
 description WAN-2-Viktor
 ip address 10.10.2.1 255.255.255.252
 clock rate 2000000
 ip nat inside
 no shutdown
 exit

interface s0/1/1
 description WAN-3-Witana
 ip address 10.10.3.1 255.255.255.252
 clock rate 2000000
 ip nat inside
 no shutdown
 exit

interface s0/2/1
 description WAN-4-Serang
 ip address 10.10.4.1 255.255.255.252
 clock rate 2000000
 ip nat inside
 no shutdown
 exit

ip route 0.0.0.0 0.0.0.0 203.0.113.1

router ospf 1
 router-id 1.1.1.1
 network 10.0.1.0 0.0.0.255 area 0
 network 10.10.0.0 0.0.255.255 area 0
 passive-interface g0/0/1
 default-information originate
 exit

ip access-list standard NAT_TRAFFIC
 permit 10.0.0.0 0.255.255.255
 exit
ip nat inside source list NAT_TRAFFIC interface g0/0/0 overload

ntp server 10.0.1.102
end
copy running-config startup-config
```

Penjelasan beberapa perintah:
- `default-information originate` membuat Core membagikan default route ke semua kampus lewat OSPF, jadi router kampus tidak perlu static route.
- **Gi0/0/0 (ke ISP) harus `ip nat outside`**. Interface lain harus `ip nat inside`. Kalau Gi0/0/0 salah diberi `inside`, ping 8.8.8.8 dari Core tetap berhasil, tapi **dari semua kampus gagal**.
- Port serial diberi `ip nat inside` karena trafik dari kampus masuk lewat serial.
- Kalau `clock rate` menghasilkan error, artinya ujung kabel di sisi Core adalah DTE. Pasang ulang kabelnya dengan klik Core lebih dulu, atau pindahkan `clock rate` ke router kampus.

✅ **Cek:**
```
ping 203.0.113.1
ping 8.8.8.8
show running-config | include nat
```
- Kedua ping harus berhasil.
- Hasil `include nat` harus berisi **1×** `ip nat outside`, **5×** `ip nat inside`, dan satu baris `ip nat inside source list ...`.
- Link serial masih down sampai router kampus dikonfigurasi, dan itu normal.

### 5.4 Core-Switch-HQ (3650)

Pastikan AC-POWER-SUPPLY sudah terpasang.

```
enable
configure terminal
hostname Core-Switch-HQ
no ip domain-lookup

interface range g1/0/2 - 6
 description Server-Farm
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 exit

interface g1/0/1
 description Ke-Core-Router
 switchport mode access
 switchport access vlan 1
 exit

interface vlan 1
 ip address 10.0.1.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.0.1.1
end
copy running-config startup-config
```

`spanning-tree portfast` membuat port server langsung hijau tanpa menunggu STP.

---

## 6. Server farm HQ (GUI)

Semua server dikonfigurasi lewat GUI. Klik server → tab **Desktop** → **IP Configuration** → pilih **Static**.

| Server | IP | Mask | Gateway | DNS |
|---|---|---|---|---|
| RADIUS-Server-1 | 10.0.1.100 | 255.255.255.0 | 10.0.1.1 | 10.0.1.102 |
| RADIUS-Server-2 | 10.0.1.101 | 255.255.255.0 | 10.0.1.1 | 10.0.1.102 |
| DNS-NTP-Server | 10.0.1.102 | 255.255.255.0 | 10.0.1.1 | 10.0.1.102 |
| Portal-Server | 10.0.1.104 | 255.255.255.0 | 10.0.1.1 | 10.0.1.102 |

> ⚠️ Di **setiap server**, buka tab **Services → DHCP** dan pastikan statusnya **Off**. Kalau ada server yang menyala DHCP-nya, ia bisa membagikan IP yang salah.

### 6.1 RADIUS-Server-1 & RADIUS-Server-2

Tab **Services → AAA**:
1. Service: **On**.
2. **Network Configuration** (perangkat yang boleh bertanya ke RADIUS):
   - Client Name: `Portal-Gateway`
   - Client IP: `10.0.1.1`
   - Secret: `unpam@radius2024`
   - Server Type: `Radius`
   - Klik **Add**.
3. **User Setup**: tambahkan ketiga akun dari tabel 1.5 (`silver01`, `gold01`, `dosen01`).

RADIUS-Server-2 diisi **persis sama**. Ia berperan sebagai cadangan (redundansi).

Client RADIUS-nya adalah Core (10.0.1.1), karena di desain ini Core berperan sebagai gateway portal yang meneruskan login ke RADIUS.

### 6.2 DNS-NTP-Server

Tab **Services → DNS**: Service **On**, lalu tambahkan dua record:

| Name | Type | Address |
|---|---|---|
| wifi.unpam.ac.id | A Record | 10.0.1.104 |
| unpam.ac.id | A Record | 10.0.1.102 |

Tab **Services → NTP**: Service **On**, Authentication **Disable**.

### 6.3 Portal-Server (halaman login)

Tab **Services → HTTP**: HTTP **On**.

1. Klik **New**, beri nama file `login.html`, lalu isi:

```html
<html>
<body>
<h2>WiFi UNPAM</h2>
<p>Silakan login dengan akun WiFi Anda.</p>
<p>Username: ____________</p>
<p>Password: ____________</p>
<p>[ LOGIN ]</p>
<hr>
<p>Paket tersedia:</p>
<p>Silver - 2 Mbps</p>
<p>Gold - 5-7 Mbps</p>
<p>Dosen - belasan hingga puluhan Mbps</p>
<p>Satu akun berlaku di semua AP, gedung, dan kampus UNPAM.</p>
</body>
</html>
```

2. Opsional: edit juga `index.html` dengan isi yang sama, supaya `wifi.unpam.ac.id` tanpa `/login.html` langsung menampilkan halaman login.

Web browser di Packet Tracer hanya mendukung HTML sederhana. Form input sungguhan (`<input>`) biasanya tidak bisa dipakai, jadi kolom login ditampilkan sebagai teks saja.

### 6.4 WLC-Central

Klik WLC → tab **Config** → bagian Management Interface (nama tab bisa sedikit berbeda antar versi PT):
- IP: `10.0.1.103`
- Mask: `255.255.255.0`
- Gateway: `10.0.1.1`

Di desain ini WLC **hanya representasi**. Di slide, perannya dijelaskan sebagai pengelola AP terpusat (kanal, daya pancar, roaming). AP-PT-AC di topologi ini dikonfigurasi manual, bukan lewat WLC.

✅ **Cek dari Core-Router-UNPAM:**
```
ping 10.0.1.100
ping 10.0.1.101
ping 10.0.1.102
ping 10.0.1.103
ping 10.0.1.104
```
Ping pertama ke setiap IP boleh `.!!!!` karena proses ARP.

---

## 7. Kampus 1: Pusat

### 7.1 Switch-Pusat (2960)

```
enable
configure terminal
hostname Switch-Pusat
no ip domain-lookup

vlan 10
 name USER
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Router-Pusat
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 exit

interface range fa0/1 - 3
 description AP-Pusat
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.1.50.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.1.50.1
end
copy running-config startup-config
```

### 7.2 Router-Pusat (2911)

```
enable
configure terminal
hostname Router-Pusat
no ip domain-lookup

interface s0/3/0
 description WAN-ke-Core
 ip address 10.10.1.2 255.255.255.252
 no shutdown
 exit

interface g0/0
 description Trunk-ke-Switch-Pusat
 no ip address
 no shutdown
 exit

interface g0/0.10
 description USER
 encapsulation dot1Q 10
 ip address 10.1.10.1 255.255.255.0
 exit

interface g0/0.50
 description MGMT
 encapsulation dot1Q 50
 ip address 10.1.50.1 255.255.255.0
 exit

ip dhcp excluded-address 10.1.10.1 10.1.10.10
ip dhcp pool PUSAT-USER
 network 10.1.10.0 255.255.255.0
 default-router 10.1.10.1
 dns-server 10.0.1.102
 exit

router ospf 1
 router-id 2.2.2.1
 network 10.10.1.0 0.0.0.3 area 0
 network 10.1.0.0 0.0.255.255 area 0
 passive-interface g0/0.10
 passive-interface g0/0.50
 exit
end
copy running-config startup-config
```

✅ **Cek:**
```
show ip interface brief    → Se0/3/0, Gi0/0, Gi0/0.10, Gi0/0.50 semuanya up/up
show ip ospf neighbor      → 1.1.1.1 FULL
show ip route              → ada O*E2 0.0.0.0/0 via 10.10.1.1
ping 10.1.50.2             → switch (trunk jalan)
ping 10.0.1.104            → Portal-Server
ping 8.8.8.8               → internet
```

---

## 8. Kampus 2: Viktor (multi-gedung)

Di Viktor, setiap gedung punya VLAN sendiri (A = 10, B = 20, C = 30). Tujuannya untuk mendemokan bahwa **pindah gedung berarti IP berubah, tapi akun dan paket tetap sama**.

### 8.1 Dist-Switch-Viktor (3650)

Pastikan AC-POWER-SUPPLY sudah terpasang.

3650 di Packet Tracer **tidak punya** perintah `switchport trunk encapsulation dot1q` (hanya mendukung dot1q), jadi baris itu tidak dipakai di sini.

```
enable
configure terminal
hostname Dist-Switch-Viktor
no ip domain-lookup

vlan 10
 name GEDUNG-A
vlan 20
 name GEDUNG-B
vlan 30
 name GEDUNG-C
vlan 50
 name MGMT
 exit

interface g1/0/1
 description Trunk-ke-Router-Viktor
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,50
 exit

interface g1/0/2
 description Trunk-ke-Acc-A
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 exit

interface g1/0/3
 description Trunk-ke-Acc-B
 switchport mode trunk
 switchport trunk allowed vlan 20,50
 exit

interface g1/0/4
 description Trunk-ke-Acc-C
 switchport mode trunk
 switchport trunk allowed vlan 30,50
 exit

interface vlan 50
 ip address 10.2.50.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.2.50.1
end
copy running-config startup-config
```

✅ Cek dengan `show interfaces trunk`. Gi1/0/1 sampai Gi1/0/4 harus bermode **on** dengan encapsulation **802.1q**. Port yang access switch-nya belum dikonfigurasi boleh belum muncul.

### 8.2 Acc-Switch-Viktor-A (2960)

```
enable
configure terminal
hostname Acc-Switch-Viktor-A
no ip domain-lookup

vlan 10
 name GEDUNG-A
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Dist
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 exit

interface fa0/1
 description AP-Viktor-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.2.50.3 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.2.50.1
end
copy running-config startup-config
```

### 8.3 Acc-Switch-Viktor-B (2960)

```
enable
configure terminal
hostname Acc-Switch-Viktor-B
no ip domain-lookup

vlan 20
 name GEDUNG-B
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Dist
 switchport mode trunk
 switchport trunk allowed vlan 20,50
 exit

interface fa0/1
 description AP-Viktor-B
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.2.50.4 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.2.50.1
end
copy running-config startup-config
```

### 8.4 Acc-Switch-Viktor-C (2960)

```
enable
configure terminal
hostname Acc-Switch-Viktor-C
no ip domain-lookup

vlan 30
 name GEDUNG-C
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Dist
 switchport mode trunk
 switchport trunk allowed vlan 30,50
 exit

interface fa0/1
 description AP-Viktor-C
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.2.50.5 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.2.50.1
end
copy running-config startup-config
```

### 8.5 Router-Viktor (2911)

```
enable
configure terminal
hostname Router-Viktor
no ip domain-lookup

interface s0/3/0
 description WAN-ke-Core
 ip address 10.10.2.2 255.255.255.252
 no shutdown
 exit

interface g0/0
 description Trunk-ke-Dist-Switch-Viktor
 no ip address
 no shutdown
 exit

interface g0/0.10
 description GEDUNG-A
 encapsulation dot1Q 10
 ip address 10.2.10.1 255.255.255.0
 exit

interface g0/0.20
 description GEDUNG-B
 encapsulation dot1Q 20
 ip address 10.2.20.1 255.255.255.0
 exit

interface g0/0.30
 description GEDUNG-C
 encapsulation dot1Q 30
 ip address 10.2.30.1 255.255.255.0
 exit

interface g0/0.50
 description MGMT
 encapsulation dot1Q 50
 ip address 10.2.50.1 255.255.255.0
 exit

ip dhcp excluded-address 10.2.10.1 10.2.10.10
ip dhcp excluded-address 10.2.20.1 10.2.20.10
ip dhcp excluded-address 10.2.30.1 10.2.30.10

ip dhcp pool VIKTOR-GEDUNG-A
 network 10.2.10.0 255.255.255.0
 default-router 10.2.10.1
 dns-server 10.0.1.102
 exit
ip dhcp pool VIKTOR-GEDUNG-B
 network 10.2.20.0 255.255.255.0
 default-router 10.2.20.1
 dns-server 10.0.1.102
 exit
ip dhcp pool VIKTOR-GEDUNG-C
 network 10.2.30.0 255.255.255.0
 default-router 10.2.30.1
 dns-server 10.0.1.102
 exit

router ospf 1
 router-id 2.2.2.2
 network 10.10.2.0 0.0.0.3 area 0
 network 10.2.0.0 0.0.255.255 area 0
 passive-interface g0/0.10
 passive-interface g0/0.20
 passive-interface g0/0.30
 passive-interface g0/0.50
 exit
end
copy running-config startup-config
```

✅ **Cek:**
```
ping 10.2.50.2   → Dist-Switch
ping 10.2.50.3   → Acc-A
ping 10.2.50.4   → Acc-B
ping 10.2.50.5   → Acc-C
show ip ospf neighbor
ping 8.8.8.8
```

---

## 9. Kampus 3: Witana

### 9.1 Switch-Witana (2960)

```
enable
configure terminal
hostname Switch-Witana
no ip domain-lookup

vlan 10
 name USER
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Router-Witana
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 exit

interface fa0/1
 description AP-Witana
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.3.50.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.3.50.1
end
copy running-config startup-config
```

### 9.2 Router-Witana (2911)

```
enable
configure terminal
hostname Router-Witana
no ip domain-lookup

interface s0/3/0
 description WAN-ke-Core
 ip address 10.10.3.2 255.255.255.252
 no shutdown
 exit

interface g0/0
 description Trunk-ke-Switch-Witana
 no ip address
 no shutdown
 exit

interface g0/0.10
 description USER
 encapsulation dot1Q 10
 ip address 10.3.10.1 255.255.255.0
 exit

interface g0/0.50
 description MGMT
 encapsulation dot1Q 50
 ip address 10.3.50.1 255.255.255.0
 exit

ip dhcp excluded-address 10.3.10.1 10.3.10.10
ip dhcp pool WITANA-USER
 network 10.3.10.0 255.255.255.0
 default-router 10.3.10.1
 dns-server 10.0.1.102
 exit

router ospf 1
 router-id 2.2.2.3
 network 10.10.3.0 0.0.0.3 area 0
 network 10.3.0.0 0.0.255.255 area 0
 passive-interface g0/0.10
 passive-interface g0/0.50
 exit
end
copy running-config startup-config
```

✅ Cek sama seperti Pusat. Untuk trunk, ping ke `10.3.50.2`.

---

## 10. Kampus 4: Serang

### 10.1 Switch-Serang (2960)

```
enable
configure terminal
hostname Switch-Serang
no ip domain-lookup

vlan 10
 name USER
vlan 50
 name MGMT
 exit

interface g0/1
 description Trunk-ke-Router-Serang
 switchport mode trunk
 switchport trunk allowed vlan 10,50
 exit

interface fa0/1
 description AP-Serang
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 exit

interface vlan 50
 ip address 10.4.50.2 255.255.255.0
 no shutdown
 exit
ip default-gateway 10.4.50.1
end
copy running-config startup-config
```

### 10.2 Router-Serang (2911)

```
enable
configure terminal
hostname Router-Serang
no ip domain-lookup

interface s0/3/0
 description WAN-ke-Core
 ip address 10.10.4.2 255.255.255.252
 no shutdown
 exit

interface g0/0
 description Trunk-ke-Switch-Serang
 no ip address
 no shutdown
 exit

interface g0/0.10
 description USER
 encapsulation dot1Q 10
 ip address 10.4.10.1 255.255.255.0
 exit

interface g0/0.50
 description MGMT
 encapsulation dot1Q 50
 ip address 10.4.50.1 255.255.255.0
 exit

ip dhcp excluded-address 10.4.10.1 10.4.10.10
ip dhcp pool SERANG-USER
 network 10.4.10.0 255.255.255.0
 default-router 10.4.10.1
 dns-server 10.0.1.102
 exit

router ospf 1
 router-id 2.2.2.4
 network 10.10.4.0 0.0.0.3 area 0
 network 10.4.0.0 0.0.255.255 area 0
 passive-interface g0/0.10
 passive-interface g0/0.50
 exit
end
copy running-config startup-config
```

✅ Cek sama seperti Pusat. Untuk trunk, ping ke `10.4.50.2`.

---

## 11. Access Point & Laptop

### 11.1 Semua AP: satu SSID terbuka

Klik AP → tab **Config** → **Port 1**:
- SSID: **`UNPAM-WiFi`** (sama persis di semua AP, termasuk huruf besar-kecilnya)
- Authentication: **Disabled**. SSID captive portal memang terbuka; autentikasinya terjadi di halaman login, bukan di WiFi.
- Channel: ikuti tabel di bawah. AP yang berdekatan diberi kanal berbeda (1/6/11) supaya tidak saling mengganggu.

| AP | Channel |
|---|---|
| AP-Pusat-1 | 1 |
| AP-Pusat-2 | 6 |
| AP-Pusat-3 | 11 |
| AP-Viktor-A | 1 |
| AP-Viktor-B | 6 |
| AP-Viktor-C | 11 |
| AP-Witana | 1 |
| AP-Serang | 1 |

AP-PT-AC tidak perlu IP. Di Packet Tracer, AP ini bekerja sebagai jembatan (bridge) antara WiFi dan port kabelnya.

### 11.2 Laptop

1. Pastikan modul WPC300N sudah terpasang (bagian 3.2).
2. Tab **Desktop → IP Configuration** → pilih **DHCP**.
3. Tab **Desktop → PC Wireless** → tab **Connect** → pilih **UNPAM-WiFi** → **Connect**.

Penempatan laptop untuk demo:

| Laptop | Kampus / gedung | IP yang diharapkan | Akun untuk demo login |
|---|---|---|---|
| Laptop-Gold | 1 Pusat | 10.1.10.x | gold01 |
| Laptop-Silver | 2 Viktor Gedung A | 10.2.10.x | silver01 |
| Laptop-Dosen | 2 Viktor Gedung C | 10.2.30.x | dosen01 |
| Laptop-Witana | 3 Witana | 10.3.10.x | silver01 |
| Laptop-Serang | 4 Serang | 10.4.10.x | gold01 |

Di Packet Tracer, laptop tersambung ke AP berdasarkan **jarak di Physical Workspace**. Kalau semua perangkat ada di lokasi fisik yang sama (bawaan PT), laptop bisa tersambung ke AP kampus lain. Untuk memastikan laptop tersambung ke AP yang benar, lihat bagian 15 (Troubleshooting).

---

## 12. Verifikasi

Kerjakan dari atas ke bawah. Kalau satu langkah gagal, perbaiki dulu sebelum lanjut.

| # | Di mana | Perintah | Hasil yang diharapkan |
|---|---|---|---|
| 1 | Core | `ping 8.8.8.8` | Berhasil |
| 2 | Core | `show ip ospf neighbor` | 4 neighbor (2.2.2.1–2.2.2.4) FULL |
| 3 | Core | `show ip route ospf` | Rute 10.1.x (Pusat), 10.2.x (Viktor), 10.3.x (Witana), 10.4.x (Serang) |
| 4 | Core | `ping 10.0.1.100` sampai `.104` | Semua berhasil |
| 5 | Setiap router kampus | `show ip route` | Ada `O*E2 0.0.0.0/0` (default route dari Core) |
| 6 | Setiap router kampus | `ping 8.8.8.8` | Berhasil. Kalau gagal padahal dari Core berhasil, cek `ip nat outside` di Gi0/0/0 Core |
| 7 | Setiap laptop | `ipconfig` | IP sesuai tabel 11.2 |
| 8 | Setiap laptop | `ping 10.0.1.104` | Berhasil (portal terjangkau dari kampus mana pun) |
| 9 | Setiap laptop | `ping 8.8.8.8` | Berhasil (internet lewat NAT di Core) |
| 10 | Setiap laptop | Web Browser → `wifi.unpam.ac.id/login.html` | Halaman login muncul |
| 11 | Setiap laptop | `tracert 8.8.8.8` | Melewati router kampus → Core (10.10.x.1) → ISP |
| 12 | Core | `show ip nat translations` | Ada translasi dari IP laptop/kampus ke 203.0.113.2 |

Langkah 10 membuktikan bahwa DNS dan portal terpusat bisa diakses dari semua kampus. Langkah 11 membuktikan bahwa semua trafik lewat satu titik gateway di HQ.

**Setelah semua lolos:** jalankan `copy running-config startup-config` di setiap router dan switch, lalu **File > Save As → `TOPOLOGI_UNPAM_CaptivePortal.pkt`**.

---

## 13. Skenario demo presentasi

**Demo 1: Satu portal untuk semua kampus**
1. Buka Laptop-Gold (Pusat) → `ipconfig` → IP 10.1.10.x.
2. Buka Web Browser → `wifi.unpam.ac.id/login.html` → halaman login muncul.
3. Lakukan hal yang sama di Laptop-Serang → IP 10.4.10.x, **halaman login yang sama** muncul.
4. Poin yang disampaikan: IP berbeda di tiap kampus, tapi portal dan RADIUS-nya satu, di HQ.

**Demo 2: Pindah gedung di Viktor**
1. Laptop-Silver di Gedung A → IP 10.2.10.x.
2. Di Physical Workspace, pindahkan laptop ke dekat AP-Viktor-B, lalu sambungkan ulang ke UNPAM-WiFi.
3. `ipconfig` → IP sekarang 10.2.20.x.
4. Poin yang disampaikan: IP dan VLAN berubah, tapi akun yang dipakai login tetap `silver01`, sehingga paketnya tetap Silver.

**Demo 3: Jalur trafik melewati gateway pusat**
1. Dari laptop mana pun, jalankan `tracert 8.8.8.8`.
2. Tunjukkan bahwa hop kedua selalu Core (10.10.x.1).
3. Poin yang disampaikan: karena semua trafik melewati Core, batas kecepatan per akun cukup diterapkan di satu titik ini.

**Demo 4 (slide): Isi balasan RADIUS per paket.** Lihat bagian 14.

---

## 14. Batasan Packet Tracer vs dunia nyata

| Bagian | Di Packet Tracer | Di dunia nyata |
|---|---|---|
| SSID terbuka di semua AP | ✅ Berjalan | Sama |
| DHCP per kampus/gedung | ✅ Berjalan | Sama |
| Routing ke HQ (OSPF) & NAT | ✅ Berjalan | Sama |
| Halaman login portal | ⚠️ Hanya ditampilkan. Tidak memblokir trafik sebelum login, dan form tidak benar-benar mengirim data | Gateway portal menahan semua trafik sampai login berhasil |
| Pengecekan akun ke RADIUS | ⚠️ Akun tersimpan di RADIUS, tapi portal PT tidak bisa memanggilnya | Gateway mengirim username dan password ke RADIUS |
| Batas kecepatan per akun | ❌ Tidak bisa. AAA di PT tidak bisa mengirim atribut kecepatan, dan PT tidak mensimulasikan throughput (ping selalu sekitar 0 ms) | RADIUS mengirim atribut batas kecepatan, gateway membuat antrean per perangkat |

### Cara kerja paket di dunia nyata (bahan slide)

1. Mahasiswa login dengan `gold01` di portal.
2. Gateway mengirim **Access-Request** (username + password) ke RADIUS.
3. RADIUS membalas **Access-Accept** beserta atribut batas kecepatan untuk akun itu. Contoh atribut yang umum dipakai (tergantung merek perangkat gateway):
   - `WISPr-Bandwidth-Max-Down` / `WISPr-Bandwidth-Max-Up` (standar hotspot WISPr)
   - `Mikrotik-Rate-Limit` (kalau gatewaynya MikroTik Hotspot)
4. Gateway membuat antrean (queue) khusus untuk IP/MAC perangkat itu sesuai batasnya.

| Akun | Atribut yang dikirim RADIUS (contoh) |
|---|---|
| silver01 | batas 2 Mbps |
| gold01 | batas 7 Mbps |
| dosen01 | batas 20 Mbps (atau lebih) |

5. Kalau perangkat pindah ke kampus lain, IP-nya berganti. Biasanya pengguna perlu login ulang, tapi dengan **akun yang sama**, sehingga RADIUS mengembalikan batas yang sama.

> Merek gateway dan nama atribut yang dipakai UNPAM sebenarnya **perlu dikonfirmasi** ke pengelola jaringan kampus (bisa jadi bahan wawancara riset). Atribut di atas hanya contoh yang umum dipakai.

---

## 15. Troubleshooting

| Gejala | Penyebab biasa | Perbaikan |
|---|---|---|
| Semua link di sekitar switch 3650 merah | Belum ada power supply | Tab Physical → pasang AC-POWER-SUPPLY |
| Semua link di Core merah setelah pasang NIM-2T | Router lupa dinyalakan lagi | Tekan tombol I/O di chassis |
| Link router merah | Interface masih `shutdown` | `no shutdown` di interface itu |
| Serial **up/down** | `clock rate` tidak ada di ujung DCE | `show controllers s0/x/x`, lalu pasang `clock rate 2000000` di sisi yang berstatus DCE |
| `% Invalid input` saat `show running-config` atau `conf t` | Masih di mode `>` | Ketik `enable` dulu |
| `switchport trunk encapsulation dot1q` ditolak di 3650 | Model hanya mendukung dot1q | Lewati baris itu |
| Port switch oranye | STP sedang berjalan | Tunggu sekitar 30 detik atau tekan ⏩ |
| `ping` ke switch MGMT gagal | Trunk belum jalan atau VLAN 50 tidak diizinkan | `show interfaces trunk` di switch |
| OSPF neighbor tidak muncul | Salah alamat atau wildcard, atau link serial down | `show ip interface brief`, cek perintah `network` |
| `ping 8.8.8.8` dari kampus gagal, tapi dari Core berhasil | Gi0/0/0 di Core tidak `ip nat outside` (sering salah jadi `inside`) | Di Core: `interface g0/0/0` → `no ip nat inside` → `ip nat outside` |
| `ping 8.8.8.8` dari kampus gagal, NAT sudah benar | Serial belum `ip nat inside`, atau default route tidak sampai | `show running-config \| include nat` di Core; `show ip route` di kampus |
| Laptop tidak melihat UNPAM-WiFi | Radio AP dan kartu WiFi laptop beda band | WPC300N hanya 2.4 GHz. Pastikan Port 1 AP memakai 2.4 GHz |
| Laptop tersambung ke AP kampus lain | Semua perangkat berada di lokasi fisik yang sama di PT | Physical Workspace: pisahkan AP per kampus/gedung, lalu letakkan laptop di dekat AP yang diinginkan |
| Laptop dapat IP 169.254.x.x | DHCP tidak sampai | Cek `show ip dhcp pool` di router kampus, cek VLAN access di port AP |
| Laptop dapat IP aneh (bukan 10.x) | Ada Server-PT dengan DHCP menyala | Matikan DHCP di semua server |
| Browser: "Host Name Unresolved" | DNS salah atau belum diisi | Cek DNS laptop = 10.0.1.102, cek A record di DNS-NTP-Server |

---

## 16. Melanjutkan dari build lama

### 16.1 Backbone yang sudah hijau

1. **Core:** pastikan NAT benar (bagian 5.3: 1× outside, 5× inside) dan ACL `NAT_TRAFFIC` mencakup `10.0.0.0 0.255.255.255`.
2. **Server farm:** tambahkan **Portal-Server** (bagian 6.3), A record `wifi.unpam.ac.id` (bagian 6.2), dan IP WLC `10.0.1.103` (bagian 6.4). Di RADIUS, ganti akun lama dengan `silver01`, `gold01`, `dosen01`.
3. **AP:** semua AP diubah ke SSID `UNPAM-WiFi`, Authentication **Disabled**. WPA2-Enterprise tidak dipakai lagi.

### 16.2 Pindah ke urutan kode kampus baru (Viktor = 2, Witana = 3)

Kalau WAN sudah dibangun dengan urutan lama (Witana = 10.10.2.0, Viktor = 10.10.3.0), tukar IP dan Router-ID kedua kampus. **Kabel tidak perlu diubah.** Ikuti urutan di bawah supaya tidak terjadi IP atau Router-ID ganda di tengah proses.

**Langkah 1: Router-Witana.** Matikan OSPF dulu, supaya Router-ID 2.2.2.2 tidak bentrok dengan Viktor:
```
enable
configure terminal
no router ospf 1
interface s0/3/0
 no ip address
 exit
end
```

**Langkah 2: Core-Router-UNPAM.** Tukar IP serial:
```
enable
configure terminal
interface s0/1/1
 description WAN-3-Witana
 no ip address
 exit
interface s0/2/0
 description WAN-2-Viktor
 ip address 10.10.2.1 255.255.255.252
 exit
interface s0/1/1
 ip address 10.10.3.1 255.255.255.252
 exit
end
copy running-config startup-config
```

**Langkah 3: Router-Viktor.** Ganti IP WAN, Router-ID, dan network OSPF:
```
enable
configure terminal
interface s0/3/0
 ip address 10.10.2.2 255.255.255.252
 exit
router ospf 1
 no network 10.10.3.0 0.0.0.3 area 0
 router-id 2.2.2.2
 network 10.10.2.0 0.0.0.3 area 0
 exit
end
clear ip ospf process
```
Saat muncul `Reset ALL OSPF processes? [no]:`, ketik **`yes`**. Router-ID baru hanya berlaku setelah proses OSPF di-reset.

Kalau LAN Viktor sempat dikonfigurasi dengan IP 10.3.x, hapus dulu:
```
configure terminal
no interface g0/0.10
no interface g0/0.20
no interface g0/0.30
no interface g0/0.50
no ip dhcp pool VIKTOR-GEDUNG-A
no ip dhcp pool VIKTOR-GEDUNG-B
no ip dhcp pool VIKTOR-GEDUNG-C
no ip dhcp excluded-address 10.3.10.1 10.3.10.10
no ip dhcp excluded-address 10.3.20.1 10.3.20.10
no ip dhcp excluded-address 10.3.30.1 10.3.30.10
router ospf 1
 no network 10.3.0.0 0.0.255.255 area 0
 exit
end
```
Lalu tempel ulang **seluruh config bagian 8.5** dan simpan.

**Langkah 4: Dist-Switch-Viktor dan access switch Viktor.** Kalau sudah diberi IP manajemen 10.3.50.x, tempel ulang bagian `interface vlan 50` dan `ip default-gateway` dari bagian 8.1–8.4. Perintah `ip address` yang baru otomatis menggantikan yang lama.

**Langkah 5: Router-Witana.** Tempel **seluruh config bagian 9.2**. Ini sekaligus membuat ulang OSPF dengan Router-ID 2.2.2.3.

**Langkah 6: Cek dari Core:**
```
show ip ospf neighbor
```
Hasilnya harus: 2.2.2.1 via Se0/1/0, **2.2.2.2 via Se0/2/0**, **2.2.2.3 via Se0/1/1**, dan 2.2.2.4 via Se0/2/1, semuanya FULL.

### 16.3 Pusat yang sempat memakai rencana "VLAN per paket"

Kalau Router-Pusat atau Switch-Pusat sempat dikonfigurasi dengan VLAN 20/30 atau pool GOLD/DOSEN, bersihkan dulu:

**Switch-Pusat**
```
enable
configure terminal
no vlan 20
no vlan 30
end
```
**Router-Pusat**
```
enable
configure terminal
no interface g0/0.20
no interface g0/0.30
no ip dhcp pool PUSAT-GOLD
no ip dhcp pool PUSAT-DOSEN
no ip dhcp pool PUSAT-SILVER
no ip dhcp excluded-address 10.1.20.1 10.1.20.10
no ip dhcp excluded-address 10.1.30.1 10.1.30.10
end
```
Setelah itu, tempel config bagian 7.1 dan 7.2.

### 16.4 Simpan

Jalankan `copy running-config startup-config` di setiap perangkat yang diubah, lalu **Ctrl+S**.

---

## 17. Melihat config yang tersimpan

Semua perintah ini dijalankan di mode **`#`**.

| Tujuan | Perintah |
|---|---|
| Isi yang tersimpan di NVRAM (dipakai saat reboot) | `show startup-config` |
| Config yang sedang aktif | `show running-config` |
| Satu interface | `show running-config interface g0/0/0` |
| Baris yang mengandung kata tertentu | `show running-config \| include nat` |
| Satu blok (misalnya OSPF) | `show running-config \| section ospf` |
| Mulai dari kata tertentu | `show running-config \| begin router ospf` |
| Riwayat perintah di sesi ini | `show history` (atau tekan panah atas ↑) |
| Tampilkan output tanpa jeda `--More--` | `terminal length 0` |

Kalau isi `show running-config` dan `show startup-config` sama, berarti semua perubahan sudah tersimpan.
