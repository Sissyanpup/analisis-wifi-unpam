# Kerangka Presentasi — Analisis Wi-Fi 4 Kampus UNPAM
*Versi: 1 Desember 2026*

Dokumen ini adalah panduan slide-by-slide untuk tim presenter.
Setiap slide dicantumkan: judul, presenter, poin utama, dan catatan penyampaian.

---

## Pembagian Presenter

| Kode | Bagian | Slide |
|------|--------|-------|
| **P7** | Pembuka & Penutup | 1–4, 23–25 |
| **P1** | Tahap 1 — Mapping & Foto Items | 5–6 |
| **P2** | Tahap 2 — Heatmap Analyzer Scan | 7–9 |
| **P3** | Tahap 3 — Heatmap (NetSpot) | 10–11 |
| **P4** | Tahap 4 — Pengujian Logis & Mobilitas | 12–13 |
| **P5** | Tahap 5 — Beban Jaringan & QoS | 14–15 |
| **P6** | Tematik: Sintesis Lintas Kampus | 16–22 |

> Jika hanya 6 presenter: P6 merangkap penutup (slide 23–25).
> Jika hanya 5 presenter + 1 tematik: P7 bisa dihapus, P1 membuka, P6 menutup.

---

## Blok Pembuka — P7

### Slide 01 — Cover
**Judul**: Analisis Jaringan Wi-Fi 4 Kampus UNPAM
**Sub-judul**: Studi Komparatif Kualitas, Cakupan, dan Beban Jaringan
**Isi**: Nama tim, institusi, tanggal presentasi

---

### Slide 02 — Hook: Pertanyaan Pemicu
**Tujuan**: Pancing rasa ingin tahu audiens *sebelum* masuk metodologi.

**Visual yang disarankan**: dua kolom berdampingan —

| Kampus Viktor | Kampus Serang |
|---|---|
| **160 Access Point** | **38 Access Point** |
| RSSI kritis: **46%** | RSSI kritis: **5%** |

**Pertanyaan besar** (tampilkan besar di tengah slide):
> *"Mengapa kampus dengan Access Point terbanyak justru punya sinyal terburuk?"*

**Catatan penyampaian (P7)**:
Jangan jawab dulu — biarkan pertanyaan ini menggantung. Katakan:
*"Inilah yang kami coba jawab melalui survei 5 tahap di 4 kampus UNPAM."*
Lalu lanjut ke slide berikutnya. Jawaban baru muncul di Slide 18 (Paradoks Viktor).

---

### Slide 03 — Daftar Isi & Alur Presentasi
**Poin**:
- Metodologi 5 tahap (P1–P5)
- Sintesis lintas kampus (P6)
- Rekomendasi & keterbatasan (P7)

**Catatan**: Tunjukkan alur "tahap dulu, lalu dibaca lintas kampus" agar audiens tahu apa yang akan datang.

---

### Slide 04 — Overview Metodologi 5 Tahap
**Poin** (satu baris per tahap):
- **Tahap 1**: Mapping dan foto items (AP, switch, kabel, interferensi) → alat: kamera, checklist
- **Tahap 2**: Heatmap analyzer scan → alat: WiFiman, file xlsx
- **Tahap 3**: Heatmap sinyal → alat: NetSpot, file .wfplan
- **Tahap 4**: Uji logis DHCP & roaming → alat: CMD (ipconfig, ping -t)
- **Tahap 5**: Beban & kecepatan → alat: Speedtest, perbandingan sepi vs ramai

**Catatan**: Slide ini berfungsi sebagai "peta jalan" sebelum presenter per tahap naik.

---

## Blok Tahap 1 — P1

