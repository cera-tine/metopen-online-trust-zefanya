# -*- coding: utf-8 -*-
"""Audit bias pada dataset responden."""
import os
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "data", "Data_Responden_OnlineTrust.csv"), sep=";")
DEMO = ["Resp", "Gender", "Age", "Education", "Income", "Platform", "Freq", "Spend"]
IND = [c for c in df.columns if c not in DEMO]
X = df[IND]

print("=== 1. CEILING EFFECT / SKEW ===")
print("Item     mean   skew  pct_10  pct_1-3")
for c in IND:
    s = X[c]
    print(f"{c:8} {s.mean():6.2f} {stats.skew(s):7.2f} {(s == 10).mean() * 100:6.1f}% {((s >= 1) & (s <= 3)).mean() * 100:7.1f}%")

print("\n=== 2. STRAIGHT-LINING ===")
sl = int((X.nunique(axis=1) == 1).sum())
print(f"Semua jawaban identik: {sl} dari 200 ({sl / 200 * 100:.1f}%)")


def maxrun(r):
    v = np.asarray(r)
    m = cur = 1
    for i in range(1, len(v)):
        cur = cur + 1 if v[i] == v[i - 1] else 1
        m = max(m, cur)
    return m


runs = X.apply(maxrun, axis=1)
print(f"Rata-rata longstring: {runs.mean():.1f} item (dari 30)")
print(f"Longstring >=15: {(runs >= 15).sum()} ({(runs >= 15).mean() * 100:.1f}%)")

print("\n=== 3. ARAH KORELASI ANTAR KONSTRUK ===")
BL = {k: [f"{k.lower()}{i}" for i in range(1, 6)]
      for k in ["OTR", "ESDQ", "PSR", "CSAT", "BIMG", "PINT"]}
sc = pd.DataFrame({k: X[v].mean(axis=1) for k, v in BL.items()})
C = sc.corr()
print(C.round(2).to_string())
neg = int((C.values[np.triu_indices(6, 1)] < 0).sum())
print(f"\nKorelasi negatif: {neg} dari 15")

print("\n=== 4. VARIANS ANTAR RESPONDEN ===")
tot = X.sum(axis=1)
print(f"Total skor: min={tot.min():.0f} max={tot.max():.0f} mean={tot.mean():.1f} sd={tot.std():.1f}")
print(f"Ekstrem tinggi (>=285/300): {(tot >= 285).sum()}")
print(f"Ekstrem rendah (<=150/300): {(tot <= 150).sum()}")

print("\n=== 5. HETEROGENEITAS DEMOGRAFI ===")
for d in ["Gender", "Age", "Education", "Income", "Platform", "Freq", "Spend"]:
    vc = df[d].value_counts().sort_index()
    print(f"{d:10}: " + "  ".join(f"{int(k)}={v}" for k, v in vc.items()))

print("\n=== 6. APAKAH SKOR BERGANTUNG PADA DEMOGRAFI? (cek bias) ===")
for d in ["Gender", "Platform", "Age"]:
    groups = [g.mean() for _, g in tot.groupby(df[d])]
    if len(groups) > 1:
        f, p = stats.f_oneway(*[g.values for _, g in tot.groupby(df[d])])
        print(f"{d:10}: F={f:6.2f} p={p:.3f} {'-> ADA perbedaan' if p < 0.05 else '-> tidak ada perbedaan'}")
