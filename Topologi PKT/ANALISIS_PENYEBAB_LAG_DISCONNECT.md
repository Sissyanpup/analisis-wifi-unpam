# Analisis: Mengapa Wi-Fi UNPAM Sering Lag, Terputus, dan Drop Saat Idle?

Berdasarkan data survei 4 kampus + arsitektur yang teridentifikasi.
Disusun per lapisan OSI agar analisis terstruktur untuk presentasi.

---

## Peta Penyebab (Root Cause Map)

```
Wi-Fi SERING LAG / PUTUS / DROP SAAT IDLE
              │
    ┌─────────┼──────────┬────────────┬────────────┐
    │         │          │            │            │
  Layer 1   Layer 2   Layer 3    Layer 4-7     Kebijakan
 (Fisik)  (Wireless)  (Jaringan)  (Sesi/App)   (Manajemen)
```

---

## Layer 1 — Fisik (Sinyal Lemah, Penghalang)

### Masalah: RSSI Kritis di Mayoritas Kampus

| Kampus  | RSSI rata-rata | % Kritis (≤ −75 dBm) |
|---------|----------------|----------------------|
| Pusat   | −75,3 dBm      | **57%**              |
| Witana  | −75,1 dBm      | **55%**              |
| Viktor  | −73,5 dBm      | **46%**              |
| Serang  | −58,1 dBm      | **5%** ← benchmark   |

**Mekanisme → lag:**
- RSSI < −75 dBm: frame error rate naik drastis
- 802.11 fallback ke MCS rendah (dari 802.11ac → 802.11b/g)
- Throughput drop dari ratusan Mbps ke 1–11 Mbps
- Retransmission bertumpuk → latency naik → terasa "lag"

**Mekanisme → disconnect:**
- RSSI < −85 dBm: device tidak bisa decode beacon AP
- AP timeout → kirim Deauthentication frame → disconnect
- Device scan kanal lain mencari AP lebih kuat, mungkin
  tidak menemukan → "no connection" meski SSID masih ada

**Penyebab fisik dari RSSI kritis:**
- Material bangunan: beton bertulang, kaca berlapis metal
- AP di koridor tetapi kelas di dalam ruangan tertutup
- Jarak AP terlalu jauh (Viktor: AP banyak tapi RSSI tetap kritis
  → indikasi AP tidak diarahkan ke area coverage yang tepat)

---

## Layer 2 — Wireless MAC (Interferensi Kanal)

### Masalah A: Co-Channel Interference (Tabrakan Kanal)

**Data Pusat:** 55% AP di kanal non-standar (2, 5, 9) → overlap sempurna

```
Kanal 2.4 GHz yang digunakan AP Pusat:
Kanal 2 ████████████████ 13 AP  ← MASALAH TERBESAR
Kanal 1 ████             4 AP
Kanal 6 ████             4 AP
Kanal 9 ████             3 AP
Kanal 11 ██              2 AP
Lainnya  ████████████    7 AP
```

**Mekanisme → lag:**
- 802.11 CSMA/CA: sebelum transmit, device "dengar" dulu (CCA)
- Jika kanal sibuk → backoff random → tunggu → throughput turun
- Dengan co-channel: AP saling mendengar → semuanya backoff
- Hasil: 10 AP di kanal yang sama = throughput tiap AP < 1/10

**Mekanisme → disconnect (hidden node problem):**
```
  AP ──── Device A
   |
   └─ Device B (tidak terlihat oleh A, tapi keduanya ke AP)
```
- A dan B transmit bersamaan → collision di AP
- AP tidak decode → tidak kirim ACK
- Device retry maksimum → 802.11 declare "link lost" → disconnect

### Masalah B: Rogue AP — Noise Floor Naik

| Kampus | Rogue AP unik |
|--------|---------------|
| Viktor | **209**       |
| Serang | 75            |
| Pusat  | 42            |

Hotspot mahasiswa (tethering HP) di Viktor sangat dominan:
- Tiap HP yang tethering = 1 AP baru di spektrum
- Pita 2.4 GHz sudah penuh → noise floor naik → RSSI efektif turun

### Masalah C: Fragmentasi SSID (Viktor: 11 varian)

**Mekanisme → disconnect saat berpindah:**
- SSID `UNPAM-VIKTOR` di lantai 1 ≠ `UNPAM MASJID` di halaman
- Device tidak bisa roaming otomatis antar SSID berbeda
- User harus disconnect manual → reconnect → re-autentikasi
- Selama proses ini: koneksi putus 10–30 detik

---

## Layer 3 — Jaringan (IP, DHCP, Routing)

### Masalah A: DHCP Pool Exhaustion

