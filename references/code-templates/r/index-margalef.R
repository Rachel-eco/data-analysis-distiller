# =============================================================================
# Margalef Richness Index
# =============================================================================
#
# Formula:  D_Mg = (S - 1) / ln(N)
#
# Where:
#   S = number of observed species
#   N = total number of individuals (total abundance)
#   ln = natural logarithm
#
# Interpretation:
#   D_Mg is a species richness measure corrected for sample size.
#   - Higher values indicate greater species richness relative to sample size.
#   - Rough benchmarks (context-dependent):
#       D_Mg < 2  : low richness
#       2 <= D_Mg < 5 : moderate richness
#       D_Mg >= 5 : high richness
#   - Sensitive to S but weakly sensitive to N (due to ln(N) in denominator).
#
# Reference:
#   Margalef, R. (1958). Information theory in ecology.
#   General Systems, 3, 36–71.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
# Two communities for comparison: one species-rich, one species-poor
species_names_rich  <- paste0("Sp_", LETTERS[1:12])
abundance_rich     <- c(15, 12, 11, 10, 9, 8, 7, 6, 5, 5, 4, 3)

species_names_poor <- paste0("Sp_", LETTERS[1:5])
abundance_poor     <- c(50, 20, 10, 5, 2)

# ---- Calculation (base R) ---------------------------------------------------
margalef <- function(abundance) {
  S <- sum(abundance > 0)
  N <- sum(abundance)
  if (N <= 1) stop("N must be > 1 for ln(N) to be meaningful.")
  (S - 1) / log(N)
}

d_mg_rich  <- margalef(abundance_rich)
d_mg_poor  <- margalef(abundance_poor)

# ---- Results & Interpretation -----------------------------------------------
cat("=== Margalef Richness Index ===\n\n")

# Community 1 (rich)
S_rich <- sum(abundance_rich > 0); N_rich <- sum(abundance_rich)
cat(sprintf("--- Community 1 (Rich) ---\n"))
cat(sprintf("Species richness (S) : %d\n", S_rich))
cat(sprintf("Total abundance (N) : %d\n", N_rich))
cat(sprintf("Margalef D_Mg       : %.4f\n\n", d_mg_rich))

# Community 2 (poor)
S_poor <- sum(abundance_poor > 0); N_poor <- sum(abundance_poor)
cat(sprintf("--- Community 2 (Poor) ---\n"))
cat(sprintf("Species richness (S) : %d\n", S_poor))
cat(sprintf("Total abundance (N) : %d\n", N_poor))
cat(sprintf("Margalef D_Mg       : %.4f\n\n", d_mg_poor))

cat("-- Interpretation --\n")
interpret_margalef <- function(d, label) {
  cat(sprintf("%s: D_Mg = %.2f → ", label, d))
  if (d < 2)       cat("low species richness.\n")
  else if (d < 5)  cat("moderate species richness.\n")
  else             cat("high species richness.\n")
}
interpret_margalef(d_mg_rich,  "Community 1 (Rich)")
interpret_margalef(d_mg_poor,  "Community 2 (Poor)")

cat("\nNote: Margalef index corrects raw S for sample size via ln(N),\n")
cat("making it useful for comparing communities with different total abundances.\n")

# ---- Visualization ----------------------------------------------------------
par(mar = c(5, 4, 4, 2))
# Side-by-side bar plots
layout(matrix(c(1, 2), nrow = 1), widths = c(1.4, 1))

# Panel 1: abundance bar charts
barplot(
  abundance_rich,
  names.arg = species_names_rich,
  col        = "forestgreen",
  border     = "white",
  main       = sprintf("Rich Community\nD_Mg = %.2f", d_mg_rich),
  xlab       = "Species", ylab = "Abundance",
  las        = 2, cex.names = 0.7
)
barplot(
  abundance_poor,
  names.arg = species_names_poor,
  col        = "darkorange",
  border     = "white",
  main       = sprintf("Poor Community\nD_Mg = %.2f", d_mg_poor),
  xlab       = "Species", ylab = "Abundance",
  las        = 2, cex.names = 0.85
)

layout(1)

# Panel 2 (below): comparative summary bar
par(mar = c(5, 4, 4, 2))
barplot(
  c(d_mg_rich, d_mg_poor),
  names.arg = c("Rich Community", "Poor Community"),
  col        = c("forestgreen", "darkorange"),
  border     = "white",
  main       = "Margalef Richness Index Comparison",
  ylab       = "D_Mg",
  ylim       = c(0, max(d_mg_rich, d_mg_poor) * 1.2)
)
abline(h = 2, col = "grey50", lty = 2)
abline(h = 5, col = "grey50", lty = 2)
text(x = 0.7, y = 2.2,  "Low threshold (2)", cex = 0.75, col = "grey40")
text(x = 0.7, y = 5.2,  "High threshold (5)", cex = 0.75, col = "grey40")