### Slide 05 — Metodologi Tahap 1: Mapping & Foto Items
**Tujuan**: Mendokumentasikan infrastruktur fisik AP sebelum pengukuran sinyal.
**Yang diukur**:
- Inventaris AP: posisi (plafon/dinding), model, merek, standar Wi-Fi 5/6
- Switch: kapasitas port, AP yang dilayani, panjang & kondisi kabel
- Sumber interferensi non-Wi-Fi (CCTV nirkabel, microwave)
**Kode AP**: format `AP-lantai-nomor` (contoh: `AP-2-03`)
**Output**: foto AP (`_lebar` dan `_close`), foto switch, denah bertanda

---

### Slide 06 — Temuan Tahap 1: Inventaris per Kampus
**Tabel ringkasan** (isi sesuai data yang sudah masuk):

| Kampus | Gedung Tersurvei | Jumlah Foto | Status Inventaris |
|--------|-----------------|-------------|-------------------|
| Pusat | B, C, D, E, F | — | Belum ada |
| Witana | A–E, Teknik | 6 foto (Gdg E Lt.1 saja) | Parsial |
| Viktor | A (Lt1,2,7), B (Bas,Lt1,6), C (Lt8,9) | **127 foto** | Terlengkap |
| Serang | A, B, C | — | Belum ada |

**Temuan menarik**:
- Viktor: data paling lengkap — 127 foto, 8 lokasi, konvensi penamaan konsisten
- Witana: AP tidak terlihat secara visual → kemungkinan tersembunyi di plafon
  (indikasi instalasi tidak terdokumentasi)

---

## Blok Tahap 2 — P2

### Slide 07 — Metodologi Tahap 2: Heatmap Analyzer Scan
**Alat**: WiFiman (Android/iOS) → export xlsx
**Yang diukur**: SSID, BSSID, kanal, lebar kanal (MHz), RSSI (dBm)
**Titik ukur**: T-01, T-02, … (titik tetap per lantai)
**Acuan RSSI**:

| Rentang | Kategori | Keterangan |
|---------|----------|------------|
| > −65 dBm | Sehat | Throughput maksimal |
| −66 s.d. −74 dBm | Sedang | Mulai degradasi |
| −75 s.d. −85 dBm | **Kritis** | Throughput drop signifikan |
| < −85 dBm | Mati | Koneksi tidak stabil |

**Yang dicari**: tabrakan kanal (selain 1/6/11), RSSI kritis, rogue AP

---

### Slide 08 — Temuan Tahap 2a: RSSI Lintas Kampus
**Tabel perbandingan**:

| Kampus | AP Kampus (BSSID unik) | RSSI Rata-rata | % Kritis (≤ −75) | % Sehat (> −65) |
|--------|------------------------|----------------|------------------|-----------------|
| Pusat | 26 | −75,3 dBm | **57%** | 21% |
| Witana | 71 | −75,1 dBm | **55%** | 24% |
| Viktor | 160 | −73,5 dBm | 46% | 54% |
| **Serang** | 38 | **−58,1 dBm** | **5%** | **92%** |

**Pesan utama**: Pusat dan Witana memiliki lebih dari separuh AP di zona kritis.
Serang menjadi benchmark — RSSI terbaik meski jumlah AP paling sedikit.

---

### Slide 09 — Temuan Tahap 2b: Tabrakan Kanal & Rogue AP

**Tabrakan kanal 2.4 GHz (Pusat)**:
```
Kanal standar non-overlap: 1 — 6 — 11
AP Pusat: kanal 2 (13 AP), kanal 5, kanal 9 → semuanya overlap dengan tetangga
55% AP Pusat berada di luar kanal {1, 6, 11}
```

**Rogue AP per kampus**:

| Kampus | SSID Asing/Rogue | Rasio vs AP Kampus |
|--------|-----------------|-------------------|
| Pusat | 42 | 1,6× |
| Witana | 70 | 1,0× |
| **Viktor** | **209** | **1,3×** |
| Serang | 75 | 2,0× |

**Catatan**: SSID asing = potensi interferensi + risiko keamanan (rogue AP bisa jadi hotspot mahasiswa yang tidak berlangganan).

---

