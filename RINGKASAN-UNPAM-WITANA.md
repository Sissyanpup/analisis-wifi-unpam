# Ringkasan — UNPAM Witana

Rangkuman temuan survei Wi-Fi UNPAM Witana Harja, disusun per tahap sesuai metodologi di `../Lembar Lapangan Survei Jaringan Wi-Fi Gedung Kampus.pdf`.

**Lingkup data**: Gedung A, B, C, D, E (Lantai 1–2), ditambah Gedung Teknik (Elektro, Fisika, Mesin) dan area dekat masjid. Pengukuran 13 November 2026.

---

## Tahap 1 — Inspeksi Fisik & Perangkat Keras
**Folder**: `Tahap 1/Gedung E/`

Baru ada inventaris untuk **Gedung E** (6 foto di Lantai 1: Access Point, CCTV, Server). Lantai 2 Gedung E masih kosong; gedung lain (A, B, C, D, Teknik) belum punya dokumentasi Tahap 1.

**Status**: data parsial, perlu pelengkapan inventaris AP/switch/kabel/interferensi untuk semua gedung yang disurvei di Tahap 2 agar temuan RSSI bisa ditautkan ke material/jarak.

---

## Tahap 2 — Analisis Spektrum (WiFiman)
**Folder**: `Tahap 2/Gedung Deket Masjid/`, `Gedung E Witana 1/`, `Gedung Lantai 2/`

Ringkasan agregat seluruh scan (file xlsx):

| Metrik | Nilai |
|---|---|
| Entri AP terdeteksi (semua SSID) | **419** |
| AP dengan SSID kampus | **201** (71 BSSID unik) |
| SSID resmi kampus terdeteksi | `UNPAM WITANA` (173), `UNPAM Gd.TEKNIK` (12), `Kampus-Mahasiswa` (16) |
| SSID asing/rogue unik | **70** |
| RSSI rata-rata AP kampus | **−75,1 dBm** (min −97, maks −31) |
| Sehat (> −65 dBm) / Sedang / **Kritis (≤ −75)** | 49 / 42 / **110** |
| Pita yang terekam | **mayoritas 5 GHz** (kanal 36, 52, 149, 153, 157, 161) |

**Temuan penting:**
- **Dua SSID resmi paralel** (`UNPAM WITANA` untuk umum dan `Kampus-Mahasiswa` WPA2 Enterprise) — pembagian ini baik untuk keamanan, tetapi perlu dicek apakah mahasiswa benar-benar diarahkan ke SSID enterprise.
- **RSSI 55% di zona kritis** (110/201 pengukuran). Avg −75,1 dBm sejajar dengan UNPAM Pusat → masalah coverage sistemik di 5 GHz.
- **5 GHz tersebar**: kanal 36/52/149/153/157/161 dipakai. Pada 5 GHz tabrakan sebenarnya tidak sekritis 2.4 GHz karena kanal tidak overlap, tapi perlu konfirmasi apakah lebar 80 MHz digunakan (yang dapat mengurangi jumlah kanal non-overlap).
- **Data 2.4 GHz tidak terekam** di xlsx yang ada — kebanyakan scan hanya menangkap 5 GHz. Perlu pengukuran ulang 2.4 GHz untuk perbandingan.

---

## Tahap 3 — Heatmap (NetSpot)
**Folder**: `Heatmap/`

Tersedia 4 proyek NetSpot:
- `WA_1.wfplan` — Witana A Lantai 1
- `WA_2.wfplan` — Witana A Lantai 2
- `WB_1_AP.wfplan` — Witana B Lantai 1 (dengan penempatan AP)
- `WB_2_AP.wfplan` — Witana B Lantai 2 (dengan penempatan AP)

File `.wfplan` adalah proyek NetSpot — perlu dibuka di aplikasi desktop untuk melihat heatmap RSSI dan blind spot. **Rekomendasi**: ekspor heatmap sebagai PNG (`HM_lantai-*_RSSI.png`) + daftar blind spot (`HM_lantai-*_BS-*.png`) untuk slide presentasi.

**Status**: data proyek lengkap untuk 4 lantai (Gedung A & B); perlu ekspor PNG + anotasi blind spot.

---

## Tahap 4 — Pengujian Logis & Mobilitas (CMD)
**Folder**: `Tahap 4/TAHAP 4 WITANA.docx`

Dokumen `TAHAP 4 WITANA.docx` berisi **8 screenshot** CMD untuk lokasi:
- Gedung B–E Lantai 1 (2 screenshot)
- Gedung B–E Lantai 2
- Gedung A Lantai 1 (2 screenshot)
- Gedung A Lantai 2

