"""
Jaccard Similarity Index
========================
Measures similarity between two communities based on presence-absence data.

Formula:
    J = c / (A + B - c)

Where:
    c = number of species shared by both communities
    A = number of species in community 1
    B = number of species in community 2
    A + B - c = total unique species across both communities (union)

Range: 0 (completely dissimilar) to 1 (identical species composition)

Relationship to Sørensen:  J = S / (2 - S)

Reference:
    Jaccard (1912). The distribution of the flora in the alpine zone.
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: two soil faunal communities (presence-absence) ───────────
species_names = [
    "Lumbricus_terrestris", "Aporrectodea_caliginosa", "Oniscus_asellus",
    "Porcellio_scaber", "Glomeris_marginata", "Lithobius_forficatus",
    "Geophilus_carpophagus", "Pauropus_huxleyi", "Symphyla_sp",
    "Collembola_entomobrya", "Collembola_isotomida", "Acari_oribatida",
    "Acari_gamasida", "Nematoda_bacterivore", "Nematoda_fungivore",
    "Enchytraeidae_sp", "Chilopoda_geophilomorpha", "Diplura_japygidae"
]

# Community 1 (organic-rich soil)
comm1 = np.array([1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0])
# Community 2 (mineral soil)
comm2 = np.array([1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1])

# ── Calculation ─────────────────────────────────────────────────────────
A = int(comm1.sum())             # species in community 1
B = int(comm2.sum())             # species in community 2
c = int((comm1 & comm2).sum())  # shared species
union = A + B - c                # total unique species (union)

J = c / union if union > 0 else 0.0

# Also compute Sørensen for comparison
S_sorensen = 2 * c / (A + B) if (A + B) > 0 else 0.0

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 55)
print("  Jaccard Similarity Index")
print("=" * 55)
print(f"  Species in Community 1 (A) : {A}")
print(f"  Species in Community 2 (B) : {B}")
print(f"  Shared species (c)         : {c}")
print(f"  Union (A + B - c)          : {union}")
print("-" * 55)
print(f"  ★ Jaccard index (J)        : {J:.4f}")
print(f"  Sørensen index (for ref)   : {S_sorensen:.4f}")
print(f"  J from Sørensen            : {S_sorensen / (2 - S_sorensen):.4f}")
print("=" * 55)

# Interpretation
if J > 0.75:
    interp = "Very high similarity — nearly identical composition."
elif J > 0.5:
    interp = "Moderate-high similarity — substantial overlap."
elif J > 0.25:
    interp = "Moderate similarity — notable differences."
elif J > 0.1:
    interp = "Low similarity — communities differ considerably."
else:
    interp = "Very low similarity — nearly disjoint communities."
print(f"  → {interp}")

# List species categories
shared_idx = np.where((comm1 & comm2) == 1)[0]
only1_idx = np.where((comm1 & ~comm2) == 1)[0]
only2_idx = np.where((~comm1 & comm2) == 1)[0]
print(f"\n  Shared ({c}) : {[species_names[i] for i in shared_idx]}")
print(f"  Only C1 ({A-c}) : {[species_names[i] for i in only1_idx]}")
print(f"  Only C2 ({B-c}) : {[species_names[i] for i in only2_idx]}")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Left: species breakdown
categories = ["Shared (c)", "Only Comm1", "Only Comm2"]
values = [c, A - c, B - c]
colors = ["mediumpurple", "steelblue", "darkorange"]
bars = axes[0].bar(categories, values, color=colors, edgecolor="white")
for bar, v in zip(bars, values):
    axes[0].text(bar.get_x() + bar.get_width() / 2, v + 0.2,
                 str(v), ha="center", fontweight="bold")
axes[0].set_ylabel("Number of species")
axes[0].set_title("Species Overlap (Jaccard Decomposition)")

# Right: Jaccard vs Sørensen comparison
indices = ["Jaccard", "Sørensen"]
vals = [J, S_sorensen]
bar_colors = ["mediumpurple", "seagreen"]
bars2 = axes[1].bar(indices, vals, color=bar_colors, edgecolor="white", width=0.5)
for bar, v in zip(bars2, vals):
    axes[1].text(bar.get_x() + bar.get_width() / 2, v + 0.02,
                 f"{v:.4f}", ha="center", fontweight="bold")
axes[1].set_ylim(0, 1)
axes[1].set_ylabel("Index value")
axes[1].set_title("Jaccard vs. Sørensen Comparison")
axes[1].axhline(y=0.5, color="gray", linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("index-jaccard.png", dpi=150)
plt.show()