## Blok Tahap 3 — P3

### Slide 10 — Metodologi Tahap 3: Heatmap
**Alat**: NetSpot (Windows/Mac) → file `.wfplan` per lantai
**Cara kerja**: titik ukur tiap 2–3 m termasuk di dalam kelas, petakan ke denah
**Filter**: SSID resmi kampus saja (abaikan rogue)
**Threshold blind spot**: RSSI ≤ −80 dBm → kode `BS-1`, `BS-2`, …
**Output**: visualisasi Signal Level (RSSI), peta warna per lantai

---

### Slide 11 — Temuan Tahap 3: Heatmap & Blind Spot

| Kampus | File .wfplan | Status PNG | Catatan |
|--------|-------------|------------|---------|
| Pusat | Tidak ada | Tidak ada | Perlu survei ulang NetSpot |
| Witana | 4 file (Gdg A,B Lt1,2) | Belum ekspor | Siap diekspor dari NetSpot |
| Viktor | 6 file (Gdg A,B,C) | Belum ekspor | Siap diekspor dari NetSpot |
| Serang | 3 file (Lt1,3,4) | Belum ekspor | File salah folder (ada di Tahap 1/) |

**Temuan sementara** (dari data Tahap 2 sebagai proxy):
- Area dengan RSSI kritis tinggi di Pusat & Witana → dugaan blind spot di koridor jauh dari AP
- Viktor: meski 160 AP, 46% pengukuran kritis → distribusi AP tidak merata

**Catatan penyampaian**: Jika PNG belum siap saat presentasi, tampilkan screenshot NetSpot
atau diagram posisi AP dari data Tahap 1 Viktor sebagai ilustrasi.

---

## Blok Tahap 4 — P4

### Slide 12 — Metodologi Tahap 4: Pengujian Logis & Mobilitas
**Alat**: CMD Windows → `ipconfig /all` + `ping 8.8.8.8 -t`
**Yang diuji**:
- **DHCP**: Lease Obtained/Expires, DHCP Server, IPv4 Address
  - Indikator masalah: Lease ≥ 24 jam → pool DHCP kemungkinan terbatas
- **Roaming**: ping berkelanjutan saat berpindah antar AP
  - Indikator masalah: RTO (Request Timed Out) beruntun, time lonjakan > 500 ms
- **"Sinyal penuh tanpa koneksi"**: area parkir/luar gedung

---

### Slide 13 — Temuan Tahap 4: DHCP & Roaming

**DHCP Lease** (nilai dari screenshot CMD — perlu dikonfirmasi manual):

| Kampus | Lease Obtained | Lease Expires | Durasi | Status |
|--------|---------------|---------------|--------|--------|
| Pusat | (cek docx) | (cek docx) | ≥ 24 jam? | Perlu ekstraksi |
| Witana | (cek docx) | (cek docx) | ≥ 24 jam? | Perlu ekstraksi |
| Viktor | (cek docx) | (cek docx) | ≥ 24 jam? | Parsial (2 titik) |
| Serang | — | — | — | **Data hilang total** |

**Mekanisme masalah DHCP** (jika lease ≥ 24 jam):
> Mahasiswa sesi pagi pergi → IP tidak dilepas → mahasiswa sesi siang datang
> → pool penuh → device baru: "Connected, No Internet"

**Roaming**: Perpindahan antar AP berbeda SSID (terutama Viktor dengan 11 SSID)
menyebabkan re-autentikasi RADIUS → 10–30 detik tanpa internet setiap pindah area.

---

## Blok Tahap 5 — P5

### Slide 14 — Metodologi Tahap 5: Beban & QoS
**Alat**: Speedtest.net (aplikasi atau web)
**Protokol**: 3 ulangan per sesi, dua sesi — **sepi** vs **ramai/padat**
**Lokasi**: titik padat aktivitas (depan kelas, aula, kantin)
**Yang dicatat**: Ping (ms), Jitter (ms), Download (Mbps), Upload (Mbps)
**Tier**: Gold vs Silver (catat mana yang dipakai saat pengukuran)
**Indikator masalah**:
- Ping naik tajam saat ramai → QoS/antrean bermasalah
- Download stabil rendah (2–5 Mbps) → limitasi per pengguna (bukan jaringan)

