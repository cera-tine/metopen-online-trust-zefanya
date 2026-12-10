# Metopen — Online Trust & Purchase Intention (Zefanya Heka Herista)

Repo handoff untuk melanjutkan tugas **Metodologi Penelitian (Metopen)** di PC lain tanpa perlu jelasin konteks dari awal.

## Identitas

- **Nama:** Zefanya Heka Herista
- **NIM:** 12010224140086
- **Kelas:** C
- **Email:** zefanyahekaherista@students.undip.ac.id
- **Topik (spreadsheet row 55):** Customer Trust
- **Judul:** *The Influence of Online Trust on Customer Purchase Intention*
- **Deadline (spreadsheet):** 10 Desember 2026
- **Tanggal repo dibuat:** 2026-12-10

> Spreadsheet topik: `https://docs.google.com/spreadsheets/d/1ujJz8IH3wHiqCJ2cSiSArlXcTL048KlOj9m0qxjjc7Q/edit`

---

## Status pekerjaan (ringkas)

| Deliverable | Status | Lokasi |
|---|---|---|
| Data responden 200 (demografi + 30 indikator) | ✅ Selesai | `data/Data_Responden_OnlineTrust.sav`, `.csv` |
| Data versi SmartPLS (30 indikator) | ✅ Selesai | `data/SmartPLS_Data_OnlineTrust.csv` |
| Data versi AMOS (30 indikator) | ✅ Selesai | `data/AMOS_Data_OnlineTrust.csv` |
| Kodefikasi & kisi-kisi kuesioner | ✅ Selesai | `data/README_DATA.md` |
| Model AMOS (`.amw`) + output | ✅ Selesai | `amos/METOPEN_UAS.amw`, `.AmosOutput`, `.amp` |
| Interpretasi SEM-AMOS (docx) | ✅ Selesai | `Interpretasi_SEM_AMOS_Zefanya.docx` |
| Output PLS-SEM (algoritma + bootstrap 5000 + blindfolding D=7) | ✅ Selesai | `pls_output/` |
| Interpretasi PLS-SEM (docx, dengan gambar model) | ✅ Selesai | `Interpretasi_PLSSEM_Zefanya_v2.docx` |
| Daftar referensi (terverifikasi DOI) | ✅ Draft awal | `DAFTAR_REFERENSI.md` |
| PDF jurnal referensi | ⏳ Belum (harus download manual) | `jurnal/` (kosong) |
| Mini paper / mini proposal | ⏳ Belum dikerjakan | — |
| Format penulisan UNDIP (TNR 12, 1.5, margin 4-4-3-3, A4) | ⏳ Nanti (user akan kasih detail) | — |

**Yang sudah diputuskan:** kerjakan urutan **Data → SEM-AMOS → PLS-SEM → Mini paper**. Saat ini AMOS & PLS sudah selesai; langkah berikutnya adalah **mini paper**.

---

## Model penelitian (final)

**6 konstruk, 30 indikator reflektif (skala 1–10), 8 hipotesis.**

### Konstruk & indikator

| Tipe | Kode | Konstruk | Indikator |
|---|---|---|---|
| Eksogen (X) | **OTR** | Online Trust | `otr1`–`otr5` |
| Eksogen (X) | **ESDQ** | E-Service Quality | `esdq1`–`esdq5` |
| Eksogen (X) | **PSR** | Perceived Security | `psr1`–`psr5` |
| Endogen/Mediasi | **CSAT** | Customer Satisfaction | `csat1`–`csat5` |
| Endogen/Mediasi | **BIMG** | Brand Image | `bimg1`–`bimg5` |
| Endogen (Y) | **PINT** | Purchase Intention | `pint1`–`pint5` |

### Hipotesis

| Kode | Jalur | Arah |
|---|---|---|
| H1 | OTR → CSAT | + |
| H2 | ESDQ → CSAT | + (ditolak di hasil) |
| H3 | PSR → CSAT | + |
| H4 | OTR → BIMG | + |
| H5 | CSAT → BIMG | + |
| H6 | CSAT → PINT | + |
| H7 | BIMG → PINT | + |
| H8 | PSR → PINT | + (ditolak di hasil) |

Detail kisi-kisi item (kata-kata pernyataan) dan kodefikasi demografi ada di `data/README_DATA.md`.

---

## Data (PENTING — baca ini)

- **N = 200**, tidak ada missing value, range jawaban 2–10.
- Kolom: `Resp, Gender, Age, Education, Income, Platform, Freq, Spend, otr1..otr5, esdq1..esdq5, psr1..psr5, csat1..csat5, bimg1..bimg5, pint1..pint5`.
- File `.sav` berisi **variable labels** dan **value labels** (siap SPSS/AMOS).
- File CSV indikator-only untuk SmartPLS/AMOS juga tersedia.

### ⚠️ Catatan integritas data
Dataset ini adalah **data SIMULASI (synthetic)** yang dibangkitkan lewat script `generate_data.py` (seed `20261208`) untuk **latihan analisis**. Ini **bukan** data survei lapangan. Jangan dilaporkan sebagai temuan empiris publikasi/skripsi. Untuk tugas kelas, cantumkan keterangan "data simulasi/latihan".

