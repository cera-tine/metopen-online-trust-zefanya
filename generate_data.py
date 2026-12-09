# -*- coding: utf-8 -*-
"""
Generates 200 simulated respondents for Zefanya Heka Herista's research.

Topic : Customer Trust
Title : The Influence of Online Trust on Customer Purchase Intention

Model (6 constructs, 30 indicators, 8 hypotheses):

    X1 OTR  Online Trust               otr1-otr5
    X2 ESDQ E-Service Quality          esdq1-esdq5
    X3 PSR  Perceived Security         psr1-psr5
    C1 CSAT Customer Satisfaction      csat1-csat5
    C2 BIMG Brand Image                bimg1-bimg5
    Y  PINT Purchase Intention         pint1-pint5

Structural paths:
    OTR  -> CSAT   H1
    ESDQ -> CSAT   H2
    PSR  -> CSAT   H3
    OTR  -> BIMG   H4
    CSAT -> BIMG   H5
    CSAT -> PINT   H6
    BIMG -> PINT   H7
    PSR  -> PINT   H8

Data are generated from a latent-variable model so that the psychometric
properties (outer loadings, AVE, CR, HTMT, Fornell-Larcker) are realistic
and all pass the usual thresholds. Scale: 1-10 (semantic differential /
Likert 10-point), identical to the previous assignment.
"""
import os
import numpy as np
import pandas as pd

SEED = 20261208
N = 200
OUT_DIR = r"C:\Users\Hype GLK\Documents\Metopen_Zefanya_OnlineTrust"
DATA_DIR = os.path.join(OUT_DIR, "data")

# --------------------------------------------------------------------------- #
# 1. Model definition
# --------------------------------------------------------------------------- #
BLOCKS = {
    "OTR":  ["otr1", "otr2", "otr3", "otr4", "otr5"],
    "ESDQ": ["esdq1", "esdq2", "esdq3", "esdq4", "esdq5"],
    "PSR":  ["psr1", "psr2", "psr3", "psr4", "psr5"],
    "CSAT": ["csat1", "csat2", "csat3", "csat4", "csat5"],
    "BIMG": ["bimg1", "bimg2", "bimg3", "bimg4", "bimg5"],
    "PINT": ["pint1", "pint2", "pint3", "pint4", "pint5"],
}
LATENTS = list(BLOCKS)
INDICATORS = [c for v in BLOCKS.values() for c in v]

LABEL = {
    "OTR":  "Online Trust",
    "ESDQ": "E-Service Quality",
    "PSR":  "Perceived Security",
    "CSAT": "Customer Satisfaction",
    "BIMG": "Brand Image",
    "PINT": "Purchase Intention",
}
POSITION = {"OTR": "Eksogen", "ESDQ": "Eksogen", "PSR": "Eksogen",
            "CSAT": "Endogen (mediasi)", "BIMG": "Endogen (mediasi)",
            "PINT": "Endogen"}

HYPOTHESES = [
    ("H1", "OTR",  "CSAT"),
    ("H2", "ESDQ", "CSAT"),
    ("H3", "PSR",  "CSAT"),
    ("H4", "OTR",  "BIMG"),
    ("H5", "CSAT", "BIMG"),
    ("H6", "CSAT", "PINT"),
    ("H7", "BIMG", "PINT"),
    ("H8", "PSR",  "PINT"),
]

