# -*- coding: utf-8 -*-
"""Validasi psikometrik + bootstrapping untuk cek signifikansi hipotesis."""
import os
import numpy as np
import pandas as pd
from scipy import stats

CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "data", "Data_Responden_OnlineTrust.csv")

BLOCKS = {k: [f"{k.lower()}{i}" for i in range(1, 6)]
          for k in ["OTR", "ESDQ", "PSR", "CSAT", "BIMG", "PINT"]}
INNER = [("OTR", "CSAT"), ("ESDQ", "CSAT"), ("PSR", "CSAT"),
         ("OTR", "BIMG"), ("CSAT", "BIMG"),
         ("CSAT", "PINT"), ("BIMG", "PINT"), ("PSR", "PINT")]

df = pd.read_csv(CSV, sep=";")
IND = [c for v in BLOCKS.values() for c in v]
X = df[IND].values.astype(float)
n, p = X.shape
lv = list(BLOCKS)
idx = {c: i for i, c in enumerate(IND)}
bi = {k: np.array([idx[c] for c in v]) for k, v in BLOCKS.items()}
adj = np.zeros((len(lv), len(lv)))
for f, t in INNER:
    adj[lv.index(f), lv.index(t)] = 1


def fit(Xm):
    Z = (Xm - Xm.mean(0)) / Xm.std(0, ddof=1)
    nn = Xm.shape[0]
    W = {k: np.ones(len(v)) for k, v in BLOCKS.items()}
    for _ in range(300):
        S = np.column_stack([Z[:, bi[k]] @ W[k] for k in lv])
        S = (S - S.mean(0)) / S.std(0, ddof=1)
        C = np.corrcoef(S, rowvar=False)
        P = np.zeros_like(S)
        for j, k in enumerate(lv):
            nb = [m for m in range(len(lv)) if adj[m, j] or adj[j, m]]
            if not nb:
                P[:, j] = S[:, j]
                continue
            acc = np.zeros(nn)
            for m in nb:
                others = [q for q in nb if q != m]
                if not others:
                    e = C[j, m]
                else:
                    A = np.column_stack([np.ones(nn)] + [S[:, q] for q in others])
                    b, *_ = np.linalg.lstsq(A, S[:, m], rcond=None)
                    e = b[1 + others.index(j)] if j in others else C[j, m]
                acc += e * S[:, m]
            P[:, j] = acc
        Wn = {}
        for k in lv:
            w = (Z[:, bi[k]].T @ P[:, lv.index(k)]) / nn
            if w.sum() < 0:
                w = -w
            Wn[k] = w
        d = max(np.linalg.norm(W[k] - Wn[k]) / max(np.linalg.norm(W[k]), 1e-12) for k in lv)
        W = Wn
        if d < 1e-7:
            break
    S = np.column_stack([Z[:, bi[k]] @ W[k] for k in lv])
    S = (S - S.mean(0)) / S.std(0, ddof=1)
    return Z, S


Z, S = fit(X)

print("=== RELIABILITAS & VALIDITAS ===")
print("Konstruk  loading_range    alpha     CR    AVE")
for k in lv:
    Zb = Z[:, bi[k]]
    s = S[:, lv.index(k)]
    lam = np.array([np.corrcoef(Zb[:, i], s)[0, 1] for i in range(Zb.shape[1])])
    Ck = np.corrcoef(Zb, rowvar=False)
    kk = len(lam)
    alpha = (kk / (kk - 1)) * (1 - kk / Ck.sum())
    cr = lam.sum() ** 2 / (lam.sum() ** 2 + (1 - lam ** 2).sum())
    ave = (lam ** 2).mean()
    print(f"{k:9} {lam.min():.3f}-{lam.max():.3f}  {alpha:7.3f} {cr:6.3f} {ave:6.3f}")

C = np.corrcoef(S, rowvar=False)
fl = pd.DataFrame(C, index=lv, columns=lv)
for k in lv:
    Zb = Z[:, bi[k]]
    s = S[:, lv.index(k)]
    lam = np.array([np.corrcoef(Zb[:, i], s)[0, 1] for i in range(Zb.shape[1])])
    fl.loc[k, k] = np.sqrt((lam ** 2).mean())
print("\n=== FORNELL-LARCKER ===")
print(fl.round(3).to_string())

Ci = np.corrcoef(Z, rowvar=False)
ht = pd.DataFrame(index=lv, columns=lv, dtype=float)
for i, a in enumerate(lv):
    for j, b in enumerate(lv):
        if i == j:
            continue
        if j < i:
            ht.loc[a, b] = ht.loc[b, a]
            continue
        h = [abs(Ci[idx[x], idx[y]]) for x in BLOCKS[a] for y in BLOCKS[b]]
        ma = [abs(Ci[idx[x], idx[y]]) for x in BLOCKS[a] for y in BLOCKS[a] if x != y]
        mb = [abs(Ci[idx[x], idx[y]]) for x in BLOCKS[b] for y in BLOCKS[b] if x != y]
        ht.loc[a, b] = np.mean(h) / np.sqrt(np.mean(ma) * np.mean(mb))
mx = max(ht.loc[a, b] for i, a in enumerate(lv) for j, b in enumerate(lv) if j < i)
print("\n=== HTMT ===")
print(ht.round(3).to_string())
print(f"HTMT max = {mx:.3f}  ({'OK' if mx < 0.85 else 'MASALAH'})")


def betas(Sm):
    out = {}
    for f, t in INNER:
        preds = [a for a, b in INNER if b == t]
        y = Sm[:, lv.index(t)]
        Xp = np.column_stack([Sm[:, lv.index(a)] for a in preds])
        A = np.column_stack([np.ones(Sm.shape[0]), Xp])
        bb, *_ = np.linalg.lstsq(A, y, rcond=None)
        out[(f, t)] = bb[1 + preds.index(f)]
    return out


b0 = betas(S)
rng = np.random.default_rng(20261208)
boot = {k: [] for k in INNER}
for _ in range(2000):
    ii = rng.integers(0, n, n)
    _, Sb = fit(X[ii])
    bb = betas(Sb)
    for k in INNER:
        boot[k].append(bb[k])

print("\n=== UJI HIPOTESIS (bootstrap 2000) ===")
print("Hip  Jalur        beta    STDEV      t       p    Keputusan")
for i, (f, t) in enumerate(INNER, 1):
    bv = np.array(boot[(f, t)])
    se = bv.std(ddof=1)
    tt = b0[(f, t)] / se
    pv = 2 * stats.norm.sf(abs(tt))
    dec = "Diterima" if pv < 0.05 else "DITOLAK"
    print(f"H{i}   {f}->{t:5} {b0[(f,t)]:+7.3f} {se:7.3f} {tt:7.3f} {pv:7.4f}   {dec}")

print("\n=== R2 ===")
for t in ["CSAT", "BIMG", "PINT"]:
    preds = [a for a, b in INNER if b == t]
    y = S[:, lv.index(t)]
    Xp = np.column_stack([S[:, lv.index(a)] for a in preds])
    A = np.column_stack([np.ones(n), Xp])
    bb, *_ = np.linalg.lstsq(A, y, rcond=None)
    r2 = 1 - ((y - A @ bb) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f"{t}: R2 = {r2:.3f}")
