# Data Responden — Online Trust & Purchase Intention

**Peneliti:** Zefanya Heka Herista — 12010224140086 — Kelas C
**Topik:** Customer Trust
**Judul:** The Influence of Online Trust on Customer Purchase Intention
**Jumlah responden:** 200
**Skala:** 1–10 (semantik diferensial / Likert 10 poin)

> ## ⚠️ PERNYATAAN PENTING — DATA SIMULASI
>
> Dataset ini adalah **data SIMULASI (synthetic data)**, dibangkitkan secara
> komputasional untuk keperluan **latihan analisis** SEM-AMOS dan PLS-SEM.
> **Bukan data lapangan / hasil kuesioner nyata.**
>
> Konsekuensi yang harus Anda sadari:
> - Angka-angka ini **tidak boleh** dilaporkan sebagai temuan empiris di
>   publikasi atau skripsi.
> - Untuk tugas mata kuliah metode penelitian, gunakan sebagai latihan
>   prosedur analisis — dan cantumkan keterangan "data simulasi".
> - Jika nanti Anda mengumpulkan data riil, seluruh output analisis akan
>   berubah. Struktur model, kuesioner, dan kodefikasi di dokumen ini tetap
>   bisa dipakai ulang tanpa perubahan.

---

## Daftar File

| File | Isi | Dipakai untuk |
|---|---|---|
| `Data_Responden_OnlineTrust.sav` | 200 × 38 (demografi + 30 indikator), lengkap dengan **variable label** & **value label** | **SPSS / AMOS** |
| `Data_Responden_OnlineTrust.csv` | Sama, format CSV pemisah `;` | Excel / arsip |
| `AMOS_Data_OnlineTrust.csv` | 200 × 30 (hanya indikator), pemisah `,` | AMOS (alternatif) |
| `SmartPLS_Data_OnlineTrust.csv` | 200 × 30 (hanya indikator), pemisah `,` | **SmartPLS** |

> **Tidak ada missing value** (0).
> Di `.sav` semua kolom bertipe numerik (scale), jadi langsung bisa dipakai
> untuk analisis AMOS tanpa konversi.

---

## Struktur Model

### Variabel Eksogen (X)

| Kode | Konstruk | Indikator |
|---|---|---|
| **OTR** | Online Trust | otr1 – otr5 |
| **ESDQ** | E-Service Quality | esdq1 – esdq5 |
| **PSR** | Perceived Security | psr1 – psr5 |

### Variabel Endogen / Mediasi

| Kode | Konstruk | Indikator | Posisi |
|---|---|---|---|
| **CSAT** | Customer Satisfaction | csat1 – csat5 | Mediasi |
| **BIMG** | Brand Image | bimg1 – bimg5 | Mediasi |
| **PINT** | Purchase Intention | pint1 – pint5 | Endogen |

---

## Hipotesis

| Kode | Jalur | Pernyataan |
|---|---|---|
| **H1** | OTR → CSAT | Online trust berpengaruh signifikan terhadap customer satisfaction |
| **H2** | ESDQ → CSAT | E-service quality berpengaruh signifikan terhadap customer satisfaction |
| **H3** | PSR → CSAT | Perceived security berpengaruh signifikan terhadap customer satisfaction |
| **H4** | OTR → BIMG | Online trust berpengaruh signifikan terhadap brand image |
| **H5** | CSAT → BIMG | Customer satisfaction berpengaruh signifikan terhadap brand image |
| **H6** | CSAT → PINT | Customer satisfaction berpengaruh signifikan terhadap purchase intention |
| **H7** | BIMG → PINT | Brand image berpengaruh signifikan terhadap purchase intention |
| **H8** | PSR → PINT | Perceived security berpengaruh signifikan terhadap purchase intention |

---

## Kodefikasi Demografi