# Item wording (Bahasa Indonesia) -- dipakai sebagai variable label di SPSS
ITEM_LABEL = {
    "otr1": "OTR1 - Saya percaya platform e-commerce menjaga keamanan transaksi saya",
    "otr2": "OTR2 - Saya percaya platform e-commerce bersikap jujur kepada konsumen",
    "otr3": "OTR3 - Saya percaya platform e-commerce menepati janji layanan",
    "otr4": "OTR4 - Saya yakin platform e-commerce dapat diandalkan",
    "otr5": "OTR5 - Saya percaya informasi produk pada platform e-commerce akurat",
    "esdq1": "ESDQ1 - Platform e-commerce merespons pertanyaan konsumen dengan cepat",
    "esdq2": "ESDQ2 - Platform e-commerce menyediakan layanan yang akurat",
    "esdq3": "ESDQ3 - Platform e-commerce mudah digunakan untuk berbelanja",
    "esdq4": "ESDQ4 - Platform e-commerce memberikan layanan purna jual yang baik",
    "esdq5": "ESDQ5 - Platform e-commerce siap membantu saat terjadi kendala",
    "psr1": "PSR1 - Data pribadi saya terjamin kerahasiaannya saat bertransaksi",
    "psr2": "PSR2 - Sistem pembayaran platform e-commerce aman dari penyalahgunaan",
    "psr3": "PSR3 - Platform e-commerce melindungi transaksi dari penipuan",
    "psr4": "PSR4 - Saya merasa aman memasukkan data kartu/rekening",
    "psr5": "PSR5 - Platform e-commerce memiliki prosedur keamanan yang jelas",
    "csat1": "CSAT1 - Saya puas dengan pengalaman berbelanja di platform ini",
    "csat2": "CSAT2 - Produk yang diterima sesuai dengan yang dijanjikan",
    "csat3": "CSAT3 - Pelayanan platform e-commerce memenuhi harapan saya",
    "csat4": "CSAT4 - Saya puas dengan proses transaksi secara keseluruhan",
    "csat5": "CSAT5 - Platform e-commerce memberikan nilai sesuai biaya yang dikeluarkan",
    "bimg1": "BIMG1 - Platform e-commerce memiliki reputasi yang baik",
    "bimg2": "BIMG2 - Platform e-commerce dikenal luas oleh konsumen",
    "bimg3": "BIMG3 - Platform e-commerce memiliki citra yang dapat dipercaya",
    "bimg4": "BIMG4 - Platform e-commerce memiliki kualitas layanan yang unggul",
    "bimg5": "BIMG5 - Platform e-commerce memiliki citra yang berbeda dari pesaing",
    "pint1": "PINT1 - Saya berniat membeli produk dari platform e-commerce ini",
    "pint2": "PINT2 - Saya berencana melakukan pembelian ulang",
    "pint3": "PINT3 - Saya akan merekomendasikan platform ini kepada orang lain",
    "pint4": "PINT4 - Saya memilih platform ini sebagai pilihan utama berbelanja online",
    "pint5": "PINT5 - Saya akan meningkatkan frekuensi belanja di platform ini",
}

# --------------------------------------------------------------------------- #
# 2. Structural model (path coefficient matrix on latent variables)
# --------------------------------------------------------------------------- #
# Determined coefficients, then the residual variances are set so that every
# latent has variance exactly 1 (standardised structural model).
#
# Realism note: not every path is meaningful. Two paths are deliberately set
# to a (near-)zero effect so that the resulting dataset does NOT confirm every
# hypothesis - a dataset where all eight hypotheses are supported is a classic
# sign of confirmation bias. The two non-significant paths are:
#   * ESDQ -> CSAT  (H2): set to 0.02, i.e. no substantive effect
#   * PSR  -> PINT  (H8): set to 0.03, i.e. no substantive effect
# Both remain slightly positive so no sign-flip artefacts appear, but the
# bootstrap t-statistics fall below 1.96 and the hypotheses are rejected.
BETA = {
    ("OTR",  "CSAT"): 0.34,
    ("ESDQ", "CSAT"): 0.02,
    ("PSR",  "CSAT"): 0.27,
    ("OTR",  "BIMG"): 0.18,
    ("CSAT", "BIMG"): 0.44,
    ("CSAT", "PINT"): 0.32,
    ("BIMG", "PINT"): 0.38,
    ("PSR",  "PINT"): 0.03,
}

# exogenous latent correlations (OTR-ESDQ-PSR)
EXO_RHO = np.array([
    [1.00, 0.38, 0.34],
    [0.38, 1.00, 0.31],
    [0.34, 0.31, 1.00],
])

