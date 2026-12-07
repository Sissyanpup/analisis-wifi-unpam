# Ringkasan — UNPAM Serang

Rangkuman temuan survei Wi-Fi UNPAM Serang, disusun per tahap sesuai metodologi di `../Lembar Lapangan Survei Jaringan Wi-Fi Gedung Kampus.pdf`.

**Lingkup data**: Gedung A, B, C (Lantai 1, 3, 4). Pengukuran 16 November 2026.

---

## Tahap 1 — Inspeksi Fisik & Perangkat Keras
**Folder**: `Tahap 1/`

Folder `Tahap 1/Lantai 1-4/` saat ini **berisi file `.wfplan`** (`Lantai 1 unpam serang.wfplan`, `Lantai 3 unpam serang.wfplan`, `Lantai 4.wfplan`) — file ini **sebenarnya proyek NetSpot/Heatmap (Tahap 3)**, bukan inventaris fisik Tahap 1. Lantai 2 kosong.

**Catatan penempatan**: file `.wfplan` seharusnya dipindahkan ke folder `Heatmap/` agar konsisten dengan kampus lain. Folder `Heatmap/` di UNPAM Serang saat ini kosong.

**Status Tahap 1**: **belum ada data inspeksi fisik** (inventaris AP, switch, kabel, interferensi). Perlu pengambilan ulang.

---

## Tahap 2 — Analisis Spektrum (WiFiman)
**Folder**: `Tahap 2/Gedung A, B, C/Lantai 1, 3, 4/`

Ringkasan agregat seluruh scan (file xlsx):

| Metrik | Nilai |
|---|---|
| Entri AP terdeteksi (semua SSID) | **318** |
| AP dengan SSID kampus | **38** (38 BSSID unik) |
| SSID resmi kampus terdeteksi | `Kampus-Mahasiswa` (36), `WIFI_UNPAM_LT6` (2) |
| SSID asing/rogue unik | **75** |
| RSSI rata-rata AP kampus | **−58,1 dBm** (min −78,5, maks −48,8) ← **terbaik di antara 4 kampus** |
| Sehat (> −65 dBm) / Sedang / **Kritis (≤ −75)** | **35** / 1 / **2** |
| Pita yang terekam | mayoritas **5 GHz kanal 36** (14 AP) + 149 (1 AP); 2.4 GHz sampel sangat sedikit |

**Temuan penting:**
- **RSSI terbaik di antara 4 kampus**: 92% sehat (35/38), hanya 5% kritis. Avg −58,1 dBm masuk zona sehat.
- **Jumlah AP kampus paling sedikit** (38 BSSID) — konsisten dengan gedung yang lebih kecil dibanding Pusat/Viktor.
- **Satu SSID resmi dominan** (`Kampus-Mahasiswa` WPA2 Enterprise) — paling rapi di antara 4 kampus.
- **Konsentrasi di kanal 36** (5 GHz): 14 AP di kanal yang sama di lantai yang sama → **indikasi co-channel interference potensial** meski RSSI masih bagus. Kanal 149–161 nyaris tidak terpakai.
- **Rogue AP tinggi** (75 SSID asing unik) — perlu dipantau meski infrastruktur kampus sendiri bagus.
- **Catatan data**: sheet xlsx Gedung C mencampur format Indonesia (`Kanal`) dan Inggris (`Channel`) dengan beberapa sel terformat sebagai tanggal — perlu pembersihan data sebelum analisis mendalam.

---

## Tahap 3 — Heatmap (NetSpot)
**Folder**: `Heatmap/` (kosong) — file tersimpan di `Tahap 1/Lantai 1/3/4/`

File `.wfplan` tersedia untuk 3 lantai (Lantai 1, 3, 4). Lantai 2 tidak ada.

**Rekomendasi**: 
1. Pindahkan file `.wfplan` dari `Tahap 1/` ke `Heatmap/`.
2. Ekspor heatmap PNG + daftar blind spot per lantai.

**Status**: data ada tapi salah folder; perlu pengorganisasian ulang dan ekspor visualisasi.

---

## Tahap 4 — Pengujian Logis & Mobilitas (CMD)
**Folder**: *(tidak ada)*

Folder Tahap 4 **tidak tersedia** di UNPAM Serang. Tidak ada docx rekap DHCP/roaming.

