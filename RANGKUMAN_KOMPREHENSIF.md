# Rangkuman Komprehensif — Analisis Jaringan Wi-Fi 4 Kampus UNPAM
*Disusun dari seluruh sesi diskusi, data lapangan, kalkulasi, dan revisi.*
*Tanggal kompilasi: 27 November 2026*

---

## Daftar Isi
1. [Konteks & Skala UNPAM](#1-konteks--skala-unpam)
2. [Profil Data Per Kampus](#2-profil-data-per-kampus)
3. [Temuan Lintas Kampus — Tahap 2 Spektrum](#3-temuan-lintas-kampus--tahap-2-spektrum)
4. [Skala Pengguna Nyata & Kapasitas AP](#4-skala-pengguna-nyata--kapasitas-ap)
5. [Analisis Bandwidth Tier](#5-analisis-bandwidth-tier)
6. [Penyebab Lag, Disconnect, dan Drop Saat Idle](#6-penyebab-lag-disconnect-dan-drop-saat-idle)
7. [Arsitektur Jaringan Teridentifikasi](#7-arsitektur-jaringan-teridentifikasi)
8. [Paradoks Viktor](#8-paradoks-viktor)
9. [Lingkaran Setan Rogue AP](#9-lingkaran-setan-rogue-ap)
10. [UNPAM Serang sebagai Benchmark](#10-unpam-serang-sebagai-benchmark)
11. [Topologi Cisco Packet Tracer](#11-topologi-cisco-packet-tracer)
12. [Topik Presentasi & Argumen Utama](#12-topik-presentasi--argumen-utama)
13. [Rekomendasi Teknis per Kampus](#13-rekomendasi-teknis-per-kampus)
14. [Revisi & Koreksi Penting](#14-revisi--koreksi-penting)
15. [Catatan Data yang Masih Rumpang](#15-catatan-data-yang-masih-rumpang)
16. [Topologi Cisco — Pembahasan Lengkap](#16-topologi-cisco--pembahasan-lengkap)
17. [Alur Presentasi & Pembagian Presenter](#17-alur-presentasi--pembagian-presenter)
18. [Keterbatasan & Catatan Metodologi](#18-keterbatasan--catatan-metodologi)

---

## 1. Konteks & Skala UNPAM

UNPAM (Universitas Pamulang) adalah salah satu universitas swasta terbesar
di Indonesia dengan ~100.000 mahasiswa yang tersebar di 4 kampus.
Sistem perkuliahan dibagi 4 reguler (Pagi, Siang, Sore, Malam).

| Kampus       | Lokasi        | Prodi Unggulan                  | Mhs/sesi (estimasi) |
|--------------|---------------|---------------------------------|---------------------|
| UNPAM Pusat  | Pamulang      | Berbagai prodi                  | ~20.000             |
| UNPAM Witana | Witana Harja  | Berbagai prodi                  | ~15.000             |
| UNPAM Viktor | Viktor        | **TI, Sistem Informasi, DKV**   | ~25.000             |
| UNPAM Serang | Serang        | Berbagai prodi (lebih kecil)    | ~5.000              |

**Sistem paket WiFi berbayar:**

| Tier    | Kecepatan     | Pengguna          |
|---------|---------------|-------------------|
| Silver  | 2 Mbps        | Mahasiswa (dasar) |
| Gold    | 5–7 Mbps      | Mahasiswa (reguler)|
| Premium | 10–30+ Mbps   | Dosen / staf      |

**Kunci arsitektur**: satu login/password berlaku di semua 4 kampus
(WPA2-Enterprise dengan RADIUS terpusat) — ini infrastruktur yang canggih
dan jarang didokumentasikan pada universitas swasta Indonesia.

---

## 2. Profil Data Per Kampus

### UNPAM Pusat (Pamulang)
**Lingkup survei**: Gedung B, C, D, E, F — Lantai 4–5. Tanggal: 11 Nov 2026.

| Metrik Tahap 2 | Nilai |
|---|---|
| Entri AP terdeteksi | 99 |
| AP SSID kampus | 42 (26 BSSID unik) |
| SSID asing/rogue | **42** |
| RSSI rata-rata AP kampus | **−75,3 dBm** |
| % Kritis (≤ −75 dBm) | **57%** |
| AP di kanal non-standar 2.4 GHz | **55% (kanal 2, 5, 9 dominan)** |

**Temuan kritis:**
- Kanal 2 paling dominan (13 AP) — tumpang tindih penuh dengan kanal 1 dan 6
- Penamaan SSID tidak konsisten: `UNPAM LT.5` vs `UNPAM Lt.5` (beda case)
- Tahap 1 dan Tahap 3 (heatmap) **kosong/belum ada**
- Screenshot gagal koneksi Silver saat ramai di Lantai 5

**Status kelengkapan data:**
- Tahap 1: ✗ belum ada
- Tahap 2: ✓ ada (5 gedung)
- Tahap 3: ✗ belum ada (folder kosong)
- Tahap 4: ~ ada tapi perlu ekstraksi manual dari gambar
- Tahap 5: ✓ ada (Gold + Silver, 4 lokasi)

---

### UNPAM Witana (Witana Harja)
**Lingkup survei**: Gedung A–E, Gedung Teknik (Elektro, Fisika, Mesin), area masjid. Tanggal: 13 Nov 2026.

| Metrik Tahap 2 | Nilai |
|---|---|
| Entri AP terdeteksi | 419 |
| AP SSID kampus | 201 (71 BSSID unik) |
| SSID asing/rogue | **70** |
| RSSI rata-rata AP kampus | **−75,1 dBm** |
| % Kritis (≤ −75 dBm) | **55%** |
| Pita dominan | 5 GHz (kanal 36, 52, 149, 153, 157, 161) |

**Temuan kritis:**
- Dua SSID resmi paralel: `UNPAM WITANA` (publik) + `Kampus-Mahasiswa` (WPA2-Enterprise)
- Data 2.4 GHz **ada di Excel** (frekuensi 2412–2462 MHz terdeteksi) — bukan tidak ada
- Tahap 5 hanya mencakup Gedung Teknik, bukan Gedung A–E (di mana RSSI kritis banyak ditemukan)
- Heatmap: 4 file `.wfplan` tersedia (Witana A & B, Lt 1 & 2) tapi belum diekspor PNG

**Status kelengkapan data:**
- Tahap 1: ~ parsial (hanya Gedung E Lantai 1, 6 foto)
- Tahap 2: ✓ ada
- Tahap 3: ~ ada (4 `.wfplan`) tapi perlu ekspor PNG
- Tahap 4: ~ ada tapi perlu ekstraksi manual
- Tahap 5: ~ ada tapi tidak mencakup area RSSI kritis

---

### UNPAM Viktor
**Lingkup survei**: Gdg A (Lt 1, 2, 7), Gdg B (Basement, Lt 1, 6), Gdg C (Lab Lt 8, Perpus Lt 9). Tanggal: 3 Nov 2026.

| Metrik Tahap 2 | Nilai |
|---|---|
| Entri AP terdeteksi | **819** (terbanyak) |
| AP SSID kampus | **314** (160 BSSID unik) |
| SSID asing/rogue | **209** (tertinggi) |
| RSSI rata-rata AP kampus | **−73,5 dBm** |
| % Kritis (≤ −75 dBm) | **46%** |
| Pita dominan | 5 GHz saja di scan ini (tapi data 2.4 GHz ada di Excel) |
| Varian SSID kampus | **11 varian** (paling fragmentasi) |

**11 varian SSID Viktor:**
`UNPAM VIKTOR`, `Kampus-Mahasiswa`, `LOKET UNPAM`, `LSP UNPAM`,
`BPRSS UNPAM`, `UNPAM MASJID`, `UNPAM GEDUNG C`, `BPR UNPAM`,
`UNPAM LT.2 I`, dan 2 lainnya.

**Temuan kritis:**
- Infrastruktur AP terbesar (160 BSSID) tapi 46% masih kritis → paradoks
- Fragmentasi SSID: tiap unit/departemen tampaknya punya AP sendiri
- Data Tahap 1 **paling lengkap** (127 foto 8 lokasi) — aset terbaik
- Tahap 4 hanya 2 titik di Gdg C — tidak representatif

**Status kelengkapan data:**
- Tahap 1: ✓ paling lengkap (127 foto)
- Tahap 2: ✓ ada
- Tahap 3: ✓ 6 file `.wfplan` tersedia, perlu ekspor PNG
- Tahap 4: ~ parsial (hanya 2 titik Gdg C)
- Tahap 5: ✓ ada (Gold, 3 gedung, ada sepi+ramai)

---

### UNPAM Serang
**Lingkup survei**: Gedung A, B, C — Lantai 1, 3, 4. Tanggal: 16 Nov 2026.

| Metrik Tahap 2 | Nilai |
|---|---|
| Entri AP terdeteksi | 318 |
| AP SSID kampus | **38** (38 BSSID unik) — paling sedikit |
| SSID asing/rogue | 75 |
| RSSI rata-rata AP kampus | **−58,1 dBm** ← **terbaik** |
| % Sehat (> −65 dBm) | **92%** ← **terbaik** |
| % Kritis (≤ −75 dBm) | **5%** ← **terbaik** |
| SSID resmi | 1: `Kampus-Mahasiswa` ← **paling rapi** |

**Temuan kritis:**
- 14 AP di kanal 36 (5 GHz) yang sama → risiko co-channel interference
  jika pengguna bertumbuh, meski sekarang RSSI masih bagus
- File `.wfplan` Tahap 3 **salah folder** (tersimpan di `Tahap 1/`)
- Tahap 4 **hilang total**
- Tahap 5 paling disiplin metodologi: 3 ulangan per lokasi
- Tidak ada pembedaan sepi/ramai dari nama file Tahap 5

**Status kelengkapan data:**
- Tahap 1: ✗ belum ada (file yang ada itu sebenarnya Tahap 3)
- Tahap 2: ✓ ada
- Tahap 3: ~ ada (3 `.wfplan`) tapi salah folder, Lantai 2 tidak ada
- Tahap 4: ✗ hilang total
- Tahap 5: ✓ paling disiplin, 3 ulangan per lokasi

---

## 3. Temuan Lintas Kampus — Tahap 2 Spektrum

### Tabel Perbandingan Utama

| Metrik                  | Pusat      | Witana     | Viktor     | Serang     |
|-------------------------|------------|------------|------------|------------|
| AP kampus (BSSID unik)  | 26         | 71         | **160**    | 38         |
| RSSI rata-rata          | −75,3 dBm  | −75,1 dBm  | −73,5 dBm  | **−58,1 dBm** |
| % Kritis (≤ −75)        | **57%**    | **55%**    | 46%        | **5%**     |
| Rogue AP unik           | 42         | 70         | **209**    | 75         |
| Varian SSID             | ~7 (inkons)| 3          | **11**     | **1**      |
| Kelengkapan data        | Parsial    | Parsial    | Terlengkap | Parsial    |

### Skala RSSI (Referensi)
```
Sehat   : > −65 dBm   ████████████  (sinyal kuat, throughput maksimal)
Sedang  : −66 to −74  ████████      (masih bisa, mulai ada degradasi)
Kritis  : −75 to −85  ████          (retransmisi naik, speed drop)
Mati    : < −85 dBm   █             (koneksi tidak stabil/putus)
```

### Koreksi Data 2.4 GHz
**Penting**: RINGKASAN awal menyatakan Witana dan Viktor "mayoritas/hanya 5 GHz".
Setelah cek langsung di file Excel (kolom Frekuensi), ternyata:
- Witana `Lantai 1.xlsx`: ada 2412–2462 MHz **DAN** 5180+ MHz
- Viktor `Data mentah_.xlsx`: ada 2412–2462 MHz **DAN** 5180+ MHz
- Viktor `Gedung B.xlsx`: hanya 2.4 GHz (2412–2462 MHz)

**Data dual-band ada** — hanya nilai kolom `Band (GHz)` yang corrupt
(Excel salah baca "2.4" sebagai serial tanggal `46114.0`).
Perlu pembersihan data sebelum analisis frekuensi lebih lanjut.

---

## 4. Skala Pengguna Nyata & Kapasitas AP

### Asumsi yang Dikoreksi
UNPAM menerapkan WiFi berbayar (paket Silver/Gold/Premium).
Pengguna aktif WiFi kampus diestimasi **1/6 – 1/10 dari total mahasiswa per sesi**.
Sisanya menggunakan data seluler pribadi.

### Kalkulasi Kapasitas (1,5 device/user × 70% aktif)

**Skenario 1/10 pakai WiFi (optimis):**

| Kampus | AP  | WiFi users | Devices | User/AP | Status  |
|--------|-----|------------|---------|---------|---------|
| Viktor | 160 | 2.500      | 2.625   | 16,4    | IDEAL ✓ |
| Pusat  | 26  | 2.000      | 2.100   | 80,8    | KRITIS ✗|
| Witana | 71  | 1.500      | 1.575   | 22,2    | IDEAL ✓ |
| Serang | 38  | 500        | 525     | 13,8    | IDEAL ✓ |

**Skenario 1/6 pakai WiFi (moderat):**

| Kampus | AP  | WiFi users | Devices | User/AP | Status     |
|--------|-----|------------|---------|---------|------------|
| Viktor | 160 | 4.166      | 4.374   | 27,3    | IDEAL ✓    |
| Pusat  | 26  | 3.333      | 3.499   | 134,6   | OVERLOAD ✗ |
| Witana | 71  | 2.500      | 2.625   | 37,0    | BERAT ~    |
| Serang | 38  | 833        | 874     | 23,0    | IDEAL ✓    |

> Referensi: AP Wi-Fi 5 ideal **25–30 user aktif**; Wi-Fi 6 **50–75**

### Kesimpulan Kapasitas
- **Viktor, Witana, Serang**: kapasitas AP sudah memadai. Lag bukan dari kekurangan AP.
- **Pusat**: satu-satunya kampus dengan masalah kapasitas genuine — 26 AP jauh di bawah kebutuhan di kedua skenario.

---

## 5. Analisis Bandwidth Tier

| Aplikasi                      | Silver 2 Mbps    | Gold 6 Mbps     | Premium 20 Mbps  |
|-------------------------------|------------------|-----------------|------------------|
| Google Meet / Zoom video      | Di batas         | OK              | OK               |
| YouTube 720p                  | **Tidak bisa**   | OK              | OK               |
| YouTube 1080p                 | **Tidak bisa**   | Di batas        | OK               |
| WhatsApp / chat               | OK               | OK              | OK               |
| Google Classroom PDF          | OK               | OK              | OK               |
| Download file 100 MB          | ~7 menit         | ~2,5 menit      | 50 detik         |
| `npm install` 500 MB (TI)     | **~33 menit**    | ~11 menit       | 3 menit          |
| `docker pull` 2 GB (TI)       | **~2,2 jam**     | ~44 menit       | 13 menit         |
| Upload aset DKV 500 MB        | **~33 menit**    | ~11 menit       | 3 menit          |

**Insight penting**: Banyak keluhan "WiFi lambat" sebenarnya adalah keluhan
"paket Silver 2 Mbps tidak cukup untuk kebutuhan saya" — bukan masalah
jaringan. Ini perbedaan yang krusial untuk diagnosa dan rekomendasi.

**Viktor + TI/SI/DKV khusus**: Gold 6 Mbps pun masih bottleneck untuk
aktivitas developer (`npm`, `git clone`, `docker`) dan kreator (`Adobe CC sync`,
upload video). Rekomendasi: VLAN/SSID lab khusus dengan kuota 20–50 Mbps.

---

## 6. Penyebab Lag, Disconnect, dan Drop Saat Idle

### Matriks Penyebab per Kampus

| Penyebab                       | Pusat | Witana | Viktor | Serang |
|--------------------------------|-------|--------|--------|--------|
| **Kapasitas AP kurang**        | ★★★   | ★      | ★      | ★      |
| **Co-channel interference**    | ★★★   | ★★     | ★★★    | ★★     |
| **Silver bandwidth cap**       | ★★    | ★★     | ★★★    | ★★     |
| **RSSI kritis (penempatan)**   | ★★★   | ★★★    | ★★     | ★      |
| **Rogue AP noise**             | ★★    | ★★     | ★★★    | ★★     |
| **Fragmentasi SSID**           | ★★    | ★      | ★★★    | ★      |
| **RADIUS idle-timeout**        | ★★    | ★★     | ★★     | ★★     |
| **DHCP pool**                  | ★★    | ★      | ★      | ★      |

★★★ dominan | ★★ berkontribusi | ★ minor

---

### Penjelasan Detail per Penyebab

#### A. Co-Channel Interference (Layer 2 Wireless)
Pusat adalah kasus terburuk: 55% AP di kanal 2/5/9 (non-standar).
Kanal 2 dipakai 13 AP — tumpang tindih penuh dengan kanal 1 dan 6.

```
Kanal 2.4 GHz yang tidak overlap (standar): 1 — 6 — 11
AP Pusat banyak di kanal 2, 5, 9 → semuanya overlap dengan tetangga
```

**Mekanisme lag**: 802.11 CSMA/CA — sebelum transmit, device "dengar" dulu
(Clear Channel Assessment). Jika kanal sibuk → backoff → tunggu giliran.
Dengan co-channel massif, semua AP saling mendengar → semua backoff →
throughput total turun drastis meski user sedikit.

#### B. RSSI Kritis → Fallback ke Kecepatan Rendah (Layer 1)
RSSI < −75 dBm menyebabkan 802.11 rate adaptation fallback:
```
−50 dBm → 802.11ac 300+ Mbps
−65 dBm → 802.11ac 150 Mbps
−75 dBm → 802.11n  54 Mbps   ← zona kritis dimulai
−80 dBm → 802.11g  24 Mbps
−85 dBm → 802.11b  11 Mbps   ← hampir tidak bisa dipakai
```
57% AP Pusat dan 55% AP Witana di zona ini = throughput per user bisa
anjlok ke 11–24 Mbps theoretical, jauh di bawah Gold 6 Mbps yang diminta.

#### C. RADIUS Idle-Timeout → "Putus Padahal Tidak Kemana-mana"
Jika atribut RADIUS `Idle-Timeout = 300 detik`:
- HP masuk kantong 5 menit → idle 300 detik → AP kirim deauthentication
- Mahasiswa angkat HP → WiFi sudah disconnect
- Reconnect → autentikasi ulang → 5–15 detik tanpa internet
- Terasa: "WiFi UNPAM sering putus sendiri"

**Solusi**: set `Idle-Timeout = 1800` (30 menit), `Session-Timeout = 28800` (8 jam).

#### D. DHCP Pool Sempit (terutama Pusat)
Meski pengguna WiFi hanya 1/6–1/10, pool /24 (254 alamat) bisa penuh
jika lease time panjang (≥ 24 jam dari data Tahap 4):
- Mahasiswa pagi pergi, IP tidak dilepas sampai besok
- Mahasiswa siang datang → pool sudah penuh dari sesi pagi
- Device baru tidak dapat IP → "connected, no internet"

Solusi: lease 4–8 jam, cukup untuk satu reguler, recycle antar sesi.

#### E. Fragmentasi SSID (Viktor: 11 varian)
Device tidak bisa roaming otomatis antar SSID berbeda.
Pindah dari Gdg A (`UNPAM VIKTOR`) ke halaman (`UNPAM MASJID`):
- Deauthentikasi dari SSID lama
- Re-autentikasi ke SSID baru (minta RADIUS lagi)
- 10–30 detik tanpa internet setiap perpindahan area

---

## 7. Arsitektur Jaringan Teridentifikasi

Dari fakta lapangan: satu username/password berlaku di 4 kampus berbeda →
ini bukan kebetulan, ini arsitektur enterprise yang canggih:

```
                    INTERNET
                        │
                   [ISP Tunggal]
                        │
              [Core Router / Firewall]
                        │
         ┌──────────────┼──────────────┐
         │              │              │
  [RADIUS Server]  [DNS/NTP]    [WAN ke 4 kampus]
  10.0.1.100       10.0.1.101    Serial links
  (AAA terpusat)
         │
  Autentikasi untuk:
  - WPA2-Enterprise (802.1X)
  - Tier Gold / Silver / Premium
  - Session-Timeout / Idle-Timeout
  - Berlaku di semua 4 kampus
```

**Alur autentikasi 802.1X:**
```
[Laptop] → associate ke AP
       → 802.1X EAP Request/Response
       → AP relay ke Router kampus
       → Router kirim RADIUS Access-Request ke 10.0.1.100
       → RADIUS validasi user + tier
       → RADIUS Access-Accept + atribut (timeout, VLAN, QoS)
       → AP buka akses internet sesuai tier
```

Ini setara "eduroam" skala intra-institusi. Desain core sudah modern;
masalahnya ada di RF layer (lapisan radio) yang tidak dikelola seragam.

---

## 8. Paradoks Viktor

**Pertanyaan besar**: Viktor punya 160 AP (terbanyak) tapi 46% RSSI kritis.
Serang punya 38 AP (tersedikit) tapi 92% sehat. Mengapa?

```
                  Viktor              Serang
BSSID unik AP:      160                38
RSSI rata-rata:   −73,5 dBm         −58,1 dBm
% sehat:            54%               92%
% kritis:           46%                5%
Varian SSID:         11                 1
Rogue AP:           209                75
```

**Jawaban**: paradoks ini bukan karena AP-nya jelek, tapi karena:

1. **160 AP tanpa WLC** = 160 AP otonom yang tidak koordinasi
   - Tiap AP pilih channel sendiri → co-channel antar AP kampus
   - Tidak ada load balancing → AP penuh sementara tetangga kosong
   - Tidak ada band steering → semua device numpuk di 2.4 GHz

2. **11 SSID berbeda** = terfragmentasi per unit/departemen
   - Setiap SSID punya BSS sendiri, tidak ada koordinasi handoff
   - Device tidak tahu harus pindah ke SSID mana saat signal lemah

3. **209 rogue AP** = noise floor naik, mengurangi RSSI efektif

Serang stabil bukan karena lebih pintar dikonfigurasi, tapi:
- Skala lebih kecil → lebih mudah dikelola konsisten
- 1 SSID enterprise → tidak ada fragmentasi
- Lebih sedikit rogue AP (relatif terhadap pengguna)

**Pelajaran**: simplisitas arsitektur + konsistensi konfigurasi
> lebih menentukan kualitas RF daripada jumlah AP yang dipasang.

---

## 9. Lingkaran Setan Rogue AP

```
┌─────────────────────────────────────────────────────────────┐
│                   LINGKARAN SETAN VIKTOR                     │
│                                                              │
│  Paket WiFi berbayar → sebagian mhs tidak subscribe          │
│           ↓                                                  │
│  Pakai data seluler → sebagian share hotspot HP              │
│           ↓                                                  │
│  209 SSID rogue → noise floor naik di 2.4 GHz & 5 GHz       │
│           ↓                                                  │
│  RSSI efektif AP kampus turun → throughput subscriber turun  │
│           ↓                                                  │
│  Subscriber merasa tidak sepadan → makin sedikit daftar      │
│           ↓                                                  │
│  Kembali ke atas (makin banyak hotspot)                      │
└─────────────────────────────────────────────────────────────┘
```

**Kalkulasi skala masalah (Viktor):**
- Mhs/sesi: ~25.000
- Subscriber WiFi: 2.500 – 4.166 (1/10 – 1/6)
- Yang tidak subscribe: **20.834 – 22.500 orang**
- Sebagian dari 20.000+ ini share hotspot → 209 SSID rogue
  (dan ini hanya yang terdeteksi WiFiman, bukan total)

**Implikasi**: solusi teknis (rogue AP detection/blocking) tidak akan
efektif tanpa solusi ekonomi (subsidi paket, paket Silver lebih murah
dan lebih cepat) agar rasio subscriber naik.

---

## 10. UNPAM Serang sebagai Benchmark

Serang berperan sebagai **natural control group** dalam studi ini:

| Aspek                    | Serang                      | Pelajaran                              |
|--------------------------|-----------------------------|----------------------------------------|
| Jumlah SSID              | 1 (`Kampus-Mahasiswa`)      | Maks 2 SSID per kampus cukup           |
| RSSI rata-rata           | −58,1 dBm (zona sehat)      | Penempatan AP yang tepat > banyak AP   |
| % RSSI sehat             | 92%                         | Benchmark yang bisa ditargetkan        |
| Tahap 5                  | 3 ulangan per lokasi        | Format terbaik, diadopsi kampus lain   |
| Risiko ke depan          | 14 AP di kanal 36 (5 GHz)   | Distribusi kanal sebelum user bertumbuh|

**Tanda bahaya Serang ke depan**: jika mahasiswa bertambah, 14 AP
di kanal 36 yang sama akan menjadi masalah co-channel serius.
Rekomendasi preventif: distribusikan ke 36 / 44 / 149 / 157 / 161.

---

## 11. Topologi Cisco Packet Tracer

File tersedia di folder `Topologi PKT/`.

### Perangkat yang Dibutuhkan

| Perangkat            | Tipe PKT         | Jumlah | Fungsi                      |
|----------------------|------------------|--------|-----------------------------|
| Cloud-PT             | Cloud-PT         | 1      | Simulasi Internet           |
| ISP-Router           | Router 2911      | 1      | Uplink ISP                  |
| Core-Router-UNPAM    | Router 4321/PT-AC| 1      | Hub sentral, QoS, NAT       |
| RADIUS-Server-1 & 2  | Server-PT        | 2      | AAA primary + backup        |
| DNS/NTP-Server       | Server-PT        | 1      | Layanan jaringan            |
| Router kampus (×4)   | Router 2911      | 4      | Gateway per kampus          |
| Dist-Switch Viktor   | Switch 3650      | 1      | Multi-VLAN distribution     |
| Access Switch (×6)   | Switch 2960-24TT | 6      | Access layer                |
| Access Point (×4+)   | WAP (PT)         | 4+     | SSID Kampus-Mahasiswa       |
| Laptop end-user      | Laptop-PT+WPC300N| 4+     | Simulasi mahasiswa/dosen    |

### IP Addressing Ringkas

| Segmen              | Subnet              | Keterangan                 |
|---------------------|---------------------|----------------------------|
| WAN ISP ↔ Core      | 203.0.113.0/30      | Uplink ke internet         |
| Core ↔ Pusat        | 10.10.1.0/30        | Serial WAN link            |
| Core ↔ Witana       | 10.10.2.0/30        | Serial WAN link            |
| Core ↔ Viktor       | 10.10.3.0/30        | Serial WAN link            |
| Core ↔ Serang       | 10.10.4.0/30        | Serial WAN link            |
| Server Farm         | 10.0.1.0/24         | RADIUS, DNS, NTP           |
| LAN Pusat           | 192.168.1.0/24      | Mahasiswa + dosen          |
| LAN Witana          | 192.168.2.0/24      | Mahasiswa + dosen          |
| LAN Viktor (VLAN 10)| 192.168.10.0/22     | Mahasiswa Gdg A            |
| LAN Viktor (VLAN 20)| 192.168.20.0/22     | Mahasiswa Gdg B            |
| LAN Viktor (VLAN 30)| 192.168.30.0/22     | Mahasiswa Gdg C            |
| LAN Viktor (VLAN 40)| 192.168.40.0/23     | Dosen Viktor               |
| LAN Serang          | 192.168.4.0/24      | Mahasiswa + dosen          |

### Akun RADIUS (simulasi PKT)
- `mahasiswa01` / `unpam2024` → Gold, berlaku di semua kampus
- `dosen01` / `dosen@unpam` → Premium, berlaku di semua kampus
- Shared Secret: `unpam@radius2024`

### Demo yang Bisa Ditunjukkan Saat Presentasi
1. **Ping lintas kampus** (Pusat → Serang) → tunjukkan 1 infrastruktur terhubung
2. **Login sama di AP berbeda** → demonstrasi RADIUS terpusat
3. **Simulasi pool DHCP penuh** (set /29, 7 laptop) → ilustrasi DHCP exhaustion
4. **Putus WAN Core ↔ Pusat** → DHCP lokal masih jalan (router masih OK)
5. **Beda channel AP** (channel 2 vs channel 1) → ilustrasi rekomendasi

---

## 12. Topik Presentasi & Argumen Utama

### Topik yang Direkomendasikan
**"Infrastruktur Inti vs Implementasi RF:
Faktor-Faktor Penyebab Lag dan Disconnect Wi-Fi di 4 Kampus UNPAM"**

### Alur Argumen

```
1. PEMBUKA — Hipotesis awam yang salah
   "Lebih banyak AP = Wi-Fi lebih baik"
   Data Viktor: 160 AP, 46% RSSI kritis
   Data Serang: 38 AP, 5% kritis, RSSI rata-rata −58 dBm

2. TUNJUKKAN INFRASTRUKTUR INTI YANG CANGGIH
   1 ISP → Central RADIUS → 1 login berlaku 4 kampus
   WPA2-Enterprise, tier QoS Gold/Silver/Premium
   Ini bukan jaringan asal-asalan; core-nya modern

3. IDENTIFIKASI GAP: CORE BAGUS, RF TIDAK TERSTANDAR
   Per kampus: channel planning, penempatan AP, jumlah SSID
   Viktor: 11 SSID, tanpa WLC, 209 rogue AP
   Pusat: 26 AP untuk ribuan user, 55% kanal non-standar
   Serang: 1 SSID, kanal bersih → performa terbaik

4. PENYEBAB SPESIFIK LAG/DISCONNECT (5 lapis)
   Layer 1: RSSI kritis → rate fallback → throughput drop
   Layer 2: Co-channel → CSMA backoff → lag
   Layer 3: DHCP exhaustion → "connected, no internet"
   Layer 4-7: RADIUS idle-timeout → disconnect saat idle
   Kebijakan: Silver 2 Mbps terlalu sempit untuk TI/DKV

5. LINGKARAN SETAN
   Paket berbayar → tidak subscribe → hotspot → rogue AP
   → interferensi → WiFi makin buruk → makin tidak subscribe

6. BENCHMARK: SERANG SEBAGAI CONTROL GROUP
   Bukan "Serang lebih pintar" — tapi kondisi yang berbeda
   Pelajaran: simplisitas + konsistensi lebih menentukan

7. REKOMENDASI TERSTRUKTUR
   Tidak menyalahkan siapapun — ini adalah gap yang bisa diperbaiki
```

### Narasi Penutup yang Disarankan
> "Infrastruktur inti Wi-Fi UNPAM sudah dirancang dengan baik —
> autentikasi terpusat, QoS bertingkat, satu identitas lintas kampus.
> Gap ada di lapisan RF: manajemen kanal yang tidak terstandar,
> SSID yang terfragmentasi, dan AP yang bekerja sendiri-sendiri tanpa
> koordinasi sentral. Solusinya bukan menambah AP, tapi mengoptimalkan
> yang sudah ada melalui WLC, channel planning, dan kebijakan paket
> yang mengurangi insentif untuk membuat hotspot pribadi."

---

## 13. Rekomendasi Teknis per Kampus

### UNPAM Pusat — Prioritas: KAPASITAS + KANAL
| No | Rekomendasi | Urgensi |
|----|-------------|---------|
| 1 | Tambah AP: dari 26 menjadi minimal 60–80 AP | TINGGI |
| 2 | Paksa kanal {1, 6, 11} saja di 2.4 GHz — blokir kanal 2/5/9 | TINGGI |
| 3 | Konsolidasi SSID ke 1–2 nama konsisten (case-sensitive!) | SEDANG |
| 4 | Perbesar DHCP pool, set lease 8 jam | SEDANG |
| 5 | Lengkapi data Tahap 1 dan Tahap 3 untuk audit penempatan | INFO |

### UNPAM Witana — Prioritas: COVERAGE + SSID
| No | Rekomendasi | Urgensi |
|----|-------------|---------|
| 1 | Pindahkan Speedtest ke area RSSI kritis (Gdg A–E, bukan hanya Teknik) | TINGGI |
| 2 | Konfirmasi 2.4 GHz: apakah AP dual-band? Aktifkan jika tidak | SEDANG |
| 3 | Ekspor heatmap `.wfplan` → identifikasi blind spot per lantai | SEDANG |
| 4 | Tambah inventaris Tahap 1 untuk Gdg A–D | INFO |

### UNPAM Viktor — Prioritas: RF GOVERNANCE + SSID + TIER
| No | Rekomendasi | Urgensi |
|----|-------------|---------|
| 1 | Pasang WLC (Cisco WLC 3504 atau setara) untuk koordinasi kanal | TINGGI |
| 2 | Konsolidasi 11 SSID → maks 2: `Kampus-Mahasiswa` + 1 publik | TINGGI |
| 3 | Aktifkan Rogue AP Detection di WLC | SEDANG |
| 4 | Buat SSID/VLAN lab khusus (20–50 Mbps) untuk TI/SI/DKV | SEDANG |
| 5 | Aktifkan 802.11r Fast BSS Transition untuk roaming mulus | SEDANG |
| 6 | Perpanjang RADIUS Idle-Timeout ke 1800 detik | SEDANG |
| 7 | Multi-VLAN per gedung, DHCP lease 4 jam | SEDANG |
| 8 | Pertimbangkan subsidi/penurunan harga Silver agar lebih banyak subscribe | KEBIJAKAN |

### UNPAM Serang — Prioritas: PENCEGAHAN PERTUMBUHAN
| No | Rekomendasi | Urgensi |
|----|-------------|---------|
| 1 | Distribusikan 14 AP dari kanal 36 ke 36/44/149/157/161 | RENDAH (preventif) |
| 2 | Lengkapi Tahap 4 (DHCP/roaming) yang hilang | INFO |
| 3 | Tambahkan pembedaan sepi/ramai pada nama file Tahap 5 | INFO |
| 4 | Jadikan standar metodologi 3 ulangan Serang untuk kampus lain | BEST PRACTICE |

### Rekomendasi Global
| No | Rekomendasi | Berlaku untuk |
|----|-------------|---------------|
| 1 | RADIUS Idle-Timeout: set ke 1800 detik (dari kemungkinan 300) | Semua kampus |
| 2 | DHCP lease: 4–8 jam (bukan 24 jam) | Semua kampus |
| 3 | Paket Silver 2 Mbps: pertimbangkan naik ke 5 Mbps agar setara Gold lama | Kebijakan UNPAM |
| 4 | Monitor rogue AP bulanan dengan WiFiman scan terjadwal | Semua kampus |
| 5 | Ekspor semua heatmap `.wfplan` ke PNG sebelum presentasi | Viktor, Witana, Serang |

---

## 14. Revisi & Koreksi Penting

Daftar hal yang dikoreksi selama diskusi — penting agar tidak salah saji:

### Koreksi 1: Data 2.4 GHz Witana & Viktor
**Klaim awal**: "Witana mayoritas 5 GHz saja; Viktor hanya 5 GHz."
**Fakta setelah cek Excel**: Data 2.4 GHz **ada** di file xlsx.
Frekuensi 2412–2462 MHz ditemukan di Witana (Lantai 1 & 2) dan Viktor
(Data mentah, Gedung B). Nilai kolom Band corrupt karena Excel salah
baca "2.4" sebagai serial tanggal.

### Koreksi 2: Skala Pengguna Aktif
**Klaim awal**: 25.000 mahasiswa Viktor = 22.500 device aktif → 141 user/AP → OVERLOAD.
**Fakta setelah ralat**: Hanya 1/6–1/10 yang berlangganan WiFi kampus.
→ 2.500–4.166 pengguna WiFi → **16–27 user/AP → IDEAL**.
Viktor bukan masalah kapasitas; masalahnya adalah RF governance dan tier ekonomi.

### Koreksi 3: Pusat Lebih Parah dari Viktor
Setelah kalkulasi ulang, **Pusat adalah kampus paling kritis** dalam hal
kapasitas (80–135 user/AP dengan 26 AP) — bukan Viktor.
Viktor punya infrastruktur AP cukup tapi tidak dikelola dengan baik.
Pusat kekurangan AP secara absolut.

### Koreksi 4: Framing "Menyinggung Teknisi"
Framing "Siapa yang Merusak Wi-Fi?" → terlalu menuduh.
Framing lebih tepat: "Core dirancang baik, gap ada di RF layer" →
menghormati desain inti yang sudah canggih, sambil tetap memberi
kontribusi analisis yang konstruktif.

---

## 15. Catatan Data yang Masih Rumpang

Hal-hal yang perlu dilengkapi sebelum presentasi final:

| Item | Kampus | Status | Cara Mendapatkan |
|------|--------|--------|-----------------|
| Inventaris AP Tahap 1 | Pusat, Witana, Serang | Kosong | Survei ulang lapangan |
| Heatmap PNG | Viktor, Witana, Serang | `.wfplan` ada, belum ekspor | Buka NetSpot → Export PNG |
| Heatmap | Pusat | Tidak ada sama sekali | Survei ulang NetSpot |
| Tahap 4 (DHCP/roaming) | Serang | Hilang total | Uji CMD ulang |
| Tahap 4 angka | Pusat, Witana, Viktor | Ada di gambar, belum diekstrak | Buka docx, catat angka |
| Speedtest di area kritis | Witana | Hanya di Gdg Teknik | Uji di Gdg A–E |
| Pembedaan sepi/ramai | Serang | Tidak ada di nama file | Konfirmasi ke surveyor |
| Nilai Band 2.4 GHz | Witana, Viktor | Corrupt di Excel | Bersihkan kolom, mapping frekuensi |

---

## 16. Topologi Cisco — Pembahasan Lengkap

File konfigurasi lengkap tersedia di `Topologi PKT/configs/`.
Panduan build di `Topologi PKT/README_CARA_BUILD_PKT_v2.md`.

---

### 16.1 Gambaran Umum Arsitektur

Topologi ini merepresentasikan infrastruktur UNPAM secara konseptual:
satu ISP, satu core terpusat, empat kampus terhubung via WAN, dengan
RADIUS sentral yang mengautentikasi seluruh pengguna Wi-Fi di keempat
kampus sekaligus.

```
                        ┌─────────────────┐
                        │    INTERNET     │
                        │   (Cloud-PT)    │
                        └────────┬────────┘
                                 │ Gi0/0
                        ┌────────┴────────┐
                        │   ISP-Router    │
                        │  Cisco 2911     │
                        │ 203.0.113.1/30  │
                        └────────┬────────┘
                                 │ 203.0.113.2/30 Gi0/0
                   ┌─────────────┴──────────────────────┐
                   │        Core-Router-UNPAM            │
                   │          Cisco 4321                 │
                   │  OSPF | NAT/PAT | QoS | AAA        │
                   │  Gi0/1 → 10.0.1.1/24 (Server Farm) │
                   └──┬──────┬──────┬──────┬────────────┘
                 Se0/3/0  Se0/3/1  Se0/2/0  Se0/2/1
                      │      │      │      │
          ┌───────────┘      │      │      └──────────────┐
          │        ┌─────────┘      └────────┐            │
          │        │                         │            │
   10.10.1.0/30  10.10.2.0/30         10.10.3.0/30  10.10.4.0/30
          │        │                         │            │
   ┌──────┴──┐ ┌───┴─────┐          ┌────────┴──┐  ┌─────┴─────┐
   │Router-  │ │Router-  │          │Router-    │  │Router-    │
   │Pusat    │ │Witana   │          │Viktor     │  │Serang     │
   │2911     │ │2911     │          │2911       │  │2911       │
   │.1.2/30  │ │.2.2/30  │          │.3.2/30    │  │.4.2/30   │
   └────┬────┘ └────┬────┘          └─────┬─────┘  └─────┬─────┘
        │           │                     │               │
   [Sw-Pusat]  [Sw-Witana]        [Dist-Sw-Viktor]  [Sw-Serang]
   2960-24TT   2960-24TT          3650 L3 Switch    2960-24TT
   192.168.1.x 192.168.2.x        Multi-VLAN        192.168.4.x
        │           │             ┌───┼───┐               │
      [AP]        [AP]           [A] [B] [C]            [AP]
      [Laptop]    [Laptop]       [AP][AP][AP]            [Laptop]

   Server Farm (10.0.1.0/24):
   ┌──────────────────────────────────────┐
   │  RADIUS-Server-1   10.0.1.100        │
   │  RADIUS-Server-2   10.0.1.101        │
   │  DNS/NTP-Server    10.0.1.102        │
   │  WLC-Central       10.0.1.103 (*)    │
   └──────────────────────────────────────┘
   (*) WLC tidak ada di PKT — representasi konseptual via Server-PT
```

---

### 16.2 Perangkat & Justifikasi Pemilihan

#### Core-Router-UNPAM — Cisco 4321 (atau Router-PT-AC di PKT)
Dipilih karena kebutuhan core router kampus besar:
- **4 interface serial** untuk 4 WAN link ke kampus
- Mendukung modul **NIM-2T** (Serial WAN ke kampus-kampus)
- Kapasitas throughput cukup untuk agregasi traffic 4 kampus
- Mendukung **AAA, OSPF, NAT overload, QoS policy-map** sekaligus

Konfigurasi utama yang diterapkan:
```
aaa new-model
aaa authentication dot1x default group radius
radius-server host 10.0.1.100 key unpam@radius2024
radius-server host 10.0.1.101 key unpam@radius2024   ← redundan
router ospf 1
 router-id 1.1.1.1
 network 10.10.x.0 area 0  (semua WAN link)
 network 192.168.x.0 area 0 (redistribute dari kampus)
 default-information originate  ← sebarkan default route ke kampus
ip route 0.0.0.0 0.0.0.0 203.0.113.1  ← default ke ISP
ip nat inside source list NAT_TRAFFIC interface Gi0/0 overload
```

#### Router Kampus (×4) — Cisco 2911
Satu per kampus, fungsi:
- Gateway LAN kampus (Gi0/0 → LAN)
- Terminasi WAN serial (Se0/3/0 → Core)
- DHCP Server lokal (fallback jika WAN putus)
- NAT/PAT lokal (ip nat inside/outside)
- OSPF neighbor dengan Core

**Perbedaan konfigurasi antar kampus:**

| Kampus  | DHCP Lease | Pool Size | Catatan                        |
|---------|-----------|-----------|--------------------------------|
| Viktor  | 4 jam     | /22 × 4 VLAN | Multi-VLAN, router-on-a-stick |
| Pusat   | 8 jam     | /24       | Single subnet, harus diperbesar |
| Witana  | 8 jam     | /24       | Single subnet                  |
| Serang  | 8 jam     | /24       | Single subnet, skala kecil     |

Viktor dikonfigurasi berbeda karena memerlukan **sub-interface dot1Q**
untuk router-on-a-stick (multi-VLAN):
```
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.252.0
 ip helper-address 10.0.1.100   ← relay DHCP ke RADIUS/DHCP server
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.252.0
 ip helper-address 10.0.1.100
... dst per VLAN
```

#### Distribution Switch Viktor — Cisco 3650 (Multilayer Switch)
Diperlukan karena Viktor satu-satunya kampus yang membutuhkan multi-VLAN
routing di layer distribusi:

```
! VLAN yang dikonfigurasi:
vlan 10  → Mahasiswa Gedung A  (192.168.10.0/22, 1022 host)
vlan 20  → Mahasiswa Gedung B  (192.168.20.0/22, 1022 host)
vlan 30  → Mahasiswa Gedung C  (192.168.30.0/22, 1022 host)
vlan 40  → Dosen Viktor        (192.168.40.0/23,  510 host)
vlan 50  → Management AP/SW    (10.3.0.0/24,      254 host)

! Uplink ke Router (trunk semua VLAN):
interface Gi1/0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50

! Downlink ke Access Switch per gedung (trunk selektif):
interface Gi1/0/2
 description TO-ACCESS-SWITCH-GDGA
 switchport mode trunk
 switchport trunk allowed vlan 10,50

ip routing  ← aktifkan inter-VLAN routing di L3 switch
```

#### Access Switch — Cisco 2960-24TT
Switch layer 2 di tiap gedung/kampus. Fungsi utama:
- Uplink ke router/dist-switch via trunk (mode trunk, vlan allowed)
- Downlink ke AP (mode access, assign ke VLAN yang sesuai)
- Downlink ke laptop kabel (mode access)

```
! Port ke AP (mode access, masuk ke VLAN mahasiswa):
interface FastEthernet0/2
 description TO-AP-GDGA
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast   ← cepat up, tidak tunggu STP

! Port ke laptop/PC dosen:
interface FastEthernet0/3
 description TO-LAPTOP-DOSEN
 switchport mode access
 switchport access vlan 40
```

#### RADIUS Server (×2) — Server-PT
Dua server untuk high availability — primary + backup.
Dikonfigurasi via GUI PKT: Services → AAA.

Entri penting di RADIUS:
```
Network Configuration (NAS clients):
  Core-Router    10.0.1.1    key: unpam@radius2024
  Router-Pusat   10.10.1.2   key: unpam@radius2024
  Router-Witana  10.10.2.2   key: unpam@radius2024
  Router-Viktor  10.10.3.2   key: unpam@radius2024
  Router-Serang  10.10.4.2   key: unpam@radius2024

User Setup:
  mahasiswa01 / unpam2024    → Gold tier
  mahasiswa02 / unpam2024    → Gold tier
  dosen01     / dosen@unpam  → Premium tier
  dosen02     / dosen@unpam  → Premium tier
```

Atribut RADIUS yang kritis untuk perilaku koneksi:
```
Session-Timeout  (atribut 27): 28800   ← 8 jam (satu reguler penuh)
Idle-Timeout     (atribut 28): 1800    ← 30 menit idle baru disconnect
Acct-Interval    (atribut 85): 300     ← laporan accounting tiap 5 menit
```
Jika Idle-Timeout diset terlalu kecil (mis. 300 detik = 5 menit),
mahasiswa yang diam sebentar langsung disconnect — ini salah satu
penyebab utama keluhan "WiFi sering putus sendiri."

#### Access Point — Wireless Access Point (WAP) di PKT
Konfigurasi AP di PKT dilakukan via GUI: Config → Interface Wireless0.

| AP         | SSID               | Channel | Security       | RADIUS IP   |
|------------|--------------------|---------|----------------|-------------|
| AP-Pusat   | Kampus-Mahasiswa   | 1       | WPA2-Enterprise| 10.0.1.100  |
| AP-Witana  | Kampus-Mahasiswa   | 6       | WPA2-Enterprise| 10.0.1.100  |
| AP-Viktor-A| Kampus-Mahasiswa   | 1       | WPA2-Enterprise| 10.0.1.100  |
| AP-Viktor-B| Kampus-Mahasiswa   | 6       | WPA2-Enterprise| 10.0.1.100  |
| AP-Viktor-C| Kampus-Mahasiswa   | 11      | WPA2-Enterprise| 10.0.1.100  |
| AP-Serang  | Kampus-Mahasiswa   | 1       | WPA2-Enterprise| 10.0.1.100  |

Pemilihan channel 1/6/11 di PKT bukan hanya formalitas — ini
merepresentasikan rekomendasi nyata dari temuan survei Pusat (55% AP
pakai kanal non-standar). Di PKT bisa dibuat skenario perbandingan:
set AP-Viktor-B ke channel 1 (sama dengan A) → ilustrasi co-channel.

---

### 16.3 Protokol yang Digunakan & Alasan

#### OSPF (Open Shortest Path First)
Dipilih sebagai routing protocol antar router karena:
- **Dynamic routing**: jika satu WAN link putus, OSPF recalculate path
- **Scalable**: mudah ditambah kampus baru tanpa rekonfigurasi seluruh jaringan
- **Link-state**: konvergensi lebih cepat dibanding RIP untuk jaringan multi-site

Semua router dalam satu OSPF Area 0 (single area):
```
router ospf 1
 router-id 1.1.1.X   ← unik per router
 network <subnet> area 0
```

Default route dari Core (`default-information originate`) disebarkan
ke semua router kampus → kampus tidak perlu tahu jalur ke internet,
cukup tahu bahwa default route mengarah ke Core.

#### NAT Overload (PAT — Port Address Translation)
Setiap router kampus menerapkan NAT overload di interface WAN:
- Alasan: IP private LAN kampus (192.168.x.x) tidak bisa routing di internet
- NAT translate banyak IP private → 1 IP public (IP interface WAN)
- Menggunakan port number untuk membedakan sesi tiap device

```
ip nat inside source list NAT_LAN interface Serial0/3/0 overload
! "overload" = PAT, bukan 1-to-1 NAT
```

Efek yang perlu dipahami: **NAT adalah stateful** — tabel NAT di router
kampus harus mempertahankan entri selama sesi aktif. Jika router reboot
atau NAT table overflow → semua sesi TCP aktif terputus. Ini salah satu
penyebab disconnect massal yang jarang disadari.

#### 802.1X / EAP (Extensible Authentication Protocol)
Protokol autentikasi Wi-Fi enterprise yang dipakai UNPAM (WPA2-Enterprise).
Alur lengkap di topologi:

```
Tahap 1 — Association
  Laptop → beacon scan → temukan SSID "Kampus-Mahasiswa"
  Laptop → AP: Association Request
  AP → Laptop: Association Response (belum punya IP, belum bisa internet)

Tahap 2 — EAP Negotiation
  AP → Laptop: EAP-Request/Identity
  Laptop → AP: EAP-Response (username: mahasiswa01)
  AP → Router kampus: RADIUS Access-Request
        (berisi: username, password-hash, NAS-IP=router IP, NAS-Port)

Tahap 3 — RADIUS Challenge/Response
  Router → RADIUS Server (10.0.1.100):
        RADIUS Access-Request {User-Name, User-Password (hashed), NAS-IP}
  RADIUS → Router:
        RADIUS Access-Accept {
          Session-Timeout: 28800,
          Idle-Timeout: 1800,
          Filter-Id: "Gold",   ← menentukan tier QoS
          Tunnel-Type: VLAN,   ← (opsional) assign VLAN berdasarkan user
        }

Tahap 4 — DHCP
  Laptop → Router: DHCP Discover (broadcast)
  Router → Laptop: DHCP Offer (192.168.x.x, GW, DNS)
  Laptop: DHCP Request → ACK
  Laptop: punya IP → bisa akses internet sesuai tier

Total waktu Tahap 1-4: 2–8 detik dalam kondisi normal
Jika RADIUS lambat (antrian penuh jam 07:00): bisa 15–60 detik
```

#### QoS — Policy-Map (MQC — Modular QoS CLI)
Diterapkan di Core Router pada interface WAN keluar:

```
class-map match-any DOSEN-PREMIUM
 match access-group name DOSEN-ACL    ← cocokkan berdasarkan ACL IP

class-map match-any MHS-GOLD
 match access-group name MHS-ACL

policy-map UNPAM-QOS
 class DOSEN-PREMIUM
  bandwidth percent 30               ← 30% bandwidth dijamin untuk dosen
  priority                           ← low-latency queue (LLQ)
 class MHS-GOLD
  bandwidth percent 50               ← 50% untuk mahasiswa
  fair-queue                         ← dibagi rata antar mahasiswa
 class class-default
  fair-queue                         ← sisa untuk traffic lain

interface Serial0/3/0
 service-policy output UNPAM-QOS     ← terapkan saat keluar ke kampus
```

Ini yang mengimplementasikan perbedaan Gold/Silver/Premium di level
jaringan. Tanpa QoS policy ini, semua user mendapat bandwidth yang sama
dan tier tidak bermakna secara teknis.

#### DHCP dengan ip helper-address
Pada jaringan enterprise dengan banyak VLAN, DHCP broadcast tidak bisa
melewati router secara default. `ip helper-address` mengatasi ini:

```
interface GigabitEthernet0/0.10
 ip helper-address 10.0.1.100
```

Artinya: DHCP Discover yang datang dari VLAN 10 akan di-relay (unicast)
ke 10.0.1.100 (RADIUS/DHCP Server). Server menjawab, router forward
kembali ke client. Tanpa ini, mahasiswa di VLAN 10 tidak pernah dapat IP.

---

### 16.4 Topologi Viktor Detail — Multi-VLAN & Router-on-a-Stick

Viktor adalah satu-satunya kampus dengan desain lebih kompleks karena
skala dan kebutuhan segmentasi per gedung:

```
Router-Viktor (2911)
│ Gi0/0 → trunk ke Dist-Switch (semua VLAN)
│
│  Sub-interfaces:
│  Gi0/0.10 → 192.168.10.1/22 (VLAN 10 — Gdg A Mahasiswa)
│  Gi0/0.20 → 192.168.20.1/22 (VLAN 20 — Gdg B Mahasiswa)
│  Gi0/0.30 → 192.168.30.1/22 (VLAN 30 — Gdg C Mahasiswa)
│  Gi0/0.40 → 192.168.40.1/23 (VLAN 40 — Dosen)
│  Gi0/0.50 → 10.3.0.1/24     (VLAN 50 — Management)
│
Dist-Switch-Viktor (3650 L3)
├── Gi1/0/1 → Router (trunk, semua VLAN)
├── Gi1/0/2 → Acc-Switch-GdgA (trunk, VLAN 10,50)
├── Gi1/0/3 → Acc-Switch-GdgB (trunk, VLAN 20,50)
└── Gi1/0/4 → Acc-Switch-GdgC (trunk, VLAN 30,40,50)

Acc-Switch-GdgA (2960)          Acc-Switch-GdgB (2960)
├── Fa0/1 trunk ke Dist          ├── Fa0/1 trunk ke Dist
├── Fa0/2 access VLAN10 → AP-A   ├── Fa0/2 access VLAN20 → AP-B
├── Fa0/3 access VLAN10 → Laptop ├── Fa0/3 access VLAN20 → Laptop
└── Fa0/24 access VLAN50 → MGMT └── ...

AP-A (channel 1, SSID Kampus-Mahasiswa)
AP-B (channel 6, SSID Kampus-Mahasiswa)
AP-C (channel 11, SSID Kampus-Mahasiswa)
→ Semua AP SSID sama tapi VLAN berbeda per gedung
→ Ini yang memungkinkan roaming intra-kampus tanpa ganti SSID
```

**Mengapa ini penting**: dengan multi-VLAN per gedung, mahasiswa Gdg A dan
Gdg B punya subnet terpisah → broadcast domain lebih kecil → lebih efisien
→ saat mahasiswa Gdg A banjir DHCP, tidak mempengaruhi Gdg B.

---

### 16.5 Perbandingan Konfigurasi Kampus di PKT

| Aspek                    | Pusat       | Witana      | Viktor            | Serang      |
|--------------------------|-------------|-------------|-------------------|-------------|
| Jenis switch             | 2960 (L2)   | 2960 (L2)   | 3650 (L3) + 2960  | 2960 (L2)   |
| Jumlah VLAN aktif        | 1           | 1           | 5                 | 1           |
| Sub-interface router     | Tidak       | Tidak       | Ya (dot1Q × 5)    | Tidak       |
| DHCP lease               | 8 jam       | 8 jam       | 4 jam             | 8 jam       |
| Jumlah AP di PKT         | 1           | 1           | 3 (A/B/C)         | 1           |
| Channel AP               | 1           | 6           | 1 / 6 / 11        | 1           |
| SSID AP                  | Kampus-Mhs  | Kampus-Mhs  | Kampus-Mhs        | Kampus-Mhs  |
| RADIUS pointer           | 10.0.1.100  | 10.0.1.100  | 10.0.1.100        | 10.0.1.100  |
| QoS policy               | Di core     | Di core     | Di core + lokal   | Di core     |

---

### 16.6 Skenario Demo Presentasi

#### Demo 1 — Autentikasi Terpusat Lintas Kampus
```
Langkah:
1. Laptop-Pusat: connect ke AP-Pusat, login mahasiswa01/unpam2024
2. Ping 8.8.8.8 → berhasil (lewat Core → ISP → Cloud)
3. Pindahkan Laptop ke jaringan Serang (ganti SSID ke AP-Serang)
4. Login mahasiswa01/unpam2024 yang sama → berhasil
5. Ping ke Laptop-Pusat (192.168.1.x dari 192.168.4.x) → berhasil via OSPF

Pesan ke audiens:
"Satu identitas, empat kampus — ini yang membuat RADIUS terpusat
berbeda dari AP biasa dengan password bersama."
```

#### Demo 2 — Efek Co-Channel Interference (Simulasi)
```
Langkah:
1. AP-Viktor-A: channel 1, AP-Viktor-B: ubah ke channel 1 (sama!)
2. Hubungkan 2 laptop ke AP berbeda (keduanya channel 1)
3. Lakukan ping flood dari kedua laptop ke 8.8.8.8 bersamaan
4. Catat packet loss / response time
5. Ubah AP-Viktor-B kembali ke channel 6
6. Ulangi ping flood → bandingkan

Pesan ke audiens:
"Di UNPAM Pusat, 55% AP pakai kanal di luar 1/6/11 — efeknya
mirip ini: semua AP saling ganggu, throughput turun meski sinyal kuat."
```

#### Demo 3 — DHCP Pool Exhaustion
```
Langkah:
1. Set DHCP pool Router-Pusat ke range sangat kecil:
   ip dhcp pool TEST
    network 192.168.1.0 255.255.255.0
    default-router 192.168.1.1
   ip dhcp excluded-address 192.168.1.1 192.168.1.249
   (hanya .250 – .254 = 5 alamat tersedia)
2. Tambahkan 6 laptop ke jaringan Pusat → laptop ke-6 gagal dapat IP
3. Laptop ke-6: "Connected" ke AP tapi tidak bisa ping gateway
4. Tunjukkan: "sinyal penuh, no internet"

Pesan ke audiens:
"Ini yang terjadi jika DHCP pool habis. Pool /24 hanya 254 alamat —
cukup untuk Serang, tidak cukup untuk Pusat saat jam sibuk."
```

#### Demo 4 — WAN Failure & Resiliensi DHCP Lokal
```
Langkah:
1. Pastikan Laptop-Pusat sudah punya IP dan bisa internet
2. Hapus/putuskan kabel WAN Serial Core ↔ Pusat
3. Laptop-Pusat: ping 8.8.8.8 → gagal (internet mati)
4. Laptop-Pusat: ping 192.168.1.1 (gateway) → masih OK
5. Laptop-Pusat: ping laptop lain di LAN Pusat → masih OK

Pesan ke audiens:
"WAN ke Core putus = internet mati, tapi LAN lokal tetap hidup.
Ini desain yang baik: DHCP lokal sebagai fallback. Single point
of failure hanya di WAN link, bukan di seluruh campus network."
```

#### Demo 5 — Multi-Tier QoS (Gold vs Premium)
```
Langkah:
1. Laptop-Mahasiswa (Gold): connect ke AP-Viktor
2. Laptop-Dosen (Premium): connect ke AP-Viktor
3. Gunakan iperf atau repeated ping untuk load test
4. Tunjukkan bahwa di policy-map, Premium mendapat LLQ (priority queue)
   sementara Gold mendapat fair-queue

Pesan ke audiens:
"Perbedaan Gold/Silver/Premium bukan hanya di billing — tapi
diimplementasikan langsung di QoS policy router dengan class-map
dan policy-map. Dosen mendapat low-latency queue, mahasiswa fair-queue."
```

---

### 16.7 Keterbatasan Simulasi PKT vs Dunia Nyata

| Aspek                   | Di Packet Tracer             | Di Dunia Nyata UNPAM        |
|-------------------------|------------------------------|-----------------------------|
| Jumlah AP               | 4–7 AP (representatif)       | 160 AP di Viktor saja       |
| WLC                     | Tidak ada (Server-PT label)  | Harus ada: Cisco WLC 3504   |
| Rogue AP                | Tidak bisa disimulasikan     | 209 SSID asing di Viktor    |
| Co-channel interference | Hanya lewat demo channel sama| Terjadi di RF nyata         |
| RSSI / coverage         | Tidak ada simulasi sinyal RF | Diukur dengan WiFiman/NetSpot|
| RADIUS atribut lengkap  | Terbatas (GUI basic)         | Full RFC 2865 attributes    |
| 802.11r Fast Roaming    | Tidak disupport PKT          | Butuh WLC untuk aktifkan    |
| VLAN per lantai         | Disimulasikan (Viktor)       | Idealnya lebih granular lagi|
| Skala pengguna          | 2–5 laptop                   | 2.500–4.000 device aktif    |

PKT adalah alat ilustrasi — cukup untuk menunjukkan prinsip arsitektur,
alur autentikasi, dan konsep QoS. Untuk perancangan nyata, dibutuhkan
Cisco DNA Center / WLC / RADIUS server berbasis FreeRADIUS atau Cisco ISE.

---

### 16.8 Rekomendasi Arsitektur Target (dari Topologi PKT ke Produksi)

```
KONDISI SAAT INI (asumsi dari data survei):
  Autonomous AP → tidak ada WLC → tidak ada koordinasi kanal
  Mungkin single RADIUS server → bottleneck saat jam masuk
  DHCP /24 tunggal per kampus → pool terbatas
  Idle-Timeout kemungkinan pendek (300s) → disconnect sering
  Viktor: 11 SSID → fragmentasi, roaming gagal

TARGET ARSITEKTUR PRODUKSI:
  WLC per kampus (Cisco 3504/5520) atau WLC terpusat di Core
    → RRM: auto channel + auto power per AP
    → CleanAir: deteksi interference real-time
    → Rogue AP detection + containment
    → 802.11r Fast BSS Transition (roaming <50ms)
    → Band steering (dorong device ke 5 GHz)
    → Client load balancing antar AP

  RADIUS HA: 2 server (primary + secondary), NPS atau FreeRADIUS
    → Session-Timeout: 28800 (8 jam)
    → Idle-Timeout: 1800 (30 menit)
    → Atribut VLAN assignment per tier

  Multi-VLAN semua kampus (bukan hanya Viktor):
    → /22 per zona/gedung → 1022 host per VLAN
    → DHCP lease 4 jam
    → Broadcast domain kecil = lebih efisien

  Maks 2 SSID per kampus:
    → Kampus-Mahasiswa (WPA2-Enterprise, semua kampus)
    → UNPAM-Guest (WPA2 PSK, terbatas bandwidth, tanpa akses LAN)
    → Hapus semua SSID departemen/unit (terutama Viktor)
```

---

---

## 17. Alur Presentasi & Pembagian Presenter

### Pendekatan: Tematik + Selipan Metodologi Per Tahap (Opsi A)

Setiap blok tahap dibuka dengan **1–2 slide metodologi** sebelum masuk ke
temuan. Setelah semua tahap selesai, presenter tematik menyambung dengan
sintesis lintas kampus. Pembuka dan penutup bisa dipegang oleh satu orang
terpisah atau dibagi ke presenter tematik.

### Peta Presenter → Slide

| Presenter | Bagian              | Slide | Konten Utama                                      |
|-----------|---------------------|-------|---------------------------------------------------|
| **P7**    | Pembuka             | 1–4   | Cover, hook, daftar isi, overview 5 tahap         |
| **P1**    | Tahap 1 — Mapping   | 5–6   | Metodologi Tahap 1 + inventaris AP per kampus     |
| **P2**    | Tahap 2 — Scan      | 7–9   | Metodologi Tahap 2 + tabel RSSI + tabrakan kanal  |
| **P3**    | Tahap 3 — Heatmap   | 10–11 | Metodologi Tahap 3 + blind spot per kampus        |
| **P4**    | Tahap 4 — Logis     | 12–13 | Metodologi Tahap 4 + DHCP lease + roaming test    |
| **P5**    | Tahap 5 — Beban     | 14–15 | Metodologi Tahap 5 + sepi vs ramai per kampus     |
| **P6**    | Tematik & Sintesis  | 16–22 | Paradoks Viktor, rogue AP, benchmark Serang, PKT  |
| **P7**    | Penutup             | 23–25 | Keterbatasan, rekomendasi, kesimpulan             |

> P7 bisa satu orang yang membuka dan menutup, atau dibagi dua (P7a pembuka,
> P7b penutup). Jika hanya 6 presenter, P6 merangkap penutup.

### Urutan Slide Lengkap

```
[BLOK PEMBUKA — P7]
Slide 01 — Cover: Judul, nama tim, kampus, tanggal
Slide 02 — Hook: "Mengapa kampus dengan AP terbanyak justru sinyal terburuk?"
           (Viktor 160 AP, 46% kritis vs Serang 38 AP, 5% kritis)
Slide 03 — Daftar Isi & Alur presentasi
Slide 04 — Overview metodologi 5 tahap (peta jalan):
           Tahap 1 mapping/foto → Tahap 2 heatmap analyzer scan →
           Tahap 3 heatmap → Tahap 4 CMD → Tahap 5 Speedtest

[BLOK TAHAP 1 — P1]
Slide 05 — Metodologi Tahap 1: mapping & foto items (AP, switch, interferensi)
Slide 06 — Temuan Tahap 1: inventaris AP per kampus, catatan AP tersembunyi Witana

[BLOK TAHAP 2 — P2]
Slide 07 — Metodologi Tahap 2: heatmap analyzer scan (WiFiman), pita 2.4/5 GHz, acuan RSSI
Slide 08 — Temuan Tahap 2a: tabel RSSI lintas kampus (Pusat −75,3 … Serang −58,1 dBm)
Slide 09 — Temuan Tahap 2b: tabrakan kanal (Pusat 55% non-standar) + rogue AP

[BLOK TAHAP 3 — P3]
Slide 10 — Metodologi Tahap 3: NetSpot, threshold blind spot ≤ −80 dBm
Slide 11 — Temuan Tahap 3: heatmap per kampus + daftar blind spot (perlu ekspor PNG)

[BLOK TAHAP 4 — P4]
Slide 12 — Metodologi Tahap 4: ipconfig /all, ping -t, indikator DHCP pool terbatas
Slide 13 — Temuan Tahap 4: lease ≥ 24 jam, roaming RTO, Serang hilang total

[BLOK TAHAP 5 — P5]
Slide 14 — Metodologi Tahap 5: Speedtest 3 ulangan, tier Gold/Silver, sepi vs ramai
Slide 15 — Temuan Tahap 5: perbandingan Download/Ping sepi vs ramai, indikasi QoS

[BLOK TEMATIK — P6]
Slide 16 — Sintesis pembuka: "Core bagus, RF tidak terstandar"
Slide 17 — Skala & kapasitas: user/AP per skenario (Pusat kritis, Viktor ideal)
Slide 18 — Paradoks Viktor (jawaban Slide 02): tanpa WLC, 11 SSID, 209 rogue
Slide 19 — Lingkaran setan rogue AP (diagram loop)
Slide 20 — Benchmark Serang: mengapa 38 AP lebih baik dari 160 AP Viktor
Slide 21 — Matriks penyebab lag/disconnect per kampus
Slide 22 — Topologi PKT: arsitektur RADIUS terpusat + demo yang bisa ditunjukkan

[BLOK PENUTUP — P7]
Slide 23 — Keterbatasan & catatan metodologi
Slide 24 — Rekomendasi: per kampus (tabel) + global
Slide 25 — Kesimpulan + narasi penutup
```

> Slide profil UNPAM (demografi, tier WiFi) dihapus — data tersebut belum
> dikonfirmasi ke pihak kampus dan berisiko menjadi klaim yang tidak
> terverifikasi di hadapan audiens.

---

## 18. Keterbatasan & Catatan Metodologi

Bagian ini disampaikan secara jujur di akhir presentasi untuk menjaga
validitas klaim dan menunjukkan kesadaran tim terhadap batas data.

### Framing yang Tepat

> *"Survei ini dilakukan dalam keterbatasan jadwal akademik yang padat —
> pengambilan data satu sesi per kampus, bersamaan dengan perkuliahan
> offline dan proyek UAS. Beberapa aspek metodologi masih dalam proses
> penyempurnaan dan menjadi catatan untuk survei selanjutnya."*

### Keterbatasan per Tahap

#### Tahap 1 — Inspeksi Fisik
- **Sketsa denah belum berskala dan berorientasi kompas** → posisi AP di
  heatmap bersifat estimasi, tidak bisa divalidasi akurat secara spasial
- **Foto AP/router diambil dari jarak jauh** → merek, seri, dan model tidak
  terbaca jelas; identifikasi perlu dikonfirmasi ke admin jaringan
- **AP tidak terlihat secara visual di UNPAM Witana** → kemungkinan dipasang
  tersembunyi di dalam plafon atau di ruangan terkunci; inventaris fisik
  Witana tidak lengkap *(ini sekaligus temuan: instalasi tidak terdokumentasi)*
- **Tidak ada catatan batas cakupan** → tidak terdokumentasi di mana mapping
  berhenti, lantai atau ruangan mana yang dilewati, dan alasannya.
  Akibatnya sulit membedakan apakah suatu area *tidak disurvei* atau *disurvei
  tapi tidak terekam*

#### Tahap 2 — Spektrum
- Kolom `Band (GHz)` di file Excel corrupt (Excel salah baca "2.4" sebagai
  serial tanggal `46114.0`) → analisis pita 2.4 GHz perlu pembersihan data
- Scan satu waktu per titik — tidak merepresentasikan variasi sepanjang hari
- **Tidak ada log titik ukur** → nama file xlsx tidak selalu mencerminkan
  titik mana yang sudah diukur dan mana yang dilewati; cakupan per lantai
  tidak bisa diverifikasi dari data saja

#### Tahap 3 — Heatmap
- File `.wfplan` (Viktor, Witana, Serang) belum diekspor ke PNG →
  visualisasi blind spot belum bisa ditampilkan langsung di slide
- UNPAM Pusat tidak memiliki data heatmap sama sekali
- Akurasi heatmap bergantung pada sketsa denah Tahap 1 yang belum berskala
- **Tidak ada catatan titik akhir pengukuran** → tidak diketahui di area mana
  NetSpot berhenti dipetakan; "area kosong di heatmap" bisa berarti sinyal
  memang tidak ada, atau memang tidak sempat diukur

#### Tahap 4 — Logis & Roaming
- Data DHCP/roaming tersimpan sebagai **screenshot** di dalam `.docx` →
  nilai numerik tidak bisa diagregasi otomatis; perlu ekstraksi manual
- UNPAM Serang: data Tahap 4 **hilang total**, tidak ada uji DHCP/roaming
- Hanya 2 titik uji di Viktor Gedung C — tidak representatif untuk 8 lokasi

#### Tahap 5 — Beban & QoS
- Witana: Speedtest hanya dilakukan di Gedung Teknik, bukan di Gedung A–E
  yang justru memiliki banyak titik RSSI kritis
- Serang: nama file tidak membedakan kondisi sepi/ramai secara eksplisit

#### Keterbatasan Umum (Lintas Tahap)
- **Waktu survei satu sesi per kampus** → tidak merepresentasikan variasi
  harian, mingguan, atau per reguler (pagi/siang/sore/malam)
- **Keterbatasan jadwal akademik** → survei dilakukan bersamaan dengan
  perkuliahan offline dan proyek UAS; beberapa hal terlewat akibat waktu
  yang terbatas di lapangan
- Semua angka estimasi pengguna (1/6–1/10 berlangganan WiFi) belum
  dikonfirmasi ke manajemen UNPAM — masih asumsi berbasis observasi

### Implikasi untuk Interpretasi

Temuan yang masih valid meski ada keterbatasan di atas:
- Data Tahap 2 (RSSI, kanal) → **tetap valid**, bersumber dari xlsx WiFiman
- Paradoks Viktor dan benchmark Serang → **tetap valid**, berbasis data terukur
- Rekomendasi kanal {1/6/11} dan WLC → **tetap valid**, standar industri
- Arsitektur RADIUS terpusat → **tetap valid**, dikonfirmasi dari observasi login

Temuan yang perlu ditandai sebagai **"perlu konfirmasi"**:
- Daftar merek/model AP spesifik (foto tidak jelas)
- Lokasi blind spot presisi per lantai (heatmap belum berskala)
- Angka DHCP lease dari Pusat/Viktor/Witana (masih di gambar, belum diekstrak)

---

*File ini dihasilkan dari kompilasi diskusi analisis Wi-Fi UNPAM.*
*Semua angka estimasi pengguna perlu dikonfirmasi ke manajemen UNPAM untuk nilai yang lebih akurat.*
*Data lapangan (RSSI, kanal, frekuensi) bersumber langsung dari file xlsx WiFiman.*
*Diperbarui: 1 Desember 2026 — ditambahkan Seksi 17 (Alur Presentasi) dan 18 (Keterbatasan).*