---

### Slide 15 — Temuan Tahap 5: Sepi vs Ramai
*(Isi dengan angka aktual dari file Speedtest saat data sudah lengkap)*

**Perbandingan kondisi** (contoh format):

| Lokasi & Tier | Ping Sepi | Ping Ramai | DL Sepi | DL Ramai | Indikasi |
|--------------|-----------|------------|---------|----------|---------|
| Pusat Gdg F4 Gold | — ms | — ms | — Mbps | — Mbps | — |
| Pusat Gdg F4 Silver | — ms | — ms | — Mbps | — Mbps | — |
| Viktor Gdg A Gold | — ms | — ms | — Mbps | — Mbps | — |
| Witana Gdg Teknik Gold | — ms | — ms | — Mbps | — Mbps | — |
| Serang | — ms | — ms | — Mbps | — Mbps | — |

**Pesan utama**:
- Keluhan "WiFi lambat" seringkali = "paket Silver 2 Mbps tidak cukup"
  bukan masalah jaringan → ini perbedaan penting untuk diagnosa
- Viktor + prodi TI/SI/DKV: Gold 6 Mbps pun bottleneck untuk `npm install`,
  `docker pull`, upload aset besar

---

## Blok Tematik — P6

### Slide 16 — Sintesis: "Core Bagus, RF Tidak Terstandar"
**Argumen pembuka**:
> "Infrastruktur inti Wi-Fi UNPAM sudah dirancang dengan baik —
> RADIUS terpusat, QoS bertingkat, satu identitas lintas 4 kampus.
> Gap ada di lapisan RF: manajemen kanal dan SSID yang tidak terstandar."

**Dua kolom**:
- **Core (bagus)**: WPA2-Enterprise, RADIUS terpusat, tier Gold/Silver/Premium
- **RF (bermasalah)**: kanal non-standar (Pusat), fragmentasi SSID (Viktor),
  RSSI kritis 46–57% (Pusat, Witana, Viktor)

---

### Slide 17 — Skala Pengguna & Kapasitas AP

**Asumsi**: hanya 1/6–1/10 mahasiswa berlangganan WiFi kampus.

| Kampus | AP | Skenario 1/10 (user/AP) | Skenario 1/6 (user/AP) | Status |
|--------|-----|------------------------|------------------------|--------|
| Viktor | 160 | 16,4 | 27,3 | IDEAL ✓ |
| **Pusat** | 26 | **80,8** | **134,6** | **KRITIS ✗** |
| Witana | 71 | 22,2 | 37,0 | IDEAL–BERAT |
| Serang | 38 | 13,8 | 23,0 | IDEAL ✓ |

**Referensi**: AP Wi-Fi 5 ideal 25–30 user aktif; Wi-Fi 6 ideal 50–75 user.

**Pesan**: Pusat satu-satunya kampus dengan masalah kapasitas genuine.
Viktor bukan masalah jumlah AP — tapi cara mengelolanya.

---

### Slide 18 — Paradoks Viktor
**Pertanyaan**: Viktor punya 160 AP (terbanyak), tapi 46% RSSI kritis.
Serang punya 38 AP (tersedikit), tapi 92% sehat. Mengapa?

**Jawaban (3 penyebab)**:
1. **160 AP otonom tanpa WLC** → tidak ada koordinasi kanal → co-channel
2. **11 SSID berbeda** → terfragmentasi per unit/departemen → roaming gagal
3. **209 rogue AP** → noise floor naik → RSSI efektif turun

**Pelajaran**:
> Simplisitas arsitektur + konsistensi konfigurasi
> lebih menentukan kualitas RF daripada jumlah AP yang dipasang.

