"""
Sørensen Similarity Index (Dice Coefficient)
=============================================
Measures similarity between two communities based on presence-absence data.

Formula:
    S_Sorensen = 2c / (A + B)

Where:
    c = number of species shared by both communities
    A = number of species in community 1
    B = number of species in community 2

Range: 0 (completely dissimilar) to 1 (identical species composition)

Reference:
    Sørensen (1948). A method of establishing groups of equal amplitude
    in plant sociology based on similarity of species content.
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: two plant communities (presence-absence) ────────────────
# 1 = present, 0 = absent; each row = one species across both sites
species_names = [
    "Quercus_alba", "Acer_rubrum", "Pinus_strobus", "Betula_papyrifera",
    "Tsuga_canadensis", "Fagus_grandifolia", "Prunus_serotina",
    "Liriodendron_tulipifera", "Carya_ovata", "Fraxinus_americana",
    "Ulmus_americana", "Populus_tremuloides", "Juglans_nigra",
    "Sassafras_albidum", "Nyssa_sylvatica"
]

# Community 1 (upland forest)
comm1 = np.array([1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0])
# Community 2 (lowland forest)
comm2 = np.array([1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1])

# ── Calculation ─────────────────────────────────────────────────────────
A = int(comm1.sum())          # species count in community 1
B = int(comm2.sum())          # species count in community 2
c = int((comm1 & comm2).sum())  # shared species

S_sorensen = 2 * c / (A + B) if (A + B) > 0 else 0.0

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 55)
print("  Sørensen Similarity Index")
print("=" * 55)
print(f"  Species in Community 1 (A) : {A}")
print(f"  Species in Community 2 (B) : {B}")
print(f"  Shared species (c)         : {c}")
print("-" * 55)
print(f"  ★ Sørensen index           : {S_sorensen:.4f}")
print("=" * 55)

# Interpretation
if S_sorensen > 0.8:
    interp = "Very high similarity — nearly identical composition."
elif S_sorensen > 0.6:
    interp = "Moderate-high similarity — substantial overlap."
elif S_sorensen > 0.4:
    interp = "Moderate similarity — notable differences present."
elif S_sorensen > 0.2:
    interp = "Low similarity — communities differ considerably."
else:
    interp = "Very low similarity — nearly disjoint communities."
print(f"  → {interp}")

# List shared and unique species
shared_idx = np.where((comm1 & comm2) == 1)[0]
only1_idx = np.where((comm1 & ~comm2) == 1)[0]
only2_idx = np.where((~comm1 & comm2) == 1)[0]
print(f"\n  Shared species : {[species_names[i] for i in shared_idx]}")
print(f"  Only in Comm1  : {[species_names[i] for i in only1_idx]}")
print(f"  Only in Comm2  : {[species_names[i] for i in only2_idx]}")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Left: Venn-style bar chart
categories = ["Shared (c)", "Only Comm1", "Only Comm2"]
values = [c, A - c, B - c]
colors = ["seagreen", "steelblue", "darkorange"]
axes[0].bar(categories, values, color=colors, edgecolor="white")
for i, v in enumerate(values):
    axes[0].text(i, v + 0.2, str(v), ha="center", fontweight="bold")
axes[0].set_ylabel("Number of species")
axes[0].set_title("Species Overlap Between Communities")

# Right: similarity gauge
axes[1].barh(["Sørensen"], [S_sorensen], color="seagreen", height=0.4)
axes[1].barh(["Sørensen"], [1 - S_sorensen], left=[S_sorensen],
             color="lightcoral", height=0.4)
axes[1].set_xlim(0, 1)
axes[1].set_xlabel("Index value")
axes[1].set_title(f"Sørensen Similarity = {S_sorensen:.4f}")
axes[1].axvline(x=0.5, color="gray", linestyle=":", alpha=0.6)
axes[1].text(S_sorensen / 2, 0, f"{S_sorensen:.2f}", ha="center",
             va="center", fontweight="bold", color="white")

plt.tight_layout()
plt.savefig("index-sorensen.png", dpi=150)
plt.show()