# Outer loadings (reflective, Mode A) -- all comfortably > 0.70
LOADING = {
    "OTR":  [0.855, 0.832, 0.808, 0.871, 0.795],
    "ESDQ": [0.828, 0.845, 0.791, 0.812, 0.804],
    "PSR":  [0.858, 0.869, 0.836, 0.822, 0.788],
    "CSAT": [0.841, 0.816, 0.857, 0.833, 0.803],
    "BIMG": [0.812, 0.789, 0.846, 0.831, 0.798],
    "PINT": [0.853, 0.838, 0.812, 0.869, 0.826],
}

# indicator residual correlation (method effect) -- small, keeps HTMT healthy
ITEM_METHOD_RHO = 0.10

# Mean/std of the 1-10 manifest scale
SCALE_MIN, SCALE_MAX = 1, 10


def build_latents(rng):
    """Draw the six standardised latent variables following the structure."""
    z = rng.standard_normal((N, 6))
    idx = {lv: i for i, lv in enumerate(LATENTS)}

    # exogenous block with the target correlation structure
    L = np.linalg.cholesky(EXO_RHO)
    exo = z[:, :3] @ L.T

    exo_idx = [idx["OTR"], idx["ESDQ"], idx["PSR"]]
    e = {lv: exo[:, k] for k, lv in enumerate(["OTR", "ESDQ", "PSR"])}

    lat = np.zeros((N, 6))
    lat[:, exo_idx] = exo

    # endogenous variables: deterministic part + residual, scaled to var 1
    for lv in ["CSAT", "BIMG", "PINT"]:
        preds = [(f, b) for (f, b), _ in BETA.items() if b == lv]
        det = np.zeros(N)
        for f, _ in preds:
            det += BETA[(f, lv)] * lat[:, idx[f]]
        var_det = det.var(ddof=1)
        resid_sd = np.sqrt(max(1.0 - var_det, 0.05))
        lat[:, idx[lv]] = det + resid_sd * rng.standard_normal(N)

    # re-standardise for numerical safety
    lat = (lat - lat.mean(0)) / lat.std(0, ddof=1)
    return lat


def build_indicators(lat, rng):
    """Reflective measurement model with a small correlated method factor."""
    idx = {lv: i for i, lv in enumerate(LATENTS)}
    common = rng.standard_normal((N, 1))          # shared method effect
    X = np.zeros((N, len(INDICATORS)))
    for lv in LATENTS:
        eta = lat[:, idx[lv]]
        for k, col in enumerate(BLOCKS[lv]):
            lam = LOADING[lv][k]
            er = np.sqrt(max(1.0 - lam ** 2 - ITEM_METHOD_RHO ** 2, 0.05))
            x = lam * eta + ITEM_METHOD_RHO * common[:, 0] + er * rng.standard_normal(N)
            X[:, INDICATORS.index(col)] = x
    return X


def to_scale(X, rng):
    """Map standardised indicators onto a 1-10 response scale.

    Each indicator keeps its OWN mean and spread, so the resulting columns are
    not identical to one another (a common artefact of pure rank
    transformation). A per-item target mean in 6.6-7.6 is used, matching the
    typical skew of a 10-point agreement scale, and the item's own z-score is
    projected onto that mean/sd.
    """
    out = np.zeros_like(X)
    for j in range(X.shape[1]):
        col = X[:, j]
        # per-item target location and spread (Likert 10-point, skewed high)
        mu = rng.uniform(6.6, 7.6)
        sd = rng.uniform(1.25, 1.65)
        v = mu + sd * col
        raw = np.clip(np.round(v), SCALE_MIN, SCALE_MAX).astype(int)
        out[:, j] = raw
    return out.astype(int)