---

### Slide 19 — Lingkaran Setan Rogue AP

```
Paket WiFi berbayar
       ↓
Sebagian mhs tidak subscribe → pakai data seluler
       ↓
Share hotspot HP → 209 SSID rogue (Viktor)
       ↓
Noise floor naik → RSSI AP kampus turun
       ↓
Subscriber merasa tidak sepadan → makin sedikit daftar
       ↓
Kembali ke atas (makin banyak hotspot)
```

**Implikasi**: Solusi teknis (rogue AP detection) tidak akan cukup tanpa
solusi ekonomi — subsidi paket atau paket Silver lebih terjangkau agar
rasio subscriber naik.

---

### Slide 20 — Benchmark: UNPAM Serang
**Serang sebagai "natural control group"**:

| Aspek | Serang | Pelajaran |
|-------|--------|-----------|
| Jumlah SSID | 1 (`Kampus-Mahasiswa`) | Maks 2 SSID per kampus cukup |
| RSSI rata-rata | −58,1 dBm (zona sehat) | Penempatan AP > jumlah AP |
| % RSSI sehat | 92% | Target yang bisa dicapai kampus lain |
| Metodologi T5 | 3 ulangan per lokasi | Format terbaik, diadopsi kampus lain |
| Risiko ke depan | 14 AP di kanal 36 | Distribusi kanal sebelum user bertumbuh |

---

### Slide 21 — Matriks Penyebab Lag & Disconnect

| Penyebab | Pusat | Witana | Viktor | Serang |
|----------|-------|--------|--------|--------|
| Kapasitas AP kurang | ★★★ | ★ | ★ | ★ |
| Co-channel interference | ★★★ | ★★ | ★★★ | ★★ |
| Silver bandwidth cap | ★★ | ★★ | ★★★ | ★★ |
| RSSI kritis (penempatan) | ★★★ | ★★★ | ★★ | ★ |
| Rogue AP noise | ★★ | ★★ | ★★★ | ★★ |
| Fragmentasi SSID | ★★ | ★ | ★★★ | ★ |
| RADIUS idle-timeout | ★★ | ★★ | ★★ | ★★ |
| DHCP pool sempit | ★★ | ★ | ★ | ★ |

★★★ dominan | ★★ berkontribusi | ★ minor

---

### Slide 22 — Topologi Cisco Packet Tracer
**Visual**: diagram topologi (dari file `Topologi PKT/`)
**Pesan utama**:
- 1 ISP → Core Router → RADIUS Server terpusat → 4 router kampus
- Satu login/password berlaku di semua kampus = arsitektur enterprise

**Demo yang bisa ditunjukkan**:
1. Ping lintas kampus (Pusat → Serang) → 1 infrastruktur terhubung
2. Login sama di AP berbeda kampus → demonstrasi RADIUS terpusat
3. Simulasi pool DHCP penuh → "connected, no internet"
4. AP di kanal sama → ilustrasi co-channel interference

---

## Blok Penutup — P7

### Slide 23 — Keterbatasan & Catatan Metodologi
**Framing**:
> *"Survei dilakukan dalam keterbatasan jadwal akademik yang padat —
> satu sesi per kampus, bersamaan dengan perkuliahan dan proyek UAS.
> Beberapa aspek metodologi menjadi catatan untuk penyempurnaan ke depan."*

**Poin keterbatasan** (singkat, 1 baris per poin):
- T1: Sketsa denah belum berskala dan berorientasi kompas → posisi AP di heatmap bersifat estimasi
- T1: Foto AP dari jarak jauh → merek/model tidak terbaca, perlu konfirmasi admin
- T1: AP tidak terlihat di Witana → kemungkinan instalasi tersembunyi/tidak terdokumentasi
- T1–T3: **Tidak ada catatan batas cakupan** → tidak terdokumentasi di titik mana
  mapping/pengukuran berhenti dan area mana yang dilewati; "data kosong" bisa berarti
  tidak disurvei *atau* tidak sempat dicatat
