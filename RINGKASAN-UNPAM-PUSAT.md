# Ringkasan — UNPAM Pusat (Pamulang)

Rangkuman temuan survei Wi-Fi UNPAM Pusat, disusun per tahap sesuai metodologi di `../Lembar Lapangan Survei Jaringan Wi-Fi Gedung Kampus.pdf`.

**Lingkup data**: Gedung B, C, D, E, F (fokus Lantai 4–5). Pengukuran 11 November 2026.

---

## Tahap 1 — Inspeksi Fisik & Perangkat Keras
**Folder**: `Tahap 1/`

Belum ada file di folder ini (`Tahap 1/` kosong per snapshot sekarang). Data inspeksi fisik perlu dilengkapi: inventaris AP (merek/seri/model pemasangan), skema switch & panjang kabel, serta sumber interferensi non-Wi-Fi di tiap lantai yang disurvei.

**Status**: belum ada data → perlu pengambilan ulang atau konfirmasi apakah sudah terekam di tempat lain.

---

## Tahap 2 — Analisis Spektrum (WiFiman)
**Folder**: `Tahap 2/` → `Gedung B,D,C/Gedung B,C,D/*.xlsx`, `Gedung E/*.xlsx`, `Gedung F/*.xlsx`

Ringkasan agregat seluruh scan 2.4 GHz di 5 gedung yang disurvei:

| Metrik | Nilai |
|---|---|
| Entri AP terdeteksi (semua SSID) | **99** |
| AP dengan SSID `UNPAM …` | **42** (26 BSSID unik) |
| SSID resmi kampus terdeteksi | `UNPAM LT.3/LT.4/LT.5/LT.6`, `UNPAM Lt.3/Lt.4/Lt.5`, `UNPAM PUSAT`, `UNPAM C6`, `Unpam F4`, `UNPAM F6`, `Unpam B6` |
| SSID asing/rogue unik | **42** |
| RSSI rata-rata AP kampus | **−75,3 dBm** (min −91, maks −31) |
| Sehat (> −65 dBm) / Sedang / **Kritis (≤ −75)** | 9 / 9 / **24** |
| Distribusi kanal 2.4 GHz | **18 dari 33 (55%) di luar kanal 1/6/11** |
| Lebar kanal 40 MHz di 2.4 GHz | 0 (bagus) |

**Temuan penting:**
- **Penamaan SSID tidak konsisten**: `UNPAM LT.5` vs `UNPAM Lt.5` (huruf besar/kecil) ditemukan pada BSSID berbeda — menyulitkan pemilihan AP optimal oleh perangkat dan menandakan konfigurasi AP tidak terstandar.
- **Tabrakan kanal masif di 2.4 GHz**: banyak AP kampus memakai **kanal 2, 5, 9** (non-standar). Kanal 2 paling dominan (13 kejadian) — tumpang tindih penuh dengan kanal 1 dan kanal 6.
- **RSSI memprihatinkan**: >57% pengukuran AP kampus berada di zona kritis (≤ −75 dBm). Avg −75,3 dBm menandakan posisi AP kurang menjangkau titik ukur atau terlalu jarang.

---

## Tahap 3 — Heatmap (NetSpot)
**Folder**: `Heatmap/`

Folder `Heatmap/` **masih kosong** di snapshot ini — file `.wfplan` NetSpot untuk UNPAM Pusat belum tersedia. Kampus lain (Witana, Viktor, Serang) sudah punya file proyek. Perlu pelengkapan segera agar visualisasi blind spot per lantai dapat dimasukkan ke presentasi.

**Status**: belum ada data heatmap.

---

## Tahap 4 — Pengujian Logis & Mobilitas (CMD)
**Folder**: `Tahap 4/UNPAM PUSAT.docx`

Dokumen `UNPAM PUSAT.docx` berisi **4 screenshot** CMD (DHCP/ping) untuk lokasi:
- Lantai 5 Gedung D, B, C
- Lantai 4 Gedung F

Teks paragraf dalam dokumen hanya header lokasi; nilai DHCP lease, hasil `ping -t`, RTO beruntun, dan ping tertinggi **hanya tersedia sebagai gambar** — perlu dibuka manual untuk mengekstrak angka.

**Status**: data ada tetapi perlu ekstraksi manual (angka Lease Obtained/Expires, DHCP Server, statistik ping).

