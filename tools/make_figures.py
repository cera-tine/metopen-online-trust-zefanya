# -*- coding: utf-8 -*-
"""Membuat gambar kerangka pemikiran (model konseptual) untuk mini paper."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib import font_manager

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "figures")
os.makedirs(OUT, exist_ok=True)

# Font serif agar mirip Times New Roman
for fam in ["Times New Roman", "Liberation Serif", "DejaVu Serif"]:
    try:
        font_manager.findfont(fam, fallback_to_default=False)
        plt.rcParams["font.family"] = fam
        break
    except Exception:
        continue

fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

BOX_W, BOX_H = 0.20, 0.12

boxes = {
    "OTR":  (0.14, 0.78, "Online Trust\n(OTR)"),
    "ESDQ": (0.14, 0.50, "E-Service Quality\n(ESDQ)"),
    "PSR":  (0.14, 0.22, "Perceived Security\n(PSR)"),
    "CSAT": (0.47, 0.70, "Customer\nSatisfaction\n(CSAT)"),
    "BIMG": (0.47, 0.30, "Brand Image\n(BIMG)"),
    "PINT": (0.84, 0.50, "Purchase\nIntention\n(PINT)"),
}

for key, (cx, cy, label) in boxes.items():
    box = FancyBboxPatch(
        (cx - BOX_W / 2, cy - BOX_H / 2), BOX_W, BOX_H,
        boxstyle="round,pad=0.008,rounding_size=0.012",
        linewidth=1.2, edgecolor="black", facecolor="white", zorder=3)
    ax.add_patch(box)
    ax.text(cx, cy, label, ha="center", va="center", fontsize=10.5,
            zorder=4, linespacing=1.25)

def edge(src, dst, side_src, side_dst, dx=0.0, dy=0.0):
    sx, sy, _ = boxes[src]
    tx, ty, _ = boxes[dst]
    pts = {
        "r": (sx + BOX_W / 2, sy), "l": (sx - BOX_W / 2, sy),
        "t": (sx, sy + BOX_H / 2), "b": (sx, sy - BOX_H / 2),
    }
    ptd = {
        "r": (tx + BOX_W / 2, ty), "l": (tx - BOX_W / 2, ty),
        "t": (tx, ty + BOX_H / 2), "b": (tx, ty - BOX_H / 2),
    }
    a = pts[side_src]
    b = ptd[side_dst]
    return (a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy)

def arrow(src, dst, side_src, side_dst, rad=0.0):
    a, b = edge(src, dst, side_src, side_dst)
    ar = FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12,
                         linewidth=1.2, color="black", zorder=2,
                         connectionstyle=f"arc3,rad={rad}",
                         shrinkA=1, shrinkB=1)
    ax.add_patch(ar)

arrow("OTR", "CSAT", "r", "l", rad=-0.06)
arrow("ESDQ", "CSAT", "r", "l", rad=0.08)
arrow("PSR", "CSAT", "r", "l", rad=0.22)
arrow("OTR", "BIMG", "r", "l", rad=0.22)
arrow("CSAT", "BIMG", "b", "t", rad=0.0)
arrow("CSAT", "PINT", "r", "l", rad=-0.08)
arrow("BIMG", "PINT", "r", "l", rad=0.08)
arrow("PSR", "PINT", "r", "l", rad=-0.26)

path = os.path.join(OUT, "kerangka_pemikiran.png")
fig.savefig(path, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("saved:", path)
