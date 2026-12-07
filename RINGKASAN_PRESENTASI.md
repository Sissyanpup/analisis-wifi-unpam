# Ringkasan Alur Presentasi — Analisis Wi-Fi 4 Kampus UNPAM
*Untuk koordinasi internal tim. Detail lengkap: `KERANGKA_PRESENTASI.md`*

---

## Pembagian Tim

| Presenter | Bagian | Slide |
|-----------|--------|-------|
| P7 | Pembuka & Penutup | 1–4, 23–25 |
| P1 | Tahap 1 — Mapping & Foto Items | 5–6 |
| P2 | Tahap 2 — Heatmap Analyzer Scan | 7–9 |
| P3 | Tahap 3 — Heatmap (NetSpot) | 10–11 |
| P4 | Tahap 4 — Logis & Roaming | 12–13 |
| P5 | Tahap 5 — Beban & QoS | 14–15 |
| P6 | Tematik & Sintesis Lintas Kampus | 16–22 |

---

## Alur Slide

**Slide 01 — Cover**
Judul, nama tim, institusi, tanggal.

**Slide 02 — Hook: Pertanyaan Pemicu**
*"Mengapa kampus dengan Access Point terbanyak justru punya sinyal terburuk?"*
Tampilkan dua kolom: Viktor (160 AP, kritis 46%) vs Serang (38 AP, kritis 5%).
Jangan dijawab dulu — biarkan menggantung sampai Slide 18.

**Slide 03 — Daftar Isi**
Alur presentasi: metodologi 5 tahap (P1–P5) → sintesis lintas kampus (P6) → rekomendasi & keterbatasan (P7).

**Slide 04 — Overview Metodologi 5 Tahap**
Peta jalan survei: Tahap 1 mapping & foto items → Tahap 2 heatmap analyzer scan → Tahap 3 heatmap sinyal → Tahap 4 CMD (ipconfig, ping) → Tahap 5 Speedtest sepi vs ramai.

---

**Slide 05 — Metodologi Tahap 1: Mapping & Foto Items** *(P1)*
Tujuan, alat (kamera, checklist), kode AP (`AP-lantai-nomor`), output: foto `_lebar` & `_close`, denah bertanda, inventaris switch/kabel/interferensi.

**Slide 06 — Temuan Tahap 1: Inventaris per Kampus** *(P1)*
Viktor paling lengkap (127 foto, 8 lokasi). Pusat & Serang kosong. Witana parsial — AP tidak terlihat secara visual, kemungkinan terpasang tersembunyi di plafon.

---

**Slide 07 — Metodologi Tahap 2: Heatmap Analyzer Scan** *(P2)*
WiFiman, titik tetap T-01/T-02/…, pita 2.4 & 5 GHz. Acuan RSSI: sehat > −65 / sedang −66 s.d. −74 / kritis −75 s.d. −85 / mati < −85 dBm.

**Slide 08 — Temuan Tahap 2a: RSSI Lintas Kampus** *(P2)*
Pusat −75,3 dBm (57% kritis) · Witana −75,1 dBm (55% kritis) · Viktor −73,5 dBm (46% kritis) · **Serang −58,1 dBm (5% kritis — terbaik)**.

**Slide 09 — Temuan Tahap 2b: Tabrakan Kanal & Rogue AP** *(P2)*
Pusat: 55% AP di kanal non-standar (kanal 2 paling dominan — 13 AP, tumpang tindih penuh dengan kanal 1 & 6). Rogue AP: Pusat 42 · Witana 70 · **Viktor 209** · Serang 75.

---

**Slide 10 — Metodologi Tahap 3: Heatmap** *(P3)*
NetSpot, titik ukur tiap 2–3 m, filter SSID resmi, threshold blind spot ≤ −80 dBm (kode BS-1, BS-2, …).

**Slide 11 — Temuan Tahap 3: Heatmap & Blind Spot** *(P3)*
Viktor & Witana: `.wfplan` siap tapi belum diekspor PNG. Serang: file salah folder. Pusat: tidak ada sama sekali. Area kosong di heatmap belum tentu blind spot — bisa jadi belum sempat diukur.

---

**Slide 12 — Metodologi Tahap 4: Pengujian Logis & Mobilitas** *(P4)*
CMD: `ipconfig /all` (DHCP lease) + `ping 8.8.8.8 -t` (roaming RTO). Indikator masalah: lease ≥ 24 jam → pool terbatas; RTO beruntun saat pindah AP.

**Slide 13 — Temuan Tahap 4: DHCP & Roaming** *(P4)*
Data Serang hilang total. Pusat/Viktor/Witana masih berupa screenshot — perlu ekstraksi manual. Viktor: 11 SSID berbeda → pindah area = re-autentikasi RADIUS → 10–30 detik tanpa internet.

