# =============================================================================
# Shannon-Wiener Diversity Index
# =============================================================================
#
# Formula:  H' = -Σ(pi * ln(pi))
#
# Where:
#   pi = ni / N  (proportion of species i)
#   ni = abundance of species i
#   N  = total abundance across all species
#   S  = number of species
#
# Interpretation:
#   H' >= 0.  Higher values indicate greater diversity.
#   - H' near 0   : one species dominates (low diversity)
#   - H' near ln(S): species are equally abundant (high diversity / even)
#   - Typical range for ecological data: 1.5 – 3.5
#
# Reference:
#   Shannon, C.E. (1948). A mathematical theory of communication.
#   Bell System Technical Journal, 27, 379–423.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
# Simulated species abundance counts from a community sample
species_names <- c(
  "Sp_A", "Sp_B", "Sp_C", "Sp_D", "Sp_E",
  "Sp_F", "Sp_G", "Sp_H"
)
abundance <- c(25, 18, 15, 12, 10, 8, 7, 5)

# ---- Calculation (base R) ---------------------------------------------------
S <- sum(abundance > 0)          # number of observed species
N <- sum(abundance)              # total abundance
pi <- abundance / N              # species proportions

# Shannon-Wiener: only non-zero proportions contribute
H_prime <- -sum(pi[pi > 0] * log(pi[pi > 0]))

# ---- Calculation (vegan, if available) --------------------------------------
vegan_H <- NULL
if (requireNamespace("vegan", quietly = TRUE)) {
  vegan_H <- vegan::diversity(abundance, index = "shannon")
}

# ---- Results & Interpretation -----------------------------------------------
cat("=== Shannon-Wiener Diversity Index ===\n\n")
cat(sprintf("Species richness (S)    : %d\n", S))
cat(sprintf("Total abundance  (N)    : %d\n", N))
cat(sprintf("Shannon-Wiener H'       : %.4f\n", H_prime))
cat(sprintf("Maximum possible H'     : %.4f  (= ln(S))\n", log(S)))
cat(sprintf("H' / ln(S)  (evenness)  : %.4f\n", H_prime / log(S)))

if (!is.null(vegan_H)) {
  cat(sprintf("\nvegan::diversity() check: %.4f  %s\n",
              vegan_H, ifelse(abs(vegan_H - H_prime) < 1e-10, "[MATCH]", "[MISMATCH]")))
}

cat("\n-- Interpretation --\n")
H_max <- log(S)
if (H_prime < 1) {
  cat("H' < 1 : Very low diversity — community is strongly dominated by few species.\n")
} else if (H_prime < 2) {
  cat("1 <= H' < 2 : Low-to-moderate diversity.\n")
} else if (H_prime < 3.5) {
  cat("2 <= H' < 3.5 : Moderate-to-high diversity — relatively even community.\n")
} else {
  cat("H' >= 3.5 : High diversity — species abundances are very even.\n")
}
cat(sprintf("Evenness ratio H'/ln(S) = %.2f (1 = perfectly even, 0 = complete dominance).\n",
            H_prime / H_max))

# ---- Visualization ----------------------------------------------------------
# Bar plot of species abundances with H' annotation
par(mar = c(5, 4, 4, 2))
barplot(
  abundance,
  names.arg = species_names,
  col        = "steelblue",
  border     = "white",
  main       = sprintf("Species Abundances  (Shannon H' = %.3f)", H_prime),
  xlab       = "Species",
  ylab       = "Abundance",
  ylim       = c(0, max(abundance) * 1.15)
)
# Add reference line at mean abundance
abline(h = N / S, col = "tomato", lty = 2, lwd = 2)
text(x = 1, y = N / S + 1, labels = "Mean abundance", col = "tomato",
     adj = 0, cex = 0.85)

# Add H' and evenness as text annotation
mtext(
  side = 3, line = 0.3, cex = 0.85,
  text = sprintf("H'/ln(S) = %.3f  |  S = %d  |  N = %d", H_prime / H_max, S, N)
)