**Status**: **data hilang** — perlu pengujian CMD (DHCP lease, ping -t roaming, "sinyal penuh tanpa koneksi") untuk melengkapi analisis.

---

## Tahap 5 — Beban Jaringan & QoS (Speedtest)
**Folder**: `Tahap 5/`

16 screenshot Speedtest terstruktur per lokasi (3 ulangan per lokasi, sesuai metodologi Tabel A: Ulangan 1–3):

| Lokasi | Jumlah tes |
|---|---|
| Pintu masuk Gedung B | 3 test + 1 "test streaming_" |
| Gedung C, Lab Kimia-Biologi-Elektro | 3 test |
| Gedung B Lt. 2, Kaprodi Akuntansi | 3 test |
| Aula Gedung A | 3 test |
| Gedung A Lt. 3, Ruang Pimpinan/Toilet | 3 screenshot (Android) |

**Format penyajian paling disiplin** di antara 4 kampus: tiap lokasi punya 3 ulangan (`test1.png`, `test2.png`, `test3.png`) sesuai aturan metodologi "3 ulangan per sesi".

**Catatan**: tidak ada pembedaan sesi sepi vs ramai dari nama file — perlu konfirmasi apakah tes dilakukan di satu sesi saja atau pembedaan tidak dicatat. Juga tidak ada pembedaan tier (Gold/Silver) seperti di Pusat.

---

## Kesimpulan Sementara — UNPAM Serang

1. **Kualitas sinyal terbaik di antara 4 kampus**: 92% pengukuran sehat, hanya 5% kritis. Avg −58,1 dBm. Infrastruktur yang ada sudah efektif.
2. **Arsitektur SSID paling rapi**: satu SSID enterprise (`Kampus-Mahasiswa`) → model yang bisa ditiru kampus lain.
3. **Risiko co-channel di 5 GHz**: 14 AP di kanal 36 yang sama. Meski RSSI bagus sekarang, saat densitas pengguna naik, kemungkinan degradasi throughput — rekomendasi: distribusi ke kanal 36/44/149/157/161.
4. **Data tidak lengkap**: 
   - **Tahap 1 kosong** (file di folder Tahap 1 sebenarnya milik Tahap 3)
   - **Tahap 4 hilang total** (tidak ada rekap DHCP/roaming)
   - **Tahap 3** salah folder; Lantai 2 tidak diukur
   - **Tahap 5** tidak membedakan sepi/ramai dari nama file
5. **Tahap 5 paling disiplin metodologi**: 3 ulangan per lokasi sesuai prosedur. Format ini sebaiknya diadopsi kampus lain.
6. **Untuk presentasi**: UNPAM Serang berperan sebagai **pembanding/benchmark positif** — infrastruktur kecil dengan performa baik; pelajaran untuk kampus lain.

---

## Keterbatasan Data — UNPAM Serang

### Keterbatasan Metodologis (berlaku lintas tahap)
- **Tidak ada catatan batas cakupan**: survei mencakup Lantai 1, 3, 4 — tidak ada keterangan mengapa Lantai 2 tidak diukur (tidak sempat, akses terbatas, atau memang tidak ada lantai 2?).
- **Jadwal akademik padat**: survei satu sesi (16 Nov 2026); kemungkinan ada ruangan atau koridor yang terlewat tanpa keterangan.

### Keterbatasan per Tahap
| Tahap | Keterbatasan Spesifik |
|---|---|
| T1 | Kosong total — file yang ada di folder `Tahap 1/` sebenarnya milik Tahap 3 (`.wfplan`) |
| T1 | Jika survei ulang: sketsa denah perlu skala dan kompas; foto AP harus cukup dekat agar merek/seri terbaca |
| T2 | Data xlsx ada (3 gedung, Lt 1,3,4), tapi tidak ada log titik mana yang diukur; 2.4 GHz sangat sedikit terwakili |
| T3 | 3 file `.wfplan` ada tapi salah folder; belum diekspor PNG; Lantai 2 tidak ada sama sekali |
| T4 | **Hilang total** — tidak ada rekap DHCP/roaming untuk Serang |
| T5 | Paling disiplin (3 ulangan per lokasi) tapi nama file tidak membedakan kondisi sepi/ramai secara eksplisit |