---

**Slide 14 — Metodologi Tahap 5: Beban & QoS** *(P5)*
Speedtest 3 ulangan per sesi, dua kondisi: sepi vs ramai. Catat Ping, Jitter, Download, Upload. Tier Gold vs Silver.

**Slide 15 — Temuan Tahap 5: Sepi vs Ramai** *(P5)*
Ping naik tajam saat ramai → indikasi QoS/antrean. Download stabil rendah → limitasi per pengguna (bukan jaringan). Keluhan "WiFi lambat" seringkali = paket Silver 2 Mbps tidak cukup, bukan masalah infrastruktur.

---

**Slide 16 — Sintesis: "Core Bagus, RF Tidak Terstandar"** *(P6)*
Infrastruktur inti sudah modern (RADIUS terpusat, tier QoS, 1 login 4 kampus). Gap ada di lapisan RF: kanal tidak terstandar, SSID terfragmentasi, AP tanpa koordinasi.

**Slide 17 — Skala Pengguna & Kapasitas AP** *(P6)*
Hanya 1/6–1/10 mahasiswa berlangganan WiFi kampus. Viktor & Serang: kapasitas AP cukup. **Pusat satu-satunya yang kritis** — 26 AP untuk potensi 80–135 user/AP.

**Slide 18 — Paradoks Viktor** *(P6)*
*Jawaban untuk Slide 02.* Viktor 160 AP tapi 46% kritis karena: (1) AP otonom tanpa WLC → tidak ada koordinasi kanal, (2) 11 SSID terfragmentasi → roaming gagal, (3) 209 rogue AP → noise floor naik. Serang 38 AP justru 92% sehat karena 1 SSID + kanal bersih + skala kecil.

**Slide 19 — Lingkaran Setan Rogue AP** *(P6)*
WiFi berbayar → sebagian tidak subscribe → share hotspot → 209 rogue AP → interferensi naik → WiFi makin buruk → makin sedikit yang subscribe. Solusi teknis saja tidak cukup tanpa solusi kebijakan harga.

**Slide 20 — Benchmark: UNPAM Serang** *(P6)*
Serang bukan "lebih pintar" — kondisinya berbeda (lebih kecil, 1 SSID, kanal bersih). Pelajaran: simplisitas + konsistensi konfigurasi lebih menentukan dari jumlah AP. Risiko ke depan: 14 AP di kanal 36 yang sama.

**Slide 21 — Matriks Penyebab Lag & Disconnect** *(P6)*
Tabel bintang per kampus: kapasitas AP / co-channel / Silver cap / RSSI kritis / rogue AP / fragmentasi SSID / RADIUS idle-timeout / DHCP pool.

**Slide 22 — Topologi Cisco Packet Tracer** *(P6)*
Diagram arsitektur: 1 ISP → Core Router → RADIUS terpusat → 4 router kampus. Demo: ping lintas kampus, login sama di AP berbeda, simulasi DHCP penuh, ilustrasi co-channel.

---

**Slide 23 — Keterbatasan & Catatan Metodologi** *(P7)*
Survei satu sesi per kampus di tengah jadwal akademik padat. Poin utama: denah tanpa skala/kompas, foto AP terlalu jauh, tidak ada catatan batas cakupan (area mana yang dilewati), data Tahap 3 belum diekspor PNG, Tahap 4 Serang hilang total.

**Slide 24 — Rekomendasi** *(P7)*
Pusat: tambah AP (26 → 60–80), paksa kanal {1,6,11}. Viktor: pasang WLC, konsolidasi 11 SSID → 2. Witana: pindah Speedtest ke area kritis. Serang: distribusi kanal 36 (preventif). Global: RADIUS idle-timeout 1800 detik, DHCP lease 4–8 jam.

**Slide 25 — Kesimpulan** *(P7)*
*"Infrastruktur inti Wi-Fi UNPAM sudah dirancang dengan baik. Gap ada di lapisan RF: kanal tidak terstandar, SSID terfragmentasi, AP tanpa koordinasi sentral. Solusinya bukan menambah AP, tapi mengoptimalkan yang sudah ada."*
Tiga takeaway: (1) Lebih banyak AP ≠ Wi-Fi lebih baik. (2) Core bagus sudah ada. (3) Serang membuktikan 1 SSID + kanal bersih = 92% sinyal sehat.

---

*Catatan: Slide profil UNPAM dihapus karena data demografis/tier WiFi belum dikonfirmasi ke pihak kampus (hanya hasil estimasi).*

*Detail poin per slide, catatan penyampaian, dan checklist visual: lihat `KERANGKA_PRESENTASI.md`.*
*Data sumber per klaim: lihat `RANGKUMAN_KOMPREHENSIF.md` dan RINGKASAN.md tiap kampus.*
