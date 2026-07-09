"""
ACE (Abundance-based Coverage Estimator) Richness Index
========================================================
Estimates total species richness from a sample by combining:
  - The number of observed rare species (abundance ≤ k, default k=10)
  - An extrapolation term based on the sample coverage of rare species

Formula:
    S_ace = S_abund + S_rare + F1 / C_rare * γ²

Where:
    S_abund  = number of abundant species (count > k)
    S_rare   = number of rare species    (count ≤ k)
    F1       = number of singletons (species observed exactly once)
    C_rare   = 1 - F1 / N_rare           (sample coverage of rare species)
    N_rare   = total individuals belonging to rare species
    γ²       = max(γ²_raw, 0)            (coefficient of variation squared)
    γ²_raw   = S_rare / C_rare * Σ_{i=1}^{k} i*(i-1)*Fi / (N_rare*(N_rare-1)) - 1

Reference:
    Chao & Lee (1992), Colwell & Coddington (1994)
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: species abundance counts from a forest plot ──────────────
# Each entry is the number of individuals observed for one species
species_counts = np.array([
    1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7, 8, 9, 10,
    12, 14, 15, 18, 20, 25, 30, 35, 40, 50, 60, 80
])
k = 10  # rarity cutoff

# ── Calculation ─────────────────────────────────────────────────────────
S_obs = len(species_counts)                       # total observed species
N_total = species_counts.sum()                    # total individuals

# Classify rare vs abundant
is_rare = species_counts <= k
S_rare = int(is_rare.sum())
S_abund = S_obs - S_rare
N_rare = species_counts[is_rare].sum()

# Frequency counts Fi = number of species with exactly i individuals (i ≤ k)
max_i = min(int(species_counts.max()), k)
F = np.zeros(max_i + 1, dtype=int)
for i in range(1, max_i + 1):
    F[i] = int((species_counts == i).sum())
F1 = F[1]

# Sample coverage of rare species
C_rare = 1.0 - F1 / N_rare if N_rare > 0 else 0.0

# γ² (squared coefficient of variation)
if N_rare > 1 and C_rare > 0:
    gamma_sq_raw = (S_rare / C_rare) * sum(
        i * (i - 1) * F[i] for i in range(1, max_i + 1)
    ) / (N_rare * (N_rare - 1)) - 1.0
    gamma_sq = max(gamma_sq_raw, 0.0)
else:
    gamma_sq = 0.0

# ACE estimator
S_ace = S_abund + S_rare + (F1 / C_rare) * gamma_sq if C_rare > 0 else S_obs

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 55)
print("  ACE (Abundance-based Coverage Estimator)")
print("=" * 55)
print(f"  Observed species (S_obs)  : {S_obs}")
print(f"  Total individuals (N)     : {N_total}")
print(f"  Rarity cutoff (k)         : {k}")
print(f"  Rare species  (S_rare)    : {S_rare}")
print(f"  Abundant species (S_abund): {S_abund}")
print(f"  Singletons (F1)           : {F1}")
print(f"  N_rare                    : {N_rare}")
print(f"  Sample coverage (C_rare)  : {C_rare:.4f}")
print(f"  γ²                        : {gamma_sq:.4f}")
print("-" * 55)
print(f"  ★ ACE richness estimate   : {S_ace:.2f}")
print(f"  Estimated unseen species  : {S_ace - S_obs:.2f}")
print("=" * 55)

# Interpretation
unseen = S_ace - S_obs
if unseen < 1:
    print("  → Sampling is nearly complete; few species likely missed.")
elif unseen < S_obs * 0.2:
    print("  → Moderate undersampling; some rare species remain undetected.")
else:
    print("  → Substantial undersampling; many species likely undetected.")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Left: abundance distribution
axes[0].bar(range(1, S_obs + 1), species_counts, color="steelblue", edgecolor="white")
axes[0].axhline(y=k, color="red", linestyle="--", label=f"Rarity cutoff k={k}")
axes[0].set_xlabel("Species rank")
axes[0].set_ylabel("Abundance")
axes[0].set_title("Species Abundance Distribution")
axes[0].legend()

# Right: observed vs estimated
categories = ["Observed\n(S_obs)", "Estimated\n(ACE)", "Unseen\n(ACE−S_obs)"]
values = [S_obs, S_ace, unseen]
colors = ["steelblue", "darkorange", "lightcoral"]
axes[1].bar(categories, values, color=colors, edgecolor="white")
for i, v in enumerate(values):
    axes[1].text(i, v + 0.5, f"{v:.1f}", ha="center", fontweight="bold")
axes[1].set_ylabel("Number of species")
axes[1].set_title("Observed vs. ACE Estimated Richness")

plt.tight_layout()
plt.savefig("index-ace.png", dpi=150)
plt.show()
