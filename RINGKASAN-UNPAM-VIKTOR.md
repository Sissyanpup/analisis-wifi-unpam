# Ringkasan — UNPAM Viktor

Rangkuman temuan survei Wi-Fi UNPAM Viktor, disusun per tahap sesuai metodologi di `../Lembar Lapangan Survei Jaringan Wi-Fi Gedung Kampus.pdf`.

**Lingkup data**: Gedung A (Lt. 1, 2, 7), Gedung B (Basement, Lt. 1, 6), Gedung C (Lab Lt. 8, Perpustakaan Lt. 9). Dua sesi pengambilan: `Day 0 - Simulasi` (persiapan) dan **`Day 1 - 3 Nov 2026`** (data utama).

---

## Tahap 1 — Inspeksi Fisik & Perangkat Keras
**Folder**: `Day 1 - 3 Nov 2026/Tahap 1/`

Inventaris paling lengkap di antara semua kampus. Total **127 foto** AP/CCTV/Switch/Penghalang di 8 lokasi:

| Lokasi | Jumlah foto |
|---|---|
| Gedung A Lantai 1 | 25 |
| Gedung A Lantai 2 | 26 |
| Gedung A Lantai 7 | 25 |
| Gedung B Basement | 16 |
| Gedung B Lantai 1 | 7 |
| Gedung B Lantai 6 | 16 |
| Gedung C Lab Lt. 8 | 4 |
| Gedung C Perpustakaan Lt. 9 | 8 |

Konvensi penamaan foto sudah konsisten: `Ap <n> Lantai <N>.jpg`, `CCTV <n> Lantai <N>.jpg`, `Penghalang <n> Lantai <N>.jpg`, `Switch <n> Lantai <N>.jpg`. Format ini bagus untuk tabulasi.

**Status**: data sangat kaya, siap diubah menjadi tabel inventaris AP (Tabel A) dan switch (Tabel B) sesuai Lembar 1 metodologi.

---

## Tahap 2 — Analisis Spektrum (WiFiman)
**Folder**: `Day 1 - 3 Nov 2026/Tahap 2/Gedung A, B, C/`

Ringkasan agregat seluruh scan (file xlsx):

| Metrik | Nilai |
|---|---|
| Entri AP terdeteksi (semua SSID) | **819** (paling padat dari 4 kampus) |
| AP dengan SSID kampus | **314** (160 BSSID unik) |
| SSID resmi kampus terdeteksi | `UNPAM VIKTOR` (265), `Kampus-Mahasiswa` (28), `LOKET UNPAM` (8), `LSP UNPAM` (3), `BPRSS UNPAM`, `UNPAM MASJID`, `UNPAM GEDUNG C`, `BPR UNPAM`, `UNPAM LT.2 I` |
| SSID asing/rogue unik | **209** (tertinggi — area padat tethering/perangkat tamu) |
| RSSI rata-rata AP kampus | **−73,5 dBm** (min −98, maks −44) |
| Sehat (> −65 dBm) / Sedang / **Kritis (≤ −75)** | 83 / 85 / **146** |
| Pita yang terekam | **5 GHz saja** (kanal 36, 52, 60, 64, 149, 153, 157, 161) |

**Temuan penting:**
- **Infrastruktur terbesar**: 160 BSSID unik AP kampus — ini kampus dengan jumlah AP terbanyak yang terdeteksi.
- **Fragmentasi SSID parah**: 11 varian SSID kampus (UNPAM VIKTOR, LOKET UNPAM, LSP UNPAM, BPRSS UNPAM, BPR UNPAM, UNPAM MASJID, UNPAM GEDUNG C, UNPAM LT.2, dll). Tidak ada hierarki yang jelas — campuran SSID departemen/unit/lokasi. Rekomendasi: audit dan standardisasi.
- **46% RSSI kritis** — lebih baik dari Pusat/Witana (55%) tapi masih tinggi untuk kampus dengan densitas AP paling tinggi. Ini **indikasi kuat tabrakan co-channel di 5 GHz**: terlalu banyak AP di kanal yang sama menyebabkan interferensi antar-AP kampus sendiri.
- **Hanya 5 GHz terekam** — tidak ada data 2.4 GHz di scan ini. Perlu scan tambahan atau konfirmasi apakah AP kampus hanya menyiarkan 5 GHz.
- **Densitas rogue AP tertinggi** (209 SSID asing unik) — konsisten dengan kampus padat populasi/pengguna.

---

## Tahap 3 — Heatmap (NetSpot)
**Folder**: `Heatmap/`

Tersedia 6 proyek NetSpot:
- `VA_1_AP.wfplan` — Viktor A Lantai 1 (dengan AP)
- `VA_2_AP.wfplan` — Viktor A Lantai 2
- `VA_7_AP.wfplan` — Viktor A Lantai 7
- `VB_1.wfplan` — Viktor B Lantai 1
- `VB_6_AP.wfplan` — Viktor B Lantai 6
- `VC_perpus_AP.wfplan` — Viktor C Perpustakaan

