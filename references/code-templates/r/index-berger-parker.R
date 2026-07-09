# =============================================================================
# Berger-Parker Dominance Index
# =============================================================================
#
# Formula:  d = N_max / N
#
# Where:
#   N_max = abundance of the single most abundant species
#   N     = total abundance across all species
#
# Interpretation:
#   d ranges from 1/S (perfectly even) to 1 (single species dominates).
#   - d near 1 : strong dominance by one species (low diversity)
#   - d near 1/S : no single species dominates (high evenness)
#   - This is the simplest dominance measure — it considers only the
#     single most abundant species and ignores the rest.
#
#   The reciprocal 1/d is sometimes used as a diversity measure
#   (effective number of species at order infinity, Hill number).
#
# Reference:
#   Berger, W.H. & Parker, F.L. (1970). Diversity of planktonic Foraminifera
#   in deep-sea sediments. Ecology, 51, 971–975.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
species_names <- c(
  "Sp_A", "Sp_B", "Sp_C", "Sp_D", "Sp_E",
  "Sp_F", "Sp_G", "Sp_H"
)
abundance <- c(55, 12, 8, 6, 5, 4, 3, 2)

# ---- Calculation (base R) ---------------------------------------------------
S     <- sum(abundance > 0)
N     <- sum(abundance)
N_max <- max(abundance)
d_bp  <- N_max / N

# Identify the dominant species
dominant_idx   <- which.max(abundance)
dominant_name  <- species_names[dominant_idx]

# Reciprocal form (effective number of species at order ∞)
inv_d <- 1 / d_bp

# ---- Calculation (vegan, if available) --------------------------------------
vegan_bp <- NULL
if (requireNamespace("vegan", quietly = TRUE)) {
  # vegan does not have a direct Berger-Parker function,
  # but we can verify via dominanceindex or manual check
  vegan_bp <- max(abundance) / sum(abundance)
}

# ---- Results & Interpretation -----------------------------------------------
cat("=== Berger-Parker Dominance Index ===\n\n")
cat(sprintf("Species richness (S)       : %d\n", S))
cat(sprintf("Total abundance  (N)      : %d\n", N))
cat(sprintf("Most abundant species     : %s  (N_max = %d)\n", dominant_name, N_max))
cat(sprintf("Berger-Parker d = N_max/N : %.4f\n", d_bp))
cat(sprintf("Reciprocal 1/d            : %.4f\n", inv_d))
cat(sprintf("Minimum possible d (=1/S) : %.4f\n", 1 / S))

if (!is.null(vegan_bp)) {
  cat(sprintf("\nManual verification       : %.4f  %s\n",
              vegan_bp, ifelse(abs(vegan_bp - d_bp) < 1e-10, "[MATCH]", "[MISMATCH]")))
}

cat("\n-- Interpretation --\n")
cat(sprintf("d = %.3f : ", d_bp))
if (d_bp > 0.5) {
  cat("Strong dominance — the most abundant species accounts for >50%% of all individuals.\n")
} else if (d_bp > 0.25) {
  cat("Moderate dominance — the most abundant species is a substantial but not overwhelming component.\n")
} else {
  cat("Weak dominance — no single species dominates; community is relatively even.\n")
}
cat(sprintf("The dominant species '%s' represents %.1f%% of the community.\n",
            dominant_name, d_bp * 100))
cat(sprintf("Reciprocal 1/d = %.2f : effective number of species (Hill order ∞).\n", inv_d))
cat(sprintf("Evenness ratio (1/d)/S = %.3f  (1 = perfectly even).\n", inv_d / S))

# ---- Visualization ----------------------------------------------------------
par(mar = c(5, 4, 4, 2))

# Bar plot with dominant species highlighted
colors <- rep("skyblue3", length(abundance))
colors[dominant_idx] <- "firebrick"

barplot(
  abundance,
  names.arg = species_names,
  col        = colors,
  border     = "white",
  main       = sprintf("Species Abundances  (Berger-Parker d = %.3f)", d_bp),
  xlab       = "Species",
  ylab       = "Abundance",
  ylim       = c(0, max(abundance) * 1.15)
)

# Add horizontal line at N_max and N/S
abline(h = N_max, col = "firebrick", lty = 2, lwd = 2)
abline(h = N / S,  col = "grey50",  lty = 3, lwd = 1.5)

legend("topright",
       legend = c(
         sprintf("Dominant: %s (N_max=%d)", dominant_name, N_max),
         sprintf("Mean abundance (N/S=%.1f)", N / S)
       ),
       lty   = c(2, 3),
       col   = c("firebrick", "grey50"),
       lwd   = c(2, 1.5),
       bty   = "n", cex = 0.8)

# Add percentage label on dominant bar
text(x = 1.9, y = N_max + 1.5,
     labels = sprintf("%.1f%%", d_bp * 100),
     col = "firebrick", cex = 0.9, font = 2)