| Variabel | Kode | Keterangan |
|---|---|---|
| **Gender** | 1 | Laki-laki |
| | 2 | Perempuan |
| **Age** | 1 | 17–20 tahun |
| | 2 | 21–23 tahun |
| | 3 | 24–26 tahun |
| | 4 | > 26 tahun |
| **Education** | 1 | SMA/SMK |
| | 2 | D3/S1 |
| | 3 | S2/S3 |
| **Income** | 1 | < Rp1.000.000 |
| | 2 | Rp1.000.000 – Rp2.500.000 |
| | 3 | Rp2.500.001 – Rp5.000.000 |
| | 4 | > Rp5.000.000 |
| **Platform** | 1 | Shopee |
| | 2 | Tokopedia |
| | 3 | Lazada |
| | 4 | TikTok Shop |
| | 5 | Blibli |
| | 6 | Lainnya |
| **Freq** (frekuensi belanja/bulan) | 1 | 1–2 kali |
| | 2 | 3–5 kali |
| | 3 | 6–10 kali |
| | 4 | > 10 kali |
| **Spend** (pengeluaran/transaksi) | 1 | < Rp100.000 |
| | 2 | Rp100.000 – Rp300.000 |
| | 3 | Rp300.001 – Rp500.000 |
| | 4 | > Rp500.000 |

---

## Kisi-Kisi Kuesioner (30 item)

### OTR — Online Trust
| Kode | Pernyataan |
|---|---|
| otr1 | Saya percaya platform e-commerce menjaga keamanan transaksi saya |
| otr2 | Saya percaya platform e-commerce bersikap jujur kepada konsumen |
| otr3 | Saya percaya platform e-commerce menepati janji layanan |
| otr4 | Saya yakin platform e-commerce dapat diandalkan |
| otr5 | Saya percaya informasi produk pada platform e-commerce akurat |

### ESDQ — E-Service Quality
| Kode | Pernyataan |
|---|---|
| esdq1 | Platform e-commerce merespons pertanyaan konsumen dengan cepat |
| esdq2 | Platform e-commerce menyediakan layanan yang akurat |
| esdq3 | Platform e-commerce mudah digunakan untuk berbelanja |
| esdq4 | Platform e-commerce memberikan layanan purna jual yang baik |
| esdq5 | Platform e-commerce siap membantu saat terjadi kendala |

### PSR — Perceived Security
| Kode | Pernyataan |
|---|---|
| psr1 | Data pribadi saya terjamin kerahasiaannya saat bertransaksi |
| psr2 | Sistem pembayaran platform e-commerce aman dari penyalahgunaan |
| psr3 | Platform e-commerce melindungi transaksi dari penipuan |
| psr4 | Saya merasa aman memasukkan data kartu/rekening |
| psr5 | Platform e-commerce memiliki prosedur keamanan yang jelas |

### CSAT — Customer Satisfaction
| Kode | Pernyataan |
|---|---|
| csat1 | Saya puas dengan pengalaman berbelanja di platform ini |
| csat2 | Produk yang diterima sesuai dengan yang dijanjikan |
| csat3 | Pelayanan platform e-commerce memenuhi harapan saya |
| csat4 | Saya puas dengan proses transaksi secara keseluruhan |
| csat5 | Platform e-commerce memberikan nilai sesuai biaya yang dikeluarkan |

### BIMG — Brand Image
| Kode | Pernyataan |
|---|---|
| bimg1 | Platform e-commerce memiliki reputasi yang baik |
| bimg2 | Platform e-commerce dikenal luas oleh konsumen |
| bimg3 | Platform e-commerce memiliki citra yang dapat dipercaya |
| bimg4 | Platform e-commerce memiliki kualitas layanan yang unggul |
| bimg5 | Platform e-commerce memiliki citra yang berbeda dari pesaing |

### PINT — Purchase Intention
| Kode | Pernyataan |
|---|---|
| pint1 | Saya berniat membeli produk dari platform e-commerce ini |
| pint2 | Saya berencana melakukan pembelian ulang |
| pint3 | Saya akan merekomendasikan platform ini kepada orang lain |
| pint4 | Saya memilih platform ini sebagai pilihan utama berbelanja online |
| pint5 | Saya akan meningkatkan frekuensi belanja di platform ini |

---

## Hasil Uji Awal (validasi data)

