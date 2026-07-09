"""
NDVI (Normalized Difference Vegetation Index)
==============================================
Estimates vegetation greenness and productivity from spectral reflectance.

Formula:
    NDVI = (NIR - Red) / (NIR + Red)

Where:
    NIR = near-infrared reflectance band  (~0.7–1.1 µm)
    Red = red reflectance band            (~0.6–0.7 µm)

Range: −1 to +1
    +0.8 to +1.0  : Dense, healthy vegetation (forest canopy)
    +0.4 to +0.8  : Moderate vegetation (shrubland, cropland)
    +0.2 to +0.4  : Sparse vegetation (grassland, senescing crops)
     0.0 to +0.2  : Bare soil, rock, or built-up areas
    −1.0 to  0.0  : Water, snow, ice, or cloud shadow

Properties:
    - Ratio-based: reduces illumination/topography effects
    - Saturates in very dense canopies (LAI > ~6)
    - Standard product of Landsat, MODIS, Sentinel-2, etc.

Reference:
    Rouse et al. (1974). Monitoring vegetation systems in the Great Plains
    with ERTS. NASA SP-351.
"""

import numpy as np
import matplotlib.pyplot as plt

# ── Test data: simulated 10×10 pixel grid (Sentinel-2-like) ────────────
np.random.seed(42)
rows, cols = 10, 10

# Land cover map (for reference)
# 0=water, 1=bare soil, 2=grassland, 3=cropland, 4=forest
landcover = np.array([
    [0, 0, 0, 1, 1, 2, 2, 3, 3, 4],
    [0, 0, 1, 1, 2, 2, 3, 3, 4, 4],
    [0, 1, 1, 2, 2, 3, 3, 4, 4, 4],
    [1, 1, 2, 2, 3, 3, 4, 4, 4, 4],
    [1, 2, 2, 3, 3, 4, 4, 4, 4, 4],
    [1, 2, 2, 3, 3, 3, 4, 4, 4, 4],
    [2, 2, 3, 3, 3, 3, 3, 4, 4, 4],
    [2, 2, 3, 3, 3, 3, 3, 3, 4, 4],
    [2, 3, 3, 3, 3, 3, 3, 3, 3, 4],
    [2, 3, 3, 3, 3, 3, 3, 3, 3, 3],
])

# Simulated Red and NIR reflectance (scaled 0–1) with noise
red_base  = {0: 0.05, 1: 0.25, 2: 0.12, 3: 0.10, 4: 0.04}
nir_base  = {0: 0.02, 1: 0.30, 2: 0.35, 3: 0.50, 4: 0.70}

red = np.zeros((rows, cols))
nir = np.zeros((rows, cols))
for r in range(rows):
    for c in range(cols):
        lc = landcover[r, c]
        red[r, c] = red_base[lc] + np.random.normal(0, 0.01)
        nir[r, c] = nir_base[lc] + np.random.normal(0, 0.02)
red = np.clip(red, 0.01, 1.0)
nir = np.clip(nir, 0.01, 1.0)

# ── Calculation ─────────────────────────────────────────────────────────
ndvi = (nir - red) / (nir + red)

# Statistics
ndvi_mean = ndvi.mean()
ndvi_std = ndvi.std()
ndvi_min = ndvi.min()
ndvi_max = ndvi.max()

# Classify pixels
def classify_ndvi(val):
    if val < 0:
        return "Water/Snow"
    elif val < 0.2:
        return "Bare soil"
    elif val < 0.4:
        return "Sparse veg"
    elif val < 0.8:
        return "Moderate veg"
    else:
        return "Dense veg"

class_counts = {}
for val in ndvi.flatten():
    cls = classify_ndvi(val)
    class_counts[cls] = class_counts.get(cls, 0) + 1

# ── Results ─────────────────────────────────────────────────────────────
print("=" * 55)
print("  NDVI (Normalized Difference Vegetation Index)")
print("=" * 55)
print(f"  Grid size       : {rows} × {cols} pixels")
print(f"  NDVI mean       : {ndvi_mean:+.4f}")
print(f"  NDVI std        : {ndvi_std:.4f}")
print(f"  NDVI range      : [{ndvi_min:+.4f}, {ndvi_max:+.4f}]")
print("-" * 55)
print("  Pixel classification:")
for cls in ["Water/Snow", "Bare soil", "Sparse veg", "Moderate veg", "Dense veg"]:
    cnt = class_counts.get(cls, 0)
    pct = cnt / (rows * cols) * 100
    print(f"    {cls:<14s} : {cnt:3d} pixels ({pct:5.1f}%)")
print("=" * 55)

# Interpretation
if ndvi_mean > 0.6:
    interp = "Landscape dominated by dense, healthy vegetation."
elif ndvi_mean > 0.3:
    interp = "Mixed landscape with moderate vegetation cover."
elif ndvi_mean > 0.1:
    interp = "Sparse vegetation; significant bare soil or built-up area."
else:
    interp = "Predominantly non-vegetated (water, bare soil, or urban)."
print(f"  → {interp}")

# ── Visualization ──────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# Left: NDVI map
im = axes[0].imshow(ndvi, cmap="RdYlGn", vmin=-1, vmax=1)
axes[0].set_title("NDVI Map")
axes[0].set_xlabel("Column")
axes[0].set_ylabel("Row")
plt.colorbar(im, ax=axes[0], fraction=0.046, pad=0.04, label="NDVI")

# Center: histogram
axes[1].hist(ndvi.flatten(), bins=20, color="seagreen", edgecolor="white",
             range=(-1, 1))
axes[1].axvline(ndvi_mean, color="red", linestyle="--",
                label=f"Mean = {ndvi_mean:.3f}")
axes[1].set_xlabel("NDVI")
axes[1].set_ylabel("Pixel count")
axes[1].set_title("NDVI Distribution")
axes[1].legend(fontsize=8)

# Right: class pie chart
labels = list(class_counts.keys())
sizes = list(class_counts.values())
colors_pie = ["steelblue", "tan", "khaki", "limegreen", "darkgreen"]
# Only include classes that exist
mask = [s > 0 for s in sizes]
labels_f = [l for l, m in zip(labels, mask) if m]
sizes_f = [s for s, m in zip(sizes, mask) if m]
colors_f = [c for c, m in zip(colors_pie, mask) if m]
axes[2].pie(sizes_f, labels=labels_f, colors=colors_f, autopct="%1.0f%%",
            startangle=90, textprops={"fontsize": 8})
axes[2].set_title("NDVI Class Distribution")

plt.tight_layout()
plt.savefig("index-ndvi.png", dpi=150)
plt.show()
