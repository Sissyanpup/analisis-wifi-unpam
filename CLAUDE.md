# CLAUDE.md — Analisis Jaringan Wi-Fi UNPAM

Panduan konteks untuk Claude saat bekerja di direktori ini. Projek ini adalah **kumpulan data lapangan survei jaringan Wi-Fi 4 kampus UNPAM** yang akan dirangkum menjadi **presentasi besar**.

## Tujuan akhir

Menghasilkan presentasi analisis komprehensif yang membandingkan kualitas, cakupan, dan beban jaringan Wi-Fi di 4 kampus UNPAM, lengkap dengan temuan masalah (blind spot, tabrakan kanal, QoS, DHCP, roaming) dan rekomendasi perbaikan.

## Sumber utama metodologi

`Lembar Lapangan Survei Jaringan Wi-Fi Gedung Kampus.pdf` adalah **rujukan metodologi** (lembar inspeksi lapangan). Semua data mentah mengikuti kerangka 5 tahap di dalamnya. Baca ulang PDF ini kapan pun ada pertanyaan tentang "apa yang seharusnya diukur di tahap X".

## 4 Kampus (lokasi)

| Folder | Kampus | Ringkasan |
|---|---|---|
| `UNPAM Pusat/` | Pusat (Pamulang) | [`UNPAM Pusat/RINGKASAN.md`](UNPAM%20Pusat/RINGKASAN.md) |
| `UNPAM Witana/` | Witana Harja | [`UNPAM Witana/RINGKASAN.md`](UNPAM%20Witana/RINGKASAN.md) |
| `UNPAM Viktor/` | Viktor | [`UNPAM Viktor/RINGKASAN.md`](UNPAM%20Viktor/RINGKASAN.md) |
| `UNPAM Serang/` | Serang | [`UNPAM Serang/RINGKASAN.md`](UNPAM%20Serang/RINGKASAN.md) |

Penamaan sudah distandarkan: `Gedung A/B/C/...`, `Lantai 1/2/.../N`, `Tahap 1-5`, `Heatmap` (semua PascalCase, tanpa spasi berlebih).

## Struktur 5 Tahap (kerangka analisis utama)

Setiap kampus mengikuti kerangka ini. Saat menganalisis, **jaga pemetaan tahap → file tetap konsisten**.

### Tahap 1 — Inspeksi Fisik & Perangkat Keras
- Inventaris AP (kode `AP-lantai-nomor`), posisi (plafon/dinding), model (Corridor/In-Room), merek & seri, Wi-Fi 5/6, material penghalang.
- Switch & kabel: kapasitas port, AP yang dilayani, panjang & kondisi kabel.
- Sumber interferensi non-Wi-Fi (microwave, CCTV nirkabel, dll).
- **Bentuk data**: foto AP (`*_lebar.jpg`, `*_close.jpg`), foto switch, foto interferensi, denah lantai bertanda.

### Tahap 2 — Analisis Spektrum (WiFiman)
- Pengukuran per titik tetap (T-01, T-02, …) di pita 2.4 GHz dan 5 GHz.
- Variabel: SSID, kanal, lebar kanal (MHz), RSSI (dBm).
- Temuan yang dicari: tabrakan kanal sama, kanal terlarang di 2.4 GHz (selain 1/6/11), lebar 40 MHz di 2.4 GHz, rogue AP, RSSI zona kritis.
- **Acuan RSSI**: −40..−65 dBm sehat; −66..−74 dBm sedang; −75..−85 dBm kritis.
- **Bentuk data**: `*.xlsx` (data mentah pindai WiFiman — kolom SSID, BSSID, Band, Kanal, Frekuensi, Lebar kanal, Keamanan, Standar, RSSI kini/rata/min/maks, Simpangan baku, Sampel, Terlihat %, Perkiraan jarak m, Capabilities).

### Tahap 3 — Heatmap (NetSpot)
- Satu proyek per lantai, titik ukur tiap 2–3 m termasuk di dalam kelas.
- Visualisasi Signal Level (RSSI), filter SSID resmi kampus, identifikasi blind spot (≤ −80 dBm → kode `BS-1`, `BS-2`, …).
- **Bentuk data**: file `*.wfplan` (proyek NetSpot) di folder `HeatMap/` atau `Heatmap/` masing-masing kampus. Nama file mencerminkan gedung-lantai (contoh `WA_1.wfplan`, `VB_6_AP.wfplan`, `Lantai 4.wfplan`).

### Tahap 4 — Pengujian Logis & Mobilitas (CMD)
- Masa sewa DHCP (`ipconfig /all` → Lease Obtained/Expires, DHCP Server, IPv4). Lease ≥ 24 jam = indikasi pool terbatas.
- Uji roaming `ping 8.8.8.8 -t` antar-AP: RTO beruntun, time tertinggi, estimasi gangguan.
- "Sinyal penuh tanpa koneksi" di area luar (parkir/taman).
- **Bentuk data**: `*.docx` rekap per kampus (`UNPAM PUSAT.docx`, `VIKTOR.docx`, `TAHAP 4 WITANA.docx`) berisi screenshot CMD dan statistik ping.

