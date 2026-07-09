"""
Bray-Curtis Dissimilarity Index
================================
Quantifies the compositional dissimilarity between two communities
based on abundance (count) data, emphasizing dominant species.

Formula:
    BC = Σ|xi - yi| / Σ(xi + yi)

Where:
    xi = abundance of species i in community 1
    yi = abundance of species i in community 2

Range: 0 (identical abundance distribution) to 1 (completely disjoint)

Properties:
    - Metric (satisfies triangle inequality) when used as distance
    - Not a true metric on proportional data (semimetric)
    - Sensitive to abundant species; downweights rare species
    - Related to Sørensen when applied to presence-absence data

Reference:
    Bray & Curtis (1957). An ordination of the upland forest communities
    of southern Wisconsin.
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: two stream macroinvertebrate communities ─────────────────
# Abundance (individual count) per taxon at two sampling sites
taxon_names = [
    "Baetis_sp", "Ephemerella_sp", "Heptagenia_sp", "Chironomidae",
    "Simuliidae", "Hydropsychidae", "Rhyacophila_sp", "Glossosoma_sp",
    "Peltoperlidae", "Taeniopteryx_sp", "Amphinemura_sp", "Capniidae",
    "Atherix_sp", "Tipulidae", "Elmidae"
]

# Site A (riffle habitat)
site_a = np.array([120, 85, 60, 200, 45, 30, 15, 10, 8, 5, 12, 3, 2, 20, 7])
# Site B (pool habitat)
site_b = np.array([40, 30, 10, 250, 80, 55, 25, 20, 2, 1, 5, 1, 8, 35, 15])

# ── Calculation ─────────────────────────────────────────────────────────
numerator = np.abs(site_a - site_b).sum()
denominator = (site_a + site_b).sum()
BC = numerator / denominator if denominator > 0 else 0.0

# Bray-Curtis similarity (complement)
BC_sim = 1.0 - BC

# Per-taxon contributions
abs_diff = np.abs(site_a - site_b)
contributions = abs_diff / denominator  # proportional contribution to BC

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 60)
print("  Bray-Curtis Dissimilarity Index")
print("=" * 60)
print(f"  Number of taxa              : {len(taxon_names)}")
print(f"  Total abundance Site A      : {site_a.sum()}")
print(f"  Total abundance Site B      : {site_b.sum()}")
print(f"  Σ|xi - yi|                  : {numerator}")
print(f"  Σ(xi + yi)                  : {denominator}")
print("-" * 60)
print(f"  ★ Bray-Curtis dissimilarity : {BC:.4f}")
print(f"  ★ Bray-Curtis similarity    : {BC_sim:.4f}")
print("=" * 60)

# Interpretation
if BC < 0.2:
    interp = "Very similar — nearly identical abundance distributions."
elif BC < 0.4:
    interp = "Moderately similar — some differences in composition."
elif BC < 0.6:
    interp = "Moderately dissimilar — notable compositional divergence."
elif BC < 0.8:
    interp = "Dissimilar — substantial differences in abundance."
else:
    interp = "Highly dissimilar — nearly disjoint communities."
print(f"  → {interp}")

# Top contributors to dissimilarity
top_idx = np.argsort(contributions)[::-1][:5]
print(f"\n  Top 5 contributors to dissimilarity:")
for rank, idx in enumerate(top_idx, 1):
    print(f"    {rank}. {taxon_names[idx]:20s}  "
          f"|Δ|={abs_diff[idx]:4.0f}  contrib={contributions[idx]:.4f}")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Left: side-by-side abundance comparison
x = np.arange(len(taxon_names))
width = 0.35
axes[0].bar(x - width / 2, site_a, width, label="Site A (riffle)",
            color="steelblue", edgecolor="white")
axes[0].bar(x + width / 2, site_b, width, label="Site B (pool)",
            color="darkorange", edgecolor="white")
axes[0].set_xticks(x)
axes[0].set_xticklabels(taxon_names, rotation=45, ha="right", fontsize=7)
axes[0].set_ylabel("Abundance")
axes[0].set_title("Taxon Abundance at Two Sites")
axes[0].legend(fontsize=8)

# Right: dissimilarity gauge + contribution
axes[1].barh(["Bray-Curtis\nDissimilarity"], [BC], color="firebrick", height=0.35)
axes[1].barh(["Bray-Curtis\nDissimilarity"], [1 - BC], left=[BC],
             color="seagreen", height=0.35, alpha=0.5)
axes[1].set_xlim(0, 1)
axes[1].set_xlabel("Index value")
axes[1].set_title(f"BC = {BC:.4f}  (similarity = {BC_sim:.4f})")
axes[1].axvline(x=0.5, color="gray", linestyle=":", alpha=0.6)
axes[1].text(BC / 2, 0, f"{BC:.2f}", ha="center", va="center",
             fontweight="bold", color="white")

plt.tight_layout()
plt.savefig("index-bray-curtis.png", dpi=150)
plt.show()