---

## Tahap 5 — Beban Jaringan & QoS (Speedtest)
**Folder**: `Tahap 5/`

11 screenshot Speedtest di 4 lokasi uji dengan dua kondisi (sepi/sedang/ramai) dan dua tier akses (**Gold** dan **Silver**):

| Lokasi | Kondisi tersedia | Tier |
|---|---|---|
| Lantai 2 Gedung A depan IT Support | sedang | gold + silver |
| Perpustakaan Lantai 3 | sepi | gold + silver |
| Lantai 5 Gedung A depan R.555 / R.515 / 515–529 | sepi + ramai | gold + silver |
| Lantai 6 Gedung A depan R.661 | sepi | gold + silver |
| Aula Rektorat | sepi | silver |

Catatan khusus: ada screenshot `Lantai 5 depan 551 gagal koneksi_silver_ramai.jpg` → **indikasi gagal koneksi saat ramai di jalur Silver**. Perlu dibandingkan dengan sesi Gold di titik yang sama.

**Belum disaring**: angka Ping/Jitter/Download/Upload per screenshot → perlu rata-rata 3 ulangan per sesi untuk setiap titik.

---

## Kesimpulan Sementara — UNPAM Pusat

1. **Masalah utama = tata kanal 2.4 GHz**. 55% AP kampus memakai kanal di luar 1/6/11, sehingga tabrakan tidak dapat dihindari. Rekomendasi: audit konfigurasi kanal seluruh AP, paksa auto-channel hanya di {1, 6, 11}.
2. **RSSI zona kritis mencapai 57%** dari pengukuran AP kampus. Ini mengindikasikan kepadatan AP kurang atau penempatan tidak optimal. Rekomendasi: perbanyak titik pemasangan AP dan evaluasi material penghalang (butuh data Tahap 1 untuk konfirmasi).
3. **Penamaan SSID tidak seragam** (`UNPAM LT.5` vs `UNPAM Lt.5`) dapat menyebabkan masalah roaming dan kebingungan pengguna. Rekomendasi: konsolidasi ke satu SSID per pita atau konvensi tunggal.
4. **Data Tahap 1 dan Tahap 3 belum lengkap** — tanpa inventaris fisik dan heatmap, sulit menautkan temuan RSSI kritis ke penyebab (material/jarak AP).
5. **Layanan terdiferensiasi** (Gold vs Silver) perlu analisis lebih lanjut: screenshot gagal koneksi di tier Silver saat ramai → indikasi QoS/limitasi berdampak pada pengalaman pengguna.

---

## Keterbatasan Data — UNPAM Pusat

### Keterbatasan Metodologis (berlaku lintas tahap)
- **Tidak ada catatan batas cakupan**: tidak terdokumentasi di titik mana survei berhenti di tiap gedung/lantai dan alasannya. "Data kosong" di suatu area bisa berarti *tidak disurvei* atau *tidak sempat dicatat* — keduanya tidak bisa dibedakan dari file yang ada.
- **Jadwal akademik padat**: survei dilakukan satu sesi (11 Nov 2026) di tengah perkuliahan offline dan proyek UAS; beberapa area kemungkinan terlewat tanpa keterangan.
- **Satu sesi per kampus**: tidak merepresentasikan variasi kondisi jaringan antar reguler (pagi/siang/sore/malam).

### Keterbatasan per Tahap
| Tahap | Keterbatasan Spesifik |
|---|---|
| T1 | Kosong total — tidak ada foto AP, switch, maupun denah |
| T1 | Jika survei ulang dilakukan: sketsa denah perlu disertai skala dan orientasi kompas agar bisa didigitalisasi ke heatmap |
| T1 | Foto AP harus cukup dekat agar merek dan seri terbaca |
| T2 | Ada data xlsx (5 gedung), tapi tidak ada log titik mana yang diukur dan mana yang dilewati |
| T3 | Kosong total — tidak ada file `.wfplan`; area kosong di heatmap (jika kelak dibuat) belum tentu blind spot |
| T4 | Data ada di `.docx` sebagai screenshot — angka DHCP lease dan statistik ping belum diekstrak ke teks |
| T5 | Belum dirata-rata 3 ulangan per sesi; perlu dikonfirmasi kondisi sepi/ramai dari nama file |
