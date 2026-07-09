"""
Importance Value Index (IVI)
============================
Combines three relative measures to rank species importance in a community:

    IV = (RA + RC + RF) / 3

Where:
    RA = Relative Abundance = (abundance of species i / total abundance) × 100
    RC = Relative Coverage  = (coverage of species i / total coverage)  × 100
    RF = Relative Frequency = (frequency of species i / total frequency) × 100

    IV ranges from 0 to 100; higher values indicate greater ecological
    dominance. The sum of IV across all species in a community = 100.

Components:
    - Abundance : number of individuals (stems, shoots)
    - Coverage  : area covered (basal area, canopy cover %, etc.)
    - Frequency : proportion of sampling units where species occurs

Reference:
    Curtis & McIntosh (1951). An upland forest continuum in the
    prairie-forest border region of Wisconsin.
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: forest stand with 8 tree species across 10 plots ────────
species_names = [
    "Quercus_alba", "Acer_rubrum", "Pinus_strobus",
    "Betula_papyrifera", "Fagus_grandifolia", "Prunus_serotina",
    "Tsuga_canadensis", "Fraxinus_americana"
]
n_species = len(species_names)

# Number of individuals (stems) per species
abundance = np.array([45, 38, 30, 22, 18, 12, 8, 5])

# Basal area coverage (m²) per species
coverage = np.array([12.5, 6.8, 15.2, 3.4, 8.1, 2.9, 5.6, 1.5])

# Number of plots (out of 10) where each species occurs
frequency = np.array([9, 8, 7, 6, 5, 4, 3, 2])
n_plots = 10

# ── Calculation ─────────────────────────────────────────────────────────
# Relative Abundance
RA = (abundance / abundance.sum()) * 100

# Relative Coverage (basal area)
RC = (coverage / coverage.sum()) * 100

# Relative Frequency
RF = (frequency / frequency.sum()) * 100

# Importance Value
IV = (RA + RC + RF) / 3.0

# Sort by IV descending
sort_idx = np.argsort(IV)[::-1]

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 72)
print("  Importance Value Index (IVI)")
print("=" * 72)
print(f"  {'Species':<22s} {'Abund':>6s} {'Cover':>6s} {'Freq':>5s} "
      f"{'RA':>6s} {'RC':>6s} {'RF':>6s} {'IV':>6s}")
print("-" * 72)
for i in sort_idx:
    print(f"  {species_names[i]:<22s} {abundance[i]:>6d} {coverage[i]:>6.1f} "
          f"{frequency[i]:>5d} {RA[i]:>6.2f} {RC[i]:>6.2f} "
          f"{RF[i]:>6.2f} {IV[i]:>6.2f}")
print("-" * 72)
print(f"  {'Total':<22s} {abundance.sum():>6d} {coverage.sum():>6.1f} "
      f"{frequency.sum():>5d} {RA.sum():>6.2f} {RC.sum():>6.2f} "
      f"{RF.sum():>6.2f} {IV.sum():>6.2f}")
print("=" * 72)

# Dominant species
dominant = species_names[sort_idx[0]]
print(f"\n  ★ Dominant species : {dominant} (IV = {IV[sort_idx[0]]:.2f})")
print(f"  ★ Subdominant      : {species_names[sort_idx[1]]} (IV = {IV[sort_idx[1]]:.2f})")

# Interpretation of dominant
dom_iv = IV[sort_idx[0]]
if dom_iv > 30:
    interp = "Strong dominance — community structured by a single key species."
elif dom_iv > 20:
    interp = "Moderate dominance — one species notably more important."
else:
    interp = "Low dominance — importance distributed across multiple species."
print(f"  → {interp}")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# Left: stacked bar of RA, RC, RF contributions
sorted_names = [species_names[i] for i in sort_idx]
sorted_RA = RA[sort_idx]
sorted_RC = RC[sort_idx]
sorted_RF = RF[sort_idx]
sorted_IV = IV[sort_idx]

y_pos = np.arange(n_species)
axes[0].barh(y_pos, sorted_RA, color="steelblue", label="RA", edgecolor="white")
axes[0].barh(y_pos, sorted_RC, left=sorted_RA, color="seagreen",
             label="RC", edgecolor="white")
axes[0].barh(y_pos, sorted_RF, left=sorted_RA + sorted_RC,
             color="darkorange", label="RF", edgecolor="white")
axes[0].set_yticks(y_pos)
axes[0].set_yticklabels(sorted_names, fontsize=8)
axes[0].set_xlabel("Percentage contribution")
axes[0].set_title("IV Components (RA + RC + RF)")
axes[0].legend(fontsize=8)
axes[0].invert_yaxis()

# Right: IV ranking
bar_colors = ["firebrick" if iv == sorted_IV[0] else "steelblue"
              for iv in sorted_IV]
axes[1].barh(y_pos, sorted_IV, color=bar_colors, edgecolor="white")
for i, iv in enumerate(sorted_IV):
    axes[1].text(iv + 0.3, i, f"{iv:.1f}", va="center", fontsize=8)
axes[1].set_yticks(y_pos)
axes[1].set_yticklabels(sorted_names, fontsize=8)
axes[1].set_xlabel("Importance Value (IV)")
axes[1].set_title("Species Importance Value Ranking")
axes[1].invert_yaxis()

plt.tight_layout()
plt.savefig("index-importance-value.png", dpi=150)
plt.show()