- T2: Kolom Band 2.4 GHz corrupt di Excel → perlu pembersihan data
- T3: Heatmap bergantung file .wfplan yang perlu NetSpot desktop → belum semua diekspor PNG;
  area kosong di heatmap belum tentu blind spot — bisa jadi belum diukur
- T4: Data Serang hilang total; Pusat/Viktor/Witana masih berupa screenshot
- T5: Witana hanya di Gdg Teknik, bukan area RSSI kritis
- Umum: satu sesi per kampus, jadwal akademik padat → beberapa area terlewat tanpa keterangan

**Validitas yang tetap terjaga**:
- Data RSSI & kanal Tahap 2 → valid, bersumber dari xlsx WiFiman
- Paradoks Viktor & benchmark Serang → valid, berbasis data terukur
- Rekomendasi kanal {1/6/11} & WLC → valid, standar industri

---

### Slide 24 — Rekomendasi

**Per kampus (ringkas)**:

| Kampus | Prioritas Utama | Urgensi |
|--------|----------------|---------|
| Pusat | Tambah AP (26 → 60–80), paksa kanal {1,6,11} | TINGGI |
| Witana | Pindah Speedtest ke area RSSI kritis, ekspor heatmap | SEDANG |
| Viktor | Pasang WLC, konsolidasi 11 SSID → 2, aktifkan Rogue Detection | TINGGI |
| Serang | Distribusi kanal 36 → 36/44/149/157/161 (preventif) | RENDAH |

**Rekomendasi Global**:
- RADIUS Idle-Timeout: set ke 1800 detik (30 menit)
- DHCP lease: 4–8 jam (bukan 24 jam)
- Pertimbangkan paket Silver dinaikkan ke 5 Mbps
- Monitor rogue AP bulanan dengan WiFiman scan terjadwal

---

### Slide 25 — Kesimpulan

**Narasi penutup**:
> *"Infrastruktur inti Wi-Fi UNPAM sudah dirancang dengan baik —
> autentikasi terpusat, QoS bertingkat, satu identitas lintas kampus.
> Gap ada di lapisan RF: manajemen kanal yang tidak terstandar,
> SSID yang terfragmentasi, dan AP yang bekerja sendiri-sendiri tanpa
> koordinasi sentral. Solusinya bukan menambah AP, tapi mengoptimalkan
> yang sudah ada melalui WLC, channel planning, dan kebijakan paket
> yang mengurangi insentif untuk membuat hotspot pribadi."*

**3 takeaway utama**:
1. **Lebih banyak AP ≠ Wi-Fi lebih baik** (Viktor vs Serang)
2. **Core bagus sudah ada** — gap ada di RF dan kebijakan, bukan arsitektur inti
3. **Serang membuktikan**: 1 SSID + kanal bersih + penempatan tepat → 92% RSSI sehat

---

## Catatan Teknis Pembuatan Slide

- **Tools**: PowerPoint / Google Slides / Canva
- **Visual yang perlu disiapkan sebelum hari H**:
  - [ ] Ekspor `.wfplan` Viktor, Witana, Serang → PNG dari NetSpot
  - [ ] Screenshot heatmap Pusat (jika sudah disurvei ulang)
  - [ ] Diagram lingkaran setan Slide 19 (buat di Canva/PPT)
  - [ ] Screenshot topologi PKT untuk Slide 22
  - [ ] Tabel Tahap 4 diisi dari ekstraksi manual docx
  - [ ] Tabel Tahap 5 diisi dari data Speedtest aktual
- **Referensi data**: selalu link ke file sumber (xlsx, docx, jpg) agar bisa dicek saat tanya-jawab

---

*Panduan ini adalah titik awal — sesuaikan jumlah slide per bagian
dengan ketersediaan data final dan durasi presentasi yang ditetapkan.*
