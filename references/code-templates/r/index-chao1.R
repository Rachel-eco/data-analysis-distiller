# =============================================================================
# Chao1 Richness Estimator
# =============================================================================
#
# Formula:
#   S_chao1 = S_obs + f1² / (2 * f2)
#
# Where:
#   S_obs = number of observed species
#   f1    = number of species represented by exactly 1 individual (singletons)
#   f2    = number of species represented by exactly 2 individuals (doubletons)
#
# Variance (for confidence interval):
#   If f2 > 0:
#     var = f2 * [ (f1²/(4*f2⁴)) + (f1/f2³) + (f1²/(2*f2³)) ]
#   If f2 = 0:
#     var = f1 * (f1 - 1) / 2 + f1 * (f1 - 1)² / 4
#
# Interpretation:
#   Chao1 estimates the TRUE species richness including unseen species.
#   - S_chao1 >= S_obs  (always; the correction term is non-negative)
#   - If f1 = 0 (no singletons), S_chao1 = S_obs (sample likely captured all species)
#   - The correction f1²/(2*f2) is larger when many rare species are present,
#     suggesting more unseen species remain.
#   - Chao1 is a lower bound estimator — the true richness is likely >= S_chao1.
#
# Reference:
#   Chao, A. (1984). Nonparametric estimation of the number of classes in a
#   population. Scandinavian Journal of Statistics, 11, 265–270.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
# A community sample with several rare species (singletons & doubletons)
species_names <- c(
  "Sp_A", "Sp_B", "Sp_C", "Sp_D", "Sp_E",
  "Sp_F", "Sp_G", "Sp_H", "Sp_I", "Sp_J",
  "Sp_K", "Sp_L", "Sp_M", "Sp_N", "Sp_O"
)
abundance <- c(30, 22, 18, 15, 12, 9, 7, 5, 4, 3, 2, 2, 1, 1, 1)

# ---- Calculation (base R) ---------------------------------------------------
S_obs <- sum(abundance > 0)          # observed species richness
N     <- sum(abundance)              # total abundance
f1    <- sum(abundance == 1)         # singletons
f2    <- sum(abundance == 2)         # doubletons

# Chao1 point estimate
if (f2 > 0) {
  chao1   <- S_obs + (f1^2) / (2 * f2)
  # Variance (Chao 1984)
  var_chao <- f2 * ((f1^2 / (4 * f2^4)) + (f1 / f2^3) + (f1^2 / (2 * f2^3)))
} else {
  # f2 = 0: use bias-corrected form
  chao1   <- S_obs + (f1 * (f1 - 1)) / 2
  var_chao <- f1 * (f1 - 1) / 2 + f1 * (f1 - 1)^2 / 4
}

# 95% confidence interval (log-normal approximation)
if (var_chao > 0) {
  C    <- exp(1.96 * sqrt(log(1 + var_chao / (chao1 - S_obs)^2)))
  lower <- S_obs + (chao1 - S_obs) / C
  upper <- S_obs + (chao1 - S_obs) * C
} else {
  lower <- chao1
  upper <- chao1
}

# ---- Calculation (vegan, if available) --------------------------------------
vegan_chao1 <- NULL
if (requireNamespace("vegan", quietly = TRUE)) {
  vegan_chao1 <- vegan::estimateR(abundance)["chao1"]
}

# ---- Results & Interpretation -----------------------------------------------
cat("=== Chao1 Richness Estimator ===\n\n")
cat(sprintf("Observed species (S_obs) : %d\n", S_obs))
cat(sprintf("Total abundance   (N)   : %d\n", N))
cat(sprintf("Singletons        (f1)  : %d\n", f1))
cat(sprintf("Doubletons        (f2)  : %d\n", f2))
cat(sprintf("\nChao1 estimate          : %.2f\n", chao1))
cat(sprintf("Estimated unseen species: %.2f\n", chao1 - S_obs))
cat(sprintf("95%% CI                  : [%.2f, %.2f]\n", lower, upper))
cat(sprintf("Sampling completeness   : %.1f%%\n", (S_obs / chao1) * 100))

if (!is.null(vegan_chao1)) {
  cat(sprintf("\nvegan::estimateR() check: %.2f  %s\n",
              vegan_chao1,
              ifelse(abs(vegan_chao1 - chao1) < 0.01, "[MATCH]", "[MISMATCH]")))
}

cat("\n-- Interpretation --\n")
cat(sprintf("S_obs = %d species were observed in the sample.\n", S_obs))
cat(sprintf("Chao1 estimates the true richness at %.1f species,\n", chao1))
cat(sprintf("  suggesting ~%.0f additional species remain undetected.\n", chao1 - S_obs))
cat(sprintf("Sampling completeness: %.1f%% of estimated species were observed.\n",
            (S_obs / chao1) * 100))

if (f1 == 0) {
  cat("No singletons detected (f1=0) → sample likely captured nearly all species.\n")
} else {
  cat(sprintf("%d singleton(s) and %d doubleton(s) indicate rare species are present,\n", f1, f2))
  cat("  so the Chao1 correction for unseen species is warranted.\n")
}

# ---- Visualization ----------------------------------------------------------
par(mar = c(5, 4, 4, 2))

# Panel 1: abundance distribution with singletons/doubletons highlighted
colors <- ifelse(abundance == 1, "red",
          ifelse(abundance == 2, "orange", "steelblue"))

barplot(
  abundance,
  names.arg = species_names,
  col        = colors,
  border     = "white",
  main       = "Species Abundances (Singletons & Doubletons Highlighted)",
  xlab       = "Species",
  ylab       = "Abundance",
  las        = 2,
  cex.names  = 0.7,
  ylim       = c(0, max(abundance) * 1.15)
)

legend("topright",
       legend = c("Singletons (f1)", "Doubletons (f2)", "Other species"),
       fill   = c("red", "orange", "steelblue"),
       border = "white", bty = "n", cex = 0.8)

# Panel 2: S_obs vs Chao1 comparison
par(mar = c(5, 4, 4, 2))
bp <- barplot(
  c(S_obs, chao1),
  names.arg = c("Observed\n(S_obs)", "Chao1\nEstimate"),
  col        = c("steelblue", "darkgreen"),
  border     = "white",
  main       = sprintf("Chao1 = %.1f  |  Unseen ~ %.0f  |  Completeness %.0f%%",
                        chao1, chao1 - S_obs, (S_obs / chao1) * 100),
  ylab       = "Number of Species",
  ylim       = c(0, upper * 1.1)
)

# Add CI error bar on Chao1
arrows(
  x0 = bp[2], y0 = lower, x1 = bp[2], y1 = upper,
  code = 3, angle = 90, length = 0.1, lwd = 2, col = "darkgreen"
)
text(bp[2], upper + 0.5, sprintf("95%% CI\n[%.1f, %.1f]", lower, upper),
     cex = 0.75, col = "darkgreen")

# Add annotation for estimated unseen species
arrows(
  x0 = bp[2], y0 = S_obs, x1 = bp[2], y1 = chao1,
  code = 3, angle = 90, length = 0.08, lwd = 1.5, col = "red"
)
text(bp[2] + 0.3, (S_obs + chao1) / 2,
     sprintf("Unseen\n~%.1f", chao1 - S_obs),
     cex = 0.7, col = "red", adj = 0)