Angka DHCP lease, hasil `ping -t`, dan statistik roaming **hanya tersedia sebagai gambar** — perlu ekstraksi manual.

**Status**: data ada untuk 4 segmen lantai; perlu rekap tabel A (DHCP) dan tabel B (roaming) dari screenshot.

---

## Tahap 5 — Beban Jaringan & QoS (Speedtest)
**Folder**: `Tahap 5/`

10 screenshot Speedtest, semuanya di **tier Gold** (tidak ada tier Silver seperti di UNPAM Pusat). Pasangan sepi/ramai tersedia di 4 lokasi:

| Lokasi | Sepi | Ramai |
|---|---|---|
| Lobby Teknik Mesin | ✓ | ✓ |
| Gedung Elektro | ✓ | ✓ |
| Kantin belakang Lab Fisika | ✓ | ✓ |
| Gedung Fisika | ✓ | ✓ |

Semua di area Gedung Teknik — area akademik utama (Gedung A–E yang disurvei Tahap 2) tidak terwakili di Tahap 5.

**Belum disaring**: angka Ping/Jitter/Download/Upload per screenshot → perlu rata-rata 3 ulangan per sesi.

---

## Kesimpulan Sementara — UNPAM Witana

1. **Coverage 5 GHz lemah di titik ukur**: 55% pengukuran di zona kritis. Kemungkinan AP dipasang untuk melayani ruang internal namun titik ukur di lorong/area publik terlalu jauh dari AP terdekat.
2. **2.4 GHz nyaris tidak terdeteksi** dalam scan yang ada → entah AP kampus hanya menyiarkan 5 GHz (tidak ideal untuk perangkat lama) atau scan tidak mencakup pita 2.4 GHz. Perlu konfirmasi dari Tahap 1.
3. **Arsitektur SSID baik**: pemisahan `UNPAM WITANA` (publik) dan `Kampus-Mahasiswa` (enterprise WPA2) sudah modern. Konsistensi terbaik di antara 4 kampus.
4. **Tahap 5 tidak mencakup Gedung A–E** padahal di sanalah pengukuran Tahap 2 banyak menemukan RSSI kritis. Rekomendasi: ulang Speedtest sepi/ramai di lokasi dengan RSSI kritis untuk mengkuantifikasi dampak ke pengguna.
5. **Inventaris Tahap 1 masih sedikit** (hanya 6 foto Gedung E Lantai 1) → tidak cukup untuk menautkan temuan RSSI/heatmap ke penyebab fisik.

---

## Keterbatasan Data — UNPAM Witana

### Keterbatasan Metodologis (berlaku lintas tahap)
- **Tidak ada catatan batas cakupan**: tidak terdokumentasi lantai atau ruangan mana yang dilewati saat survei. Gedung A–D dan Teknik hanya punya data Tahap 2 tanpa penjelasan cakupan pengukuran.
- **AP tidak terlihat secara visual**: saat survei Tahap 1, sebagian besar AP tidak ditemukan di lapangan — kemungkinan terpasang tersembunyi di dalam plafon atau di ruangan terkunci. Ini sekaligus temuan: instalasi tidak terdokumentasi publik.
- **Jadwal akademik padat**: survei satu sesi (13 Nov 2026); beberapa area kemungkinan terlewat tanpa keterangan.

### Keterbatasan per Tahap
| Tahap | Keterbatasan Spesifik |
|---|---|
| T1 | Parsial: hanya 6 foto Gedung E Lantai 1; Lantai 2 & semua gedung lain kosong |
| T1 | Foto AP dari jarak jauh → merek/seri tidak terbaca; AP tidak terlihat → inventaris tidak bisa diisi |
| T1 | Sketsa denah (jika ada) perlu skala dan kompas agar bisa didigitalisasi ke heatmap |
| T2 | Ada data xlsx, tapi tidak ada log titik mana yang diukur; scan hanya menangkap 5 GHz di sebagian file — 2.4 GHz ada tapi kolom Band corrupt |
| T3 | 4 file `.wfplan` tersedia (Gdg A&B, Lt 1&2) tapi belum diekspor PNG; area kosong di heatmap belum tentu blind spot |
| T4 | Data ada di `.docx` sebagai screenshot — belum diekstrak; cakupan gedung tidak jelas |
| T5 | Hanya Gedung Teknik — tidak mencakup Gedung A–E yang justru banyak titik RSSI kritis |
