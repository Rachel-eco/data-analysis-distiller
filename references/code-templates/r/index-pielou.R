# =============================================================================
# Pielou Evenness Index (Shannon Evenness)
# =============================================================================
#
# Formula:  J = H' / ln(S)
#
# Where:
#   H'  = Shannon-Wiener diversity index  (-Σ pi * ln(pi))
#   S   = number of observed species
#   ln  = natural logarithm
#
# Interpretation:
#   J ranges from 0 to 1.
#   - J near 1 : species abundances are nearly equal (perfect evenness)
#   - J near 0 : one or few species dominate (strong unevenness)
#   - J is undefined when S = 1 (ln(1) = 0).
#
# Note:
#   Pielou's J is simply the ratio of observed H' to its theoretical maximum
#   ln(S), which occurs when all species have equal abundance.
#
# Reference:
#   Pielou, E.C. (1966). The measurement of diversity in different types of
#   biological collections. Journal of Theoretical Biology, 13, 131–144.
# =============================================================================

# ---- Test Data --------------------------------------------------------------
# Two communities: one even, one uneven
species_names_even   <- paste0("Sp_", LETTERS[1:8])
abundance_even      <- c(12, 12, 12, 12, 12, 12, 12, 12)  # perfectly even

species_names_uneven <- paste0("Sp_", LETTERS[1:8])
abundance_uneven    <- c(80, 5, 3, 3, 2, 2, 2, 1)          # highly dominated

# ---- Calculation (base R) ---------------------------------------------------
pielou_evenness <- function(abundance) {
  S  <- sum(abundance > 0)
  if (S <= 1) return(NA)  # undefined for S = 1
  N  <- sum(abundance)
  pi <- abundance / N
  H_prime <- -sum(pi[pi > 0] * log(pi[pi > 0]))
  J  <- H_prime / log(S)
  list(J = J, H_prime = H_prime, S = S, N = N)
}

res_even   <- pielou_evenness(abundance_even)
res_uneven <- pielou_evenness(abundance_uneven)

# ---- Calculation (vegan, if available) --------------------------------------
vegan_J_even <- vegan_J_uneven <- NULL
if (requireNamespace("vegan", quietly = TRUE)) {
  vegan_J_even   <- vegan::diversity(abundance_even,   index = "shannon") /
                     log(specnumber(abundance_even))
  vegan_J_uneven <- vegan::diversity(abundance_uneven, index = "shannon") /
                     log(specnumber(abundance_uneven))
}

# ---- Results & Interpretation -----------------------------------------------
cat("=== Pielou Evenness Index ===\n\n")

cat(sprintf("--- Even Community ---\n"))
cat(sprintf("S = %d, N = %d, H' = %.4f\n", res_even$S, res_even$N, res_even$H_prime))
cat(sprintf("Pielou J = H'/ln(S) = %.4f\n\n", res_even$J))

cat(sprintf("--- Uneven Community ---\n"))
cat(sprintf("S = %d, N = %d, H' = %.4f\n", res_uneven$S, res_uneven$N, res_uneven$H_prime))
cat(sprintf("Pielou J = H'/ln(S) = %.4f\n\n", res_uneven$J))

if (!is.null(vegan_J_even)) {
  cat(sprintf("vegan check (even)  : %.4f  %s\n", vegan_J_even,
              ifelse(abs(vegan_J_even - res_even$J) < 1e-10, "[MATCH]", "[MISMATCH]")))
  cat(sprintf("vegan check (uneven): %.4f  %s\n", vegan_J_uneven,
              ifelse(abs(vegan_J_uneven - res_uneven$J) < 1e-10, "[MATCH]", "[MISMATCH]")))
  cat("\n")
}

cat("-- Interpretation --\n")
interpret_pielou <- function(J, label) {
  cat(sprintf("%s: J = %.3f → ", label, J))
  if (J >= 0.9)      cat("very high evenness (near-equal abundances).\n")
  else if (J >= 0.6) cat("moderate evenness.\n")
  else if (J >= 0.3) cat("low evenness — some species dominate.\n")
  else               cat("very low evenness — strong dominance by few species.\n")
}
interpret_pielou(res_even$J,   "Even Community")
interpret_pielou(res_uneven$J, "Uneven Community")

# ---- Visualization ----------------------------------------------------------
par(mar = c(5, 4, 4, 2))
layout(matrix(c(1, 2, 3), nrow = 1), widths = c(1, 1, 0.8))

# Panel 1: even community
barplot(
  abundance_even,
  names.arg = species_names_even,
  col        = "mediumpurple3",
  border     = "white",
  main       = sprintf("Even Community\nJ = %.3f", res_even$J),
  xlab       = "Species", ylab = "Abundance",
  las = 2, cex.names = 0.7
)

# Panel 2: uneven community
barplot(
  abundance_uneven,
  names.arg = species_names_uneven,
  col        = "mediumpurple3",
  border     = "white",
  main       = sprintf("Uneven Community\nJ = %.3f", res_uneven$J),
  xlab       = "Species", ylab = "Abundance",
  las = 2, cex.names = 0.7
)

# Panel 3: comparison bar
barplot(
  c(res_even$J, res_uneven$J),
  names.arg = c("Even", "Uneven"),
  col        = c("mediumpurple3", "plum2"),
  border     = "white",
  main       = "Pielou J Comparison",
  ylab       = "J (0–1)",
  ylim       = c(0, 1.1)
)
abline(h = 1, col = "grey50", lty = 2)
text(x = 0.7, y = 1.05, "Perfect evenness (J=1)", cex = 0.7, col = "grey40")

layout(1)