**Mekanisme → "sinyal penuh tapi tidak bisa internet":**
```
Skenario Viktor (padat):
- Pool DHCP: 192.168.3.100 – 192.168.3.200 = 101 alamat
- Mahasiswa di satu lantai: bisa >200 orang
- Tiap HP + laptop = 2 device → 400 device
- Pool habis → device baru dapat error "DHCP failed"
- Device terhubung ke AP (Layer 2 OK) tapi tidak punya IP
- Terlihat: sinyal penuh, tapi "No Internet"
```

**Memperburuk:** Lease time panjang (≥ 24 jam dari data Tahap 4)
→ IP lama tidak dilepas meski device sudah pergi → pool makin sempit

**Rekomendasi:** Lease time 4–8 jam, perbesar pool ke /22 atau /21

### Masalah B: Layer 3 Roaming antar Kampus

Jika mahasiswa berpindah dari Pusat (192.168.1.x) ke Viktor (192.168.3.x):
- IP address berubah → semua sesi TCP terputus
- Harus re-autentikasi RADIUS dari awal
- Ini normal (tidak ada solusi di PKT-level), tapi bisa dimitigasi
  dengan RADIUS yang mengenali user dan memberikan IP sticky

---

## Layer 4–7 — Sesi & Aplikasi (RADIUS Timeout)

### Masalah: RADIUS Session-Timeout & Idle-Timeout

Ini adalah **penyebab paling sering disconnect yang tidak terduga:**

```
RADIUS Access-Accept dikirim dengan atribut:
  Session-Timeout  = 3600   (1 jam)
  Idle-Timeout     = 300    (5 menit idle → disconnect)
```

**Efek nyata:**
- Mahasiswa duduk kuliah, HP di kantong 10 menit
  → Idle-Timeout 300 detik terlewati
  → AP kirim deauthentication
  → HP disconnect dari Wi-Fi
  → Mahasiswa buka HP → "connected" tapi tidak ada internet
  → Harus reconnect & re-enter password (atau captive portal muncul)

**Ini yang membuat user bilang:**
> "Wi-Fi disconnect padahal tidak kemana-mana"

**Solusi:** Set Idle-Timeout = 1800 (30 menit), Session-Timeout = 28800 (8 jam)

### Masalah: Captive Portal Timeout

Jika ada captive portal (berbeda dari WPA2-Enterprise):
- Login berlaku X menit
- Setelah expired, semua request di-redirect ke login page
- Aplikasi yang sudah terbuka (Zoom, Classroom) tidak redirect
  → terlihat freeze/hang/lag padahal internet sudah diblokir

---

## Ringkasan Penyebab vs Kampus

| Penyebab                     | Pusat | Witana | Viktor | Serang |
|------------------------------|-------|--------|--------|--------|
| RSSI kritis (fisik)          | ★★★   | ★★★    | ★★     | ★      |
| Co-channel interference      | ★★★   | ★★     | ★★★    | ★★     |
| Rogue AP noise               | ★★    | ★★     | ★★★    | ★★     |
| Fragmentasi SSID             | ★★    | ★      | ★★★    | ★      |
| DHCP exhaustion              | ★★    | ★★     | ★★★    | ★      |
| RADIUS session timeout       | ★★    | ★★     | ★★     | ★★     |

★★★ = tinggi | ★★ = sedang | ★ = rendah/tidak signifikan

---

## Mengapa Serang Paling Stabil?

Perpaduan kondisi yang mendukung:
1. Jumlah AP sedikit (38) → ruang spektrum lebih lapang per AP
2. Satu SSID enterprise → tidak ada fragmentasi → roaming mulus
3. Gedung lebih kecil → RSSI lebih tinggi (−58 dBm avg)
4. Rogue AP lebih sedikit (75 vs 209 di Viktor)

**Pelajaran**: simplisitas arsitektur + manajemen yang konsisten
> lebih menentukan kualitas Wi-Fi daripada jumlah AP yang dipasang.

---

## Rekomendasi Teknis (per temuan)

| Temuan                    | Rekomendasi                                   | Prioritas |
|---------------------------|-----------------------------------------------|-----------|
| Co-channel (Pusat)        | Paksa kanal {1, 6, 11} saja di 2.4 GHz       | TINGGI    |
| RSSI kritis (Pusat/Witana)| Tambah AP di titik blind spot, cek orientasi  | TINGGI    |
| Fragmentasi SSID (Viktor) | Konsolidasi ke maks 2 SSID per pita           | TINGGI    |
| DHCP lease panjang        | Set lease 4–8 jam, perbesar pool              | SEDANG    |
| Idle-Timeout pendek       | Set ≥ 1800 detik di atribut RADIUS            | SEDANG    |
| Rogue AP (Viktor)         | Aktifkan rogue detection di controller + edukasi | SEDANG |
| Co-channel kanal 36 Serang| Distribusi ke 36/44/149/157 sebelum user naik | RENDAH    |