Cakupan heatmap paling lengkap (6 lantai — cocok dengan cakupan Tahap 1). **Rekomendasi**: ekspor PNG + anotasi blind spot untuk setiap lantai.

**Status**: data proyek lengkap, perlu ekspor visualisasi + daftar blind spot.

---

## Tahap 4 — Pengujian Logis & Mobilitas (CMD)
**Folder**: `Day 1 - 3 Nov 2026/Tahap 4/VIKTOR.docx`

Dokumen `VIKTOR.docx` berisi **4 screenshot** CMD untuk lokasi:
- Gedung C Lab Lantai 8
- Gedung C Lantai 10 Perpustakaan

Cakupan paling sempit (hanya 2 titik di Gedung C) — padahal Tahap 2 mencakup Gedung A & B juga. **Rekomendasi**: tambah pengujian DHCP/roaming di Gedung A dan B.

**Status**: data parsial; angka harus diekstrak manual dari gambar.

---

## Tahap 5 — Beban Jaringan & QoS (Speedtest)
**Folder**: `Day 1 - 3 Nov 2026/Tahap 5/`

11 screenshot Speedtest, semuanya **tier Gold**. Cakupan 3 gedung × beberapa lantai:

| Lokasi | Kondisi |
|---|---|
| Lobby Gedung A Lt. 1 | sepi (×2) |
| Gedung A Lt. 4 depan lift | sepi |
| Gedung A Lt. 7 depan lift / depan R.705 | sepi + agak ramai |
| Lobby Gedung B Lt. 1 | ramai |
| Gedung B Lt. 7 depan lift | agak ramai |
| Gedung C Lt. 8 koridor / lobby lab | sepi (×2) |
| Gedung C Lt. 4 depan ruang dosen PGSD | ramai |
| Gedung C Lt. 9 lobby perpustakaan | sepi |

Cakupan ramai vs sepi bagus — bisa untuk perbandingan.

**Belum disaring**: angka Ping/Jitter/Download/Upload per screenshot.

---

## Kesimpulan Sementara — UNPAM Viktor

1. **Kampus dengan infrastruktur AP terbesar** (160 BSSID, 819 scan entries) **tetapi 46% RSSI kritis** — paradoks khas tabrakan co-channel dan over-deployment. Banyak AP tidak selalu berarti sinyal baik.
2. **Fragmentasi SSID ekstrem** (11 varian SSID kampus): tiap unit/departemen tampaknya memasang AP sendiri. Perlu konsolidasi ke SSID tunggal (atau maksimal 2: publik + enterprise) agar handoff mulus.
3. **Data Tahap 1 paling lengkap** di antara semua kampus — ini aset penting; harus digunakan untuk menganotasi penyebab blind spot di Tahap 3.
4. **Tahap 4 terlalu sempit** (hanya 2 titik di Gedung C) — tidak merepresentasikan skala infrastruktur Viktor. Perlu uji DHCP/roaming di Gedung A dan B.
5. **Densitas rogue AP tertinggi** → pertimbangkan edukasi mahasiswa tentang risiko tethering/rogue AP, atau aktifkan rogue AP detection di controller.
6. **Hanya 5 GHz terekam** di Tahap 2 → perlu konfirmasi strategi pita (dual-band atau 5 GHz-only).

---

## Keterbatasan Data — UNPAM Viktor

### Keterbatasan Metodologis (berlaku lintas tahap)
- **Tidak ada catatan batas cakupan**: meski data Tahap 1 paling lengkap (127 foto), tidak ada catatan lantai atau area mana yang belum sempat difoto. Tahap 2 dan 4 tidak mencatat titik mana yang dilewati.
- **Foto AP dari jarak jauh**: sebagian foto AP/router diambil terlalu jauh sehingga merek dan seri tidak terbaca jelas — perlu konfirmasi ke admin jaringan untuk melengkapi kolom inventaris.
- **Jadwal akademik padat**: survei satu sesi (3 Nov 2026); Viktor adalah kampus terbesar (8 lokasi, 9 lantai) sehingga potensi area terlewat paling tinggi di antara 4 kampus.

### Keterbatasan per Tahap
| Tahap | Keterbatasan Spesifik |
|---|---|
| T1 | Terlengkap (127 foto), tapi foto jarak jauh → merek/seri sebagian tidak terbaca |
| T1 | Tidak ada denah berskala → posisi AP di heatmap bersifat estimasi |
| T2 | 819 entri AP tersedia, tapi kolom Band 2.4 GHz corrupt di Excel; tidak ada log titik ukur per lantai |
| T3 | 6 file `.wfplan` tersedia (Gdg A,B,C) tapi belum diekspor PNG; area kosong belum tentu blind spot |
| T4 | Hanya 2 titik uji di Gedung C — tidak representatif untuk 8 lokasi; data dalam bentuk screenshot di `.docx` |
| T5 | Ada (Gold, 3 gedung, ada sepi+ramai) tapi belum dirata-rata 3 ulangan per sesi secara konsisten |