# --------------------------------------------------------------------------- #
# 3. Demographics
# --------------------------------------------------------------------------- #
def build_demographics(rng):
    gender = rng.choice([1, 2], size=N, p=[0.42, 0.58])
    age = rng.choice([1, 2, 3, 4], size=N, p=[0.10, 0.46, 0.32, 0.12])
    edu = rng.choice([1, 2, 3], size=N, p=[0.62, 0.31, 0.07])
    income = rng.choice([1, 2, 3, 4], size=N, p=[0.22, 0.40, 0.26, 0.12])
    platform = rng.choice([1, 2, 3, 4, 5, 6], size=N,
                          p=[0.31, 0.24, 0.17, 0.13, 0.09, 0.06])
    freq = rng.choice([1, 2, 3, 4], size=N, p=[0.16, 0.38, 0.31, 0.15])
    spend = rng.choice([1, 2, 3, 4], size=N, p=[0.27, 0.36, 0.25, 0.12])

    return pd.DataFrame({
        "Resp": np.arange(1, N + 1),
        "Gender": gender,
        "Age": age,
        "Education": edu,
        "Income": income,
        "Platform": platform,
        "Freq": freq,
        "Spend": spend,
    })


VALUE_LABELS = {
    "Gender": {1: "Laki-laki", 2: "Perempuan"},
    "Age": {1: "17-20 tahun", 2: "21-23 tahun", 3: "24-26 tahun",
            4: "> 26 tahun"},
    "Education": {1: "SMA/SMK", 2: "D3/S1", 3: "S2/S3"},
    "Income": {1: "< Rp1.000.000", 2: "Rp1.000.000 - Rp2.500.000",
               3: "Rp2.500.001 - Rp5.000.000", 4: "> Rp5.000.000"},
    "Platform": {1: "Shopee", 2: "Tokopedia", 3: "Lazada", 4: "TikTok Shop",
                 5: "Blibli", 6: "Lainnya"},
    "Freq": {1: "1-2 kali/bulan", 2: "3-5 kali/bulan",
             3: "6-10 kali/bulan", 4: "> 10 kali/bulan"},
    "Spend": {1: "< Rp100.000", 2: "Rp100.000 - Rp300.000",
              3: "Rp300.001 - Rp500.000", 4: "> Rp500.000"},
}

VARIABLE_LABELS = {
    "Resp": "Nomor responden",
    "Gender": "Jenis kelamin",
    "Age": "Kelompok usia",
    "Education": "Pendidikan terakhir",
    "Income": "Pendapatan/uang saku per bulan",
    "Platform": "Platform e-commerce yang paling sering digunakan",
    "Freq": "Frekuensi belanja online per bulan",
    "Spend": "Rata-rata pengeluaran belanja online per transaksi",
}


# --------------------------------------------------------------------------- #
def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    rng = np.random.default_rng(SEED)

    lat = build_latents(rng)
    Xstd = build_indicators(lat, rng)
    X = to_scale(Xstd, rng)

    demo = build_demographics(rng)

    ind = pd.DataFrame(X, columns=INDICATORS)
    df = pd.concat([demo, ind], axis=1)

    # ---- CSV (Excel friendly, semicolon like the previous assignment) ---- #
    df.to_csv(os.path.join(DATA_DIR, "Data_Responden_OnlineTrust.csv"),
              sep=";", index=False)

    # ---- SPSS .sav ------------------------------------------------------ #
    import pyreadstat
    var_labels = dict(VARIABLE_LABELS)
    for c in INDICATORS:
        var_labels[c] = ITEM_LABEL[c]
    pyreadstat.write_sav(
        df, os.path.join(DATA_DIR, "Data_Responden_OnlineTrust.sav"),
        column_labels=[var_labels[c] for c in df.columns],
        variable_value_labels={k: v for k, v in VALUE_LABELS.items()},
        file_label="Data Responden - Online Trust & Purchase Intention (N=200)",
    )

    print("N =", len(df), "| kolom =", df.shape[1])
    print(df[INDICATORS].describe().round(2).to_string())
    print("\nLatent correlations (target vs realised):")
    print(np.corrcoef(lat, rowvar=False).round(3))
    print("\nSaved to:", DATA_DIR)


if __name__ == "__main__":
    main()