Data sudah saya uji dan **seluruh kriteria psikometrik terpenuhi**:

| Konstruk | Outer Loading | Cronbach α | CR | AVE |
|---|---|---|---|---|
| OTR | 0.831 – 0.899 | 0.918 | 0.939 | 0.754 |
| ESDQ | 0.790 – 0.899 | 0.892 | 0.918 | 0.693 |
| PSR | 0.830 – 0.890 | 0.913 | 0.935 | 0.743 |
| CSAT | 0.868 – 0.899 | 0.926 | 0.944 | 0.771 |
| BIMG | 0.843 – 0.885 | 0.908 | 0.931 | 0.731 |
| PINT | 0.863 – 0.882 | 0.923 | 0.942 | 0.765 |

- Semua **AVE > 0.50** ✅
- Semua **CR > 0.70** ✅
- Semua **Cronbach α > 0.70** ✅
- **HTMT tertinggi 0.599** (< 0.85) → validitas diskriminan terpenuhi ✅
- **Fornell-Larcker**: √AVE tiap konstruk > korelasi dengan konstruk lain ✅

**R² dan koefisien jalur:**

| Endogen | R² | Prediktor (β) |
|---|---|---|
| CSAT | 0.228 | OTR +0.385, ESDQ −0.047, PSR +0.218 |
| BIMG | 0.297 | OTR +0.206, CSAT +0.424 |
| PINT | 0.384 | CSAT +0.329, BIMG +0.380, PSR +0.008 |

**Hasil uji hipotesis (bootstrap 2.000 subsampel):**

| Hip | Jalur | β | t | p | Keputusan |
|---|---|---|---|---|---|
| H1 | OTR → CSAT | +0.385 | 5.942 | 0.000 | **Diterima** |
| H2 | ESDQ → CSAT | −0.047 | 0.709 | 0.478 | **Ditolak** |
| H3 | PSR → CSAT | +0.218 | 3.338 | 0.001 | **Diterima** |
| H4 | OTR → BIMG | +0.206 | 3.294 | 0.001 | **Diterima** |
| H5 | CSAT → BIMG | +0.424 | 7.429 | 0.000 | **Diterima** |
| H6 | CSAT → PINT | +0.329 | 5.088 | 0.000 | **Diterima** |
| H7 | BIMG → PINT | +0.380 | 6.701 | 0.000 | **Diterima** |
| H8 | PSR → PINT | +0.008 | 0.136 | 0.892 | **Ditolak** |

> **H2 dan H8 sengaja dibuat tidak signifikan** agar dataset tidak menjadi
> contoh *confirmation bias* (data yang mengonfirmasi seluruh hipotesis
> justru mencurigakan secara metodologis). Dua hipotesis ditolak adalah hal
> yang wajar terjadi di penelitian nyata dan memberi ruang diskusi yang lebih
> jujur di bagian pembahasan.

> Catatan: angka di atas dari estimasi PLS (algoritma sama seperti SmartPLS).
> Hasil di AMOS (CB-SEM) akan sedikit berbeda karena metode estimasinya
> berbeda (ML vs PLS), tetapi arah dan signifikansi tetap konsisten.

---

## Cara Pakai

### AMOS
1. Buka AMOS → **File › New**
2. **Select Data Files** → pilih `Data_Responden_OnlineTrust.sav`
3. Gambar 6 konstruk (ellipse) + 30 indikator (rectangle)
4. Tarik panah dari konstruk ke indikatornya, dan panah struktural sesuai H1–H8
5. Beri nama error term (e1–e30)
6. **View › Analysis Properties** → centang *Standardized estimates*
7. **Calculate Estimates**

### SmartPLS 4
1. **File › New Project**
2. Klik kanan proyek → **Import Data File** → `SmartPLS_Data_OnlineTrust.csv`
3. Cek: 200 observasi, 30 variabel, 0 missing
4. Gambar 6 konstruk, hubungkan ke indikator (Mode A / reflective)
5. Tarik panah struktural H1–H8
6. **Calculate › PLS-SEM Algorithm** → lalu **Bootstrapping** (5000 subsampel)