### Tahap 5 — Beban Jaringan & QoS (Speedtest)
- 3 ulangan per sesi di titik padat, dua sesi: **sepi** vs **ramai/padat**.
- Variabel: Ping, Jitter, Download, Upload. Observasi aplikasi dominan.
- **Bentuk data**: screenshot `.jpg/.png` dengan konvensi penamaan `<lokasi>-<tier>-<kondisi>.jpg`.
  - Tier langganan Speedtest/akses: **gold** / **silver**.
  - Kondisi: **sepi** / **sedang** / **ramai / rame / ramai**.
  - Contoh: `lt5 gdgA depan 555 - gold - rame.jpg`, `aula rektorat_silver_sepi.jpg`.
- Ping naik tajam saat ramai → indikasi QoS/antrean; Download stabil rendah (2–5 Mbps) → indikasi limitasi per pengguna.

## Konvensi penamaan file (patuhi saat membuat output baru)

- Foto AP: `AP-<lantai>-<no>_lebar.jpg`, `AP-<lantai>-<no>_close.jpg`
- Screenshot spektrum: `T-<no>_2.4GHz.png`, `T-<no>_5GHz.png`
- Heatmap: `HM_lantai-<n>_RSSI.png`, blind spot `HM_lantai-<n>_BS-<n>.png`
- DHCP/roaming: `DHCP_lt<n>.png`, `ROAM_<APasal>_ke_<APtujuan>_ulang<n>.png`, `ASIM_<lokasi>.png`
- Speedtest: `SPEED_<lokasi>_<sepi|padat>.png`, perbandingan `SPEED_<lokasi>_bandingan.png`

## Bentuk file & cara membacanya

- `.pdf` → `pdftotext -layout` (poppler tersedia).
- `.docx` → `unzip -p <file> word/document.xml` lalu strip tag XML. Isinya biasanya header gedung/lantai + gambar embed; **teks tersrukturnya minim** — tulisan asli ada di gambar screenshot.
- `.xlsx` → `unzip -p <file> xl/sharedStrings.xml` untuk daftar string; untuk nilai numerik parse `xl/worksheets/sheet1.xml`. **`openpyxl` belum terpasang** — pasang kalau perlu (`pip install openpyxl`).
- `.wfplan` → file proyek **NetSpot** (binary/zip-like, aplikasi desktop). Jangan coba di-render dari CLI; rujuk ke NetSpot untuk visualisasi, atau pakai screenshot `.png` turunan jika sudah diekspor.

## Pedoman kerja untuk tugas analisis

1. **Jangan mengarang angka**. Jika data tidak terbaca dari file (mis. `.wfplan` binary, foto tanpa anotasi), katakan "perlu dibuka manual di NetSpot/WiFiman" — bukan menebak RSSI.
2. **Pisahkan temuan dari dugaan**. Metodologi di PDF menekankan: tuliskan "indikasi/dugaan" sampai dikonfirmasi admin jaringan. Ikuti itu.
3. **Bandingkan lintas kampus pada variabel yang setara** (misal RSSI rata-rata per lantai, bukan membandingkan lantai yang tidak sebanding).
4. **Konsisten unit dan konvensi**: dBm untuk sinyal, Mbps untuk throughput, ms untuk ping/jitter, MHz untuk lebar kanal.
5. **Bahasa Indonesia** untuk semua deliverable analisis/presentasi. Konten lapangan dan terminologi (RSSI, kanal, roaming, QoS, DHCP) dipertahankan.
6. **Jaga mapping kampus ↔ tahap ↔ file** di setiap ringkasan. Satu klaim = satu sumber file konkret.

## Kerangka presentasi yang disarankan (titik awal)

1. Ringkasan metodologi (5 tahap, mengacu PDF).
2. Profil tiap kampus: denah, jumlah AP teridentifikasi, SSID resmi, cakupan lantai.
3. **Tahap 2 — Spektrum**: tabel tabrakan kanal, rogue AP, RSSI kritis per lantai/kampus.
4. **Tahap 3 — Heatmap**: peta per lantai + daftar blind spot (lokasi, RSSI, AP terdekat, dugaan sebab).
5. **Tahap 4 — Logis**: temuan DHCP lease panjang + statistik roaming (RTO beruntun, estimasi gangguan).
6. **Tahap 5 — Beban**: sepi vs ramai, selisih Ping/Download, indikasi QoS/limitasi.
7. **Sintesis lintas kampus**: skor komparatif + 3–5 masalah dominan.
8. **Rekomendasi**: per kampus dan global (perbaikan kanal, penambahan AP, QoS, kabel/switch).

## Catatan praktis repo

- Repo ini **bukan** git repo — tidak perlu khawatir soal commit.
- Banyak ruang kosong, folder nama ganda (`gedung A `, `gedung A/lantai 4/`) — selalu `ls`/quote path dengan cermat.
- File `.xlsx` dengan nama `Untitled spreadsheet.xlsx` / `Spreadsheet tanpa judul.xlsx` tersebar; gunakan path lengkap untuk membedakan.