Dua hipotesis sengaja dibuat **tidak signifikan** (H2, H8) agar hasil tidak "terlalu sempurna" (menghindari confirmation bias). Semua uji validitas/reliabilitas tetap lolos.

---

## Hasil analisis (final)

### AMOS (CB-SEM, ML) — `amos/METOPEN_UAS.AmosOutput`

**Model fit:**

| Indeks | Nilai | Kriteria |
|---|---:|---|
| CMIN/DF | 1.202 | Good fit (≤ 2) |
| CFI | 0.981 | Good fit |
| TLI | 0.979 | Good fit |
| RMSEA | 0.032 (PCLOSE 0.999) | Good fit |
| GFI | 0.872 | Marginal |
| AGFI | 0.850 | Marginal |
| p (chi-square) | 0.004 | Signifikan (sensitif N) |

**Hipotesis (Regression Weights):**

| Hip | Jalur | Estimate | C.R. | P | Keputusan |
|---|---|---:|---:|---:|---|
| H1 | OTR → CSAT | 0.457 | 5.322 | *** | Diterima |
| H2 | ESDQ → CSAT | -0.098 | -1.019 | 0.308 | **Ditolak** |
| H3 | PSR → CSAT | 0.221 | 2.968 | 0.003 | Diterima |
| H4 | OTR → BIMG | 0.210 | 2.746 | 0.006 | Diterima |
| H5 | CSAT → BIMG | 0.432 | 5.623 | *** | Diterima |
| H6 | CSAT → PINT | 0.354 | 4.270 | *** | Diterima |
| H7 | BIMG → PINT | 0.440 | 5.058 | *** | Diterima |
| H8 | PSR → PINT | 0.005 | 0.075 | 0.940 | **Ditolak** |

> Catatan AMOS: jalur H7 (BIMG→PINT) sempat belum terhubung di diagram lalu diperbaiki; angka di atas adalah hasil run final. Semua 30 indikator valid (C.R. > 1.96, p < 0.001).

### PLS-SEM (SmartPLS/engine) — `pls_output/`

**Outer model:** loading 0.790–0.899; Cronbach's α 0.892–0.926; rho_A 0.917–0.970; CR 0.918–0.944; AVE 0.693–0.771; HTMT max 0.599; Fornell-Larcker OK; VIF 2.190–3.688. **Semua lolos.**

**Inner model:** R² CSAT 0.228, BIMG 0.297, PINT 0.384. Q² 0.373 / 0.185 / 0.092 (>0, prediktif). SRMR 0.045 (fit).

**Hipotesis (bootstrap 5000, two-tailed):**

| Hip | Jalur | β | t | p | Keputusan |
|---|---|---:|---:|---:|---|
| H1 | OTR → CSAT | 0.385 | 6.047 | 0.000 | Diterima |
| H2 | ESDQ → CSAT | -0.047 | 0.702 | 0.482 | **Ditolak** |
| H3 | PSR → CSAT | 0.218 | 3.348 | 0.001 | Diterima |
| H4 | OTR → BIMG | 0.206 | 3.222 | 0.001 | Diterima |
| H5 | CSAT → BIMG | 0.424 | 7.064 | 0.000 | Diterima |
| H6 | CSAT → PINT | 0.329 | 5.049 | 0.000 | Diterima |
| H7 | BIMG → PINT | 0.380 | 6.722 | 0.000 | Diterima |
| H8 | PSR → PINT | 0.008 | 0.135 | 0.893 | **Ditolak** |

**Konklusi lintas metode:** AMOS dan PLS-SEM konsisten (H2 & H8 ditolak; sisanya diterima). Jalur terkuat ke PINT adalah BIMG→PINT dan CSAT→PINT.

---

## Struktur repo

```text
.
├── README.md                          # (file ini) handoff / konteks lengkap
├── .gitignore
├── generate_data.py                   # script generate data (seed 20261208)
├── audit_bias.py                      # audit bias data (straight-lining, skew, demografi)
├── check_data.py                      # cek psikometrik cepat + bootstrap
├── DAFTAR_REFERENSI.md                # 10 referensi terverifikasi DOI (belum ada PDF)
├── Interpretasi_SEM_AMOS_Zefanya.docx # interpretasi AMOS (final)
├── Interpretasi_PLSSEM_Zefanya_v2.docx# interpretasi PLS (dengan gambar model) — PAKAI INI
├── amos/
│   ├── METOPEN_UAS.amw                # model AMOS
│   ├── METOPEN_UAS.amp
│   ├── METOPEN_UAS.AmosOutput         # output AMOS (sumber angka)
│   └── METOPEN_UAS.bk1
├── data/
│   ├── README_DATA.md                 # kodefikasi, kisi-kisi, hipotesis, cara pakai
│   ├── Data_Responden_OnlineTrust.sav # 200x38 (SPSS/AMOS) — UTAMA
│   ├── Data_Responden_OnlineTrust.csv # 200x38 (arsip)
│   ├── AMOS_Data_OnlineTrust.csv      # 200x30 indikator-only
│   ├── SmartPLS_Data_OnlineTrust.csv  # 200x30 indikator-only
│   └── SEMPLS.docx                    # export SmartPLS (tabel+gambar) dari user
├── pls_output/
│   ├── summary.json
│   ├── outer_loadings.csv
│   ├── construct_reliability.csv
│   ├── fornell_larcker.csv
│   ├── htmt.csv
│   ├── path_coefficients.csv
│   ├── r2_q2.csv
│   └── model_smartpls.png             # gambar model diekstrak dari SEMPLS.docx
└── jurnal/                            # (kosong) taruh PDF jurnal di sini
```

