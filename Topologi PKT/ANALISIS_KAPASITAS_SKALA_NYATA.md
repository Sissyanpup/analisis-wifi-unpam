# Analisis Kapasitas & Bandwidth: Skala Pengguna Nyata UNPAM

---

## Koreksi Asumsi Pengguna

UNPAM menerapkan sistem **paket WiFi berbayar** (Silver/Gold/Premium).
Tidak semua mahasiswa berlangganan — estimasi pengguna aktif WiFi kampus:
- **1/6 – 1/10** dari total mahasiswa per sesi (sisanya pakai data seluler)

| Kampus  | Mhs/sesi | Pengguna WiFi (1/10) | Pengguna WiFi (1/6) |
|---------|----------|----------------------|----------------------|
| Viktor  | ~25.000  | ~2.500               | ~4.166               |
| Pusat   | ~20.000  | ~2.000               | ~3.333               |
| Witana  | ~15.000  | ~1.500               | ~2.500               |
| Serang  | ~5.000   | ~500                 | ~833                 |

---

## Kapasitas AP — Gambaran yang Jauh Berbeda

Dengan asumsi 1,5 device/user dan 70% aktif secara bersamaan:

### Skenario Optimis (1/10 pakai WiFi kampus)

| Kampus  | AP  | Devices aktif | User/AP | Status    |
|---------|-----|---------------|---------|-----------|
| Viktor  | 160 | 2.625         | **16,4**  | IDEAL ✓   |
| Pusat   | 26  | 2.100         | **80,8**  | KRITIS ✗  |
| Witana  | 71  | 1.575         | **22,2**  | IDEAL ✓   |
| Serang  | 38  | 525           | **13,8**  | IDEAL ✓   |

### Skenario Moderat (1/6 pakai WiFi kampus)

| Kampus  | AP  | Devices aktif | User/AP | Status     |
|---------|-----|---------------|---------|------------|
| Viktor  | 160 | 4.374         | **27,3**  | IDEAL ✓    |
| Pusat   | 26  | 3.499         | **134,6** | OVERLOAD ✗ |
| Witana  | 71  | 2.625         | **37,0**  | BERAT ~    |
| Serang  | 38  | 874           | **23,0**  | IDEAL ✓    |

> Referensi: AP Wi-Fi 5 ideal di **25–30 user aktif**; Wi-Fi 6 di **50–75**

**Kesimpulan kapasitas yang direvisi:**
- **Viktor, Witana, Serang**: secara kapasitas user/AP, infrastruktur sudah
  memadai atau bahkan nyaman. Lag bukan dari kekurangan AP.
- **Pusat**: satu-satunya kampus dengan masalah kapasitas genuine — 26 AP
  untuk 2.000–3.300 device masih 3–5× di atas ideal.

---

## Penyebab Lag yang Sesungguhnya (Revisi)

Karena kapasitas Viktor bukan masalah utama, penyebab lag harus dijelaskan
dari dimensi lain:

### 1. Bandwidth Cap (Penyebab Terbesar Persepsi "Lambat")

| Tier    | Kuota     | Mahasiswa yang bisa pakai                   |
|---------|-----------|---------------------------------------------|
| Silver  | 2 Mbps    | Paket paling terjangkau                     |
| Gold    | 5–7 Mbps  | Paket standar                               |
| Premium | 10–30 Mbps| Dosen / staf                                |

**Aplikasi vs kemampuan tier:**

| Aplikasi                      | Silver 2 Mbps    | Gold 6 Mbps     | Premium 20 Mbps  |
|-------------------------------|------------------|-----------------|------------------|
| Google Meet / Zoom video      | **DI BATAS**     | OK              | OK               |
| YouTube 720p streaming        | **TIDAK BISA**   | OK              | OK               |
| YouTube 1080p                 | **TIDAK BISA**   | Di batas        | OK               |
| Download file 100 MB          | ~7 menit         | ~2,5 menit      | 50 detik         |
| `npm install` 500 MB (TI)     | **~33 menit**    | ~11 menit       | 3 menit          |
| `docker pull` 2 GB (TI)       | **~2,2 jam**     | ~44 menit       | 13 menit         |
| Upload aset DKV 500 MB        | **~33 menit**    | ~11 menit       | 3 menit          |
| WhatsApp / chat / PDF         | OK               | OK              | OK               |

**Implikasi kritis:**
Mahasiswa Silver yang membuka YouTube di kelas, mendengar dosen bicara soal
jaringan, lalu streaming video 720p — langsung gagal. Persepsinya: "WiFi
UNPAM lemot." Kenyataannya: ini bukan masalah jaringan, ini batas paket.

Mahasiswa TI Gold yang `npm install` butuh 11 menit, bukan karena AP-nya
penuh — tapi karena QoS membatasi throughput-nya di 6 Mbps. Di Gold,
koneksinya stabil tapi lambat untuk pekerjaan developer-class.

### 2. Co-Channel Interference — RF, Bukan Kapasitas

Meski jumlah AP mencukupi, kualitas sinyal tetap buruk jika kanal kacau:

**Pusat**: 55% AP di kanal 2/5/9 (bukan 1/6/11)
→ Setiap AP saling mendengar → CSMA/CA backoff → throughput turun drastis
→ Ini yang menyebabkan lag meski user/AP masih sedikit

