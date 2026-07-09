# =============================================================================
# Simpson Diversity Index
# =============================================================================
#
# Three common forms derived from the same sum:
#
#   1) Simpson's lambda :  λ = Σ(pi²)          (probability of same-species pair)
#   2) Simpson's 1-D    :  1 - λ = 1 - Σ(pi²)  (probability of different-species pair)
#   3) Simpson's 1/D    :  1 / λ               (effective number of species)
#
# Where pi = ni / N (proportion of species i).
#
# Interpretation:
#   λ  : ranges 1/S (even) to 1 (one species dominates).  Lower = more diverse.
#   1-λ: ranges 0 (dominated) to 1-1/S (even).  Higher = more diverse.
#   1/λ: ranges 1 (dominated) to S (even).  Higher = more diverse.
#        This is the "effective number of species" (Hill number of order 2).
#
# Reference:
#   Simpson, E.H. (1949). Measurement of diversity. Nature, 163, 688.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
species_names <- c(
  "Sp_A", "Sp_B", "Sp_C", "Sp_D", "Sp_E",
  "Sp_F", "Sp_G", "Sp_H"
)
abundance <- c(30, 20, 15, 12, 10, 6, 4, 3)

# ---- Calculation (base R) ---------------------------------------------------
S  <- sum(abundance > 0)          # species richness
N  <- sum(abundance)              # total abundance
pi <- abundance / N               # species proportions

# Form 1: Simpson's lambda (original)
lambda_simpson <- sum(pi^2)

# Form 2: 1 - lambda  (Gini-Simpson index)
one_minus_lambda <- 1 - lambda_simpson

# Form 3: 1 / lambda  (inverse Simpson / effective number of species)
inv_lambda <- 1 / lambda_simpson

# ---- Calculation (vegan, if available) --------------------------------------
vegan_simpson  <- NULL
vegan_invsimp  <- NULL
if (requireNamespace("vegan", quietly = TRUE)) {
  vegan_simpson  <- vegan::diversity(abundance, index = "simpson")   # 1 - λ
  vegan_invsimp  <- vegan::diversity(abundance, index = "invsimpson") # 1 / λ
}

# ---- Results & Interpretation -----------------------------------------------
cat("=== Simpson Diversity Index ===\n\n")
cat(sprintf("Species richness (S)         : %d\n", S))
cat(sprintf("Total abundance  (N)        : %d\n", N))
cat(sprintf("\nSimpson lambda  (λ = Σpi²)  : %.6f\n", lambda_simpson))
cat(sprintf("Gini-Simpson   (1 - λ)      : %.6f\n", one_minus_lambda))
cat(sprintf("Inverse Simpson (1 / λ)     : %.4f\n", inv_lambda))
cat(sprintf("Maximum 1/λ  (= S, if even) : %d\n", S))

if (!is.null(vegan_simpson)) {
  cat(sprintf("\nvegan::diversity(simpson)    : %.6f  %s\n",
              vegan_simpson,
              ifelse(abs(vegan_simpson - one_minus_lambda) < 1e-10, "[MATCH]", "[MISMATCH]")))
  cat(sprintf("vegan::diversity(invsimpson): %.4f  %s\n",
              vegan_invsimp,
              ifelse(abs(vegan_invsimp - inv_lambda) < 1e-10, "[MATCH]", "[MISMATCH]")))
}

cat("\n-- Interpretation --\n")
cat(sprintf("λ = %.4f : ", lambda_simpson))
if (lambda_simpson > 0.5) {
  cat("Community is dominated by one or few species.\n")
} else if (lambda_simpson > 0.2) {
  cat("Moderate dominance; diversity is moderate.\n")
} else {
  cat("Low dominance; community is relatively even.\n")
}

cat(sprintf("1-λ = %.4f : Probability that two randomly drawn individuals belong to different species.\n",
            one_minus_lambda))
cat(sprintf("1/λ = %.2f : Effective number of species (out of %d total).\n",
            inv_lambda, S))
cat(sprintf("Evenness ratio (1/λ)/S = %.3f  (1 = perfectly even).\n",
            inv_lambda / S))

# ---- Visualization ----------------------------------------------------------
par(mar = c(5, 4, 4, 2))
bp <- barplot(
  pi,
  names.arg = species_names,
  col        = "coral2",
  border     = "white",
  main       = sprintf("Species Proportions  (Simpson 1-λ = %.3f, 1/λ = %.2f)",
                        one_minus_lambda, inv_lambda),
  xlab       = "Species",
  ylab       = "Proportion (pi)",
  ylim       = c(0, max(pi) * 1.2)
)

# Overlay pi² contributions (shaded area = λ)
barplot(
  pi^2,
  names.arg = species_names,
  col        = adjustcolor("coral2", alpha.f = 0.4),
  border     = NA,
  add        = TRUE,
  axes       = FALSE
)

legend("topright",
       legend = c("pi  (proportion)", "pi² (contribution to λ)"),
       fill   = c("coral2", adjustcolor("coral2", alpha.f = 0.4)),
       border = c("white", NA),
       bty    = "n", cex = 0.85)