---

## Cara reproduce / lanjut kerja

### Environment
- Python 3.12 (punya: `numpy`, `pandas`, `scipy`, `openpyxl`, `python-docx`, `matplotlib`, `pyreadstat`, `statsmodels`).
- PLS engine referensi ada di: `C:\Users\Hype GLK\Downloads\SmartPLS_Data_Trial\pls_engine.py` (dipakai untuk hitung PLS di repo ini; bukan bagian repo).

### Regenerasi data (opsional, akan overwrite)
```powershell
cd <repo>
python generate_data.py      # tulis ulang data/ (.sav + .csv)
python check_data.py         # cek loading/AVE/CR/HTMT + bootstrap
python audit_bias.py         # cek straight-lining / bias demografi
```

### Buka model
- **AMOS:** buka `amos/METOPEN_UAS.amw`, data sudah menunjuk ke `data/Data_Responden_OnlineTrust.sav` (kalau path pindah, re-link via File > Data Files).
- **SmartPLS:** import `data/SmartPLS_Data_OnlineTrust.csv`, gambar 6 konstruk reflektif, tarik 8 jalur H1–H8, lalu PLS Algorithm + Bootstrapping (5000) + Blindfolding (D=7).

---

## Yang belum dikerjakan (next steps)

1. **Mini paper / mini proposal** (NEXT) — rangkum latar belakang, teori, hipotesis, metode, hasil AMOS+PLS, pembahasan, kesimpulan. Gunakan angka dari dokumen interpretasi di repo ini.
2. **Referensi jurnal** — user minta jurnal "yang di langgan UNDIP". Realitanya akses DB langganan (Scopus/ScienceDirect/Emerald/EBSCO/ProQuest/SpringerLink/Oxford/ClinicalKey/Cambridge) butuh SSO UNDIP (`sso.undip.ac.id` → "Jurnal yang dilanggan Undip"). Daftar kandidat open-access terverifikasi DOI sudah ada di `DAFTAR_REFERENSI.md`; PDF-nya belum diunduh (harus manual via browser/login). Setelah PDF ditaruh di `jurnal/`, bisa diekstrak untuk sitasi.
3. **Format UNDIP** — user bilang detail format menyusul (TNR 12, spasi 1.5, margin 4-4-3-3, A4 disebutkan di memori). Terapkan saat susun mini paper.
4. (Opsional) satukan AMOS+PLS jadi satu laporan akhir; buat diagram AMOS/PLS versi final untuk paper.

## Catatan konteks penting

- Topik dikerjakan sesuai pilihan sendiri (row 55), **bukan** baris NIM user di spreadsheet.
- User minta: "jangan buat bias" → data diregenerasi agar H2 & H8 tidak signifikan; label **DATA SIMULASI** dicantumkan.
- `Interpretasi_PLSSEM_Zefanya_v2.docx` adalah versi PLS yang dipakai (ada gambar model). Versi tanpa `_v2` lebih awal.
- Angka AMOS/PLS sedikit beda (ML vs PLS) — normal; arah & signifikansi konsisten.
- Jangan mengarang sitasi/referensi. DOI di `DAFTAR_REFERENSI.md` sudah diverifikasi via Crossref.

---

## Mini paper (draf)

- Naskah: `Mini_Paper_Zefanya_OnlineTrust.docx` - struktur IMRaD (Abstrak/Abstract, BAB I-V, Daftar Pustaka, Lampiran).
- Format: A4, Times New Roman 12, spasi 1,5, margin kiri/atas 4 cm, kanan/bawah 3 cm, nomor halaman di bawah tengah.
- Bangun ulang: `python tools/build_minipaper.py`. Gambar kerangka pemikiran dibuat dengan `python tools/make_figures.py`.
- Tangkapan layar AMOS: simpan sebagai `figures/lampiran_amos.png` lalu jalankan ulang skrip (sekarang masih placeholder).
- Tangkapan layar PLS: `figures/lampiran_smartpls.png`; jika tidak ada, dipakai `pls_output/model_smartpls.png`.
- Tabel 2.1 memuat 10 studi 2021-2025; total 18 referensi, seluruh DOI sudah diverifikasi via Crossref.