**Viktor**: 160 AP tanpa koordinasi (tanpa WLC)
→ AP pilih kanal sendiri → bisa tabrakan co-channel antar AP kampus sendiri
→ Ditambah 209 rogue AP dari hotspot mahasiswa → noise floor naik

### 3. Rogue AP: Lingkaran Setan

```
Viktor: ~25.000 mahasiswa per sesi
  Pengguna WiFi kampus :  2.500 –  4.166 orang
  Yang TIDAK subscribe : 20.834 – 22.500 orang
  → Pakai data seluler → sebagian share hotspot
  → 209 SSID rogue = ujung gunung es masalah ini
```

**Lingkaran setan yang terbentuk:**
```
Harga paket WiFi kampus
        ↓
Sebagian mhs tidak subscribe → pakai data sendiri
        ↓
Share hotspot → 209 rogue AP → noise floor naik
        ↓
Kualitas WiFi kampus turun → interference makin parah
        ↓
Subscriber merasa rugi → makin sedikit yang daftar
        ↓
Kembali ke atas (makin banyak hotspot)
```

Solusi teknis (rogue AP detection) tidak akan efektif tanpa solusi ekonomi
(paket Silver lebih terjangkau / bersubsidi) agar rasio subscriber naik.

### 4. RSSI Kritis di Spot Tertentu

Meski kapasitas AP cukup, **posisi AP** dan **material bangunan** tetap
menentukan. RSSI kritis (< −75 dBm) di 46–57% pengukuran menunjukkan:
- Banyak titik ukur di luar jangkauan optimal AP
- AP di koridor, kelas di dalam ruang tertutup
- Ruang dengan partisi beton/kaca tebal

Ini bukan soal jumlah AP — tapi soal **perencanaan penempatan**.

### 5. RADIUS Idle-Timeout — Disconnect Saat Idle

Tetap relevan meski skala lebih kecil:
- `Idle-Timeout = 300 detik` → HP di kantong 5 menit → disconnect
- Mahasiswa angkat HP → "WiFi putus"
- Harus reconnect → RADIUS autentikasi ulang → 5–15 detik tanpa internet
- Terasa seperti: "WiFi sering putus sendiri"

---

## Profil Khusus: Viktor + TI/SI/DKV

Dengan Gold 6 Mbps, kegiatan akademik TI/SI/DKV tetap terhambat:

```
Praktikum TI — download environment + npm install + git clone:
  Estimasi data per sesi: 500 MB – 2 GB per mahasiswa
  Waktu di Gold (6 Mbps): 11 menit (500 MB) hingga 44 menit (2 GB)
  Waktu praktikum: 1,5 – 2 jam
  → Sebagian besar waktu habis untuk download, bukan coding

Praktikum DKV — sync Adobe CC + upload hasil karya:
  Estimasi data: 200 MB – 1 GB per sesi
  Waktu di Gold: 4 – 22 menit hanya untuk upload/download aset
  → Hambatan nyata pada alur kerja kreatif
```

**Rekomendasi spesifik Viktor**: SSID atau VLAN khusus laboratorium
dengan kuota lebih besar (Gold-Lab: 20–50 Mbps) khusus untuk subnet
lab TI/SI/DKV, terpisah dari SSID umum mahasiswa.

---

## Ringkasan Penyebab Lag per Kampus (Revisi Final)

| Penyebab                       | Pusat | Witana | Viktor | Serang |
|--------------------------------|-------|--------|--------|--------|
| Kapasitas AP kurang            | ★★★   | ★      | ★      | ★      |
| Co-channel interference (RF)   | ★★★   | ★★     | ★★★    | ★★     |
| Silver bandwidth cap (persepsi)| ★★    | ★★     | ★★★    | ★★     |
| RSSI kritis (penempatan AP)    | ★★★   | ★★★    | ★★     | ★      |
| Rogue AP noise                 | ★★    | ★★     | ★★★    | ★★     |
| Fragmentasi SSID               | ★★    | ★      | ★★★    | ★      |
| RADIUS idle-timeout            | ★★    | ★★     | ★★     | ★★     |
| DHCP pool                      | ★★    | ★      | ★      | ★      |

★★★ = dominan | ★★ = berkontribusi | ★ = minor/tidak signifikan

---

## Narasi Presentasi yang Direvisi

> "Lag di Wi-Fi UNPAM bukan satu penyebab tunggal.
>
> Di UNPAM Pusat, masalah utamanya adalah kapasitas — 26 AP untuk
> 2.000–3.300 device subscriber terlalu sedikit, diperparah kanal
> yang tidak standar.
>
> Di UNPAM Viktor, kapasitas AP sebenarnya sudah mencukupi. Lag yang
> dirasakan adalah kombinasi dari: (1) batas bandwidth tier Silver
> yang tidak mendukung aplikasi modern, (2) interferensi 209 rogue AP
> dari hotspot mahasiswa yang tidak berlangganan, dan (3) AP tanpa
> koordinasi sentral yang memilih kanal sendiri-sendiri.
>
> Solusi bukan sekadar tambah AP — tapi perbaiki arsitektur:
> channel planning terkoordinasi, batas tier yang lebih realistis
> untuk kebutuhan akademik, dan kebijakan untuk mengurangi rogue AP."
