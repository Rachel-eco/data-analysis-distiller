# =============================================================================
# ACE (Abundance-based Coverage Estimator) Richness Index
# =============================================================================
#
# Description:
#   ACE is a nonparametric estimator of species richness that uses the
#   abundance of rare species (those with ≤10 individuals) to estimate
#   the total number of species in a community, including unseen ones.
#
# Formula:
#   S_ace = S_abund + S_rare + F1 / C_rare * gamma^2
#
#   Where:
#     S_abund = number of abundant species (>10 individuals)
#     S_rare  = number of rare species (≤10 individuals)
#     F1      = frequency of singletons (species with exactly 1 individual)
#     C_rare  = 1 - F1 / N_rare  (sample coverage of rare species)
#     N_rare  = total count of rare species individuals
#     gamma^2 = max[S_rare/C_rare * sum(i*(i-1)*Fi)/(N_rare*(N_rare-1)) - 1, 0]
#
# Use case:
#   - Estimating true species richness from incomplete samples
#   - Comparing biodiversity across communities with different sampling effort
#   - Particularly useful when many rare species are present
#
# Reference:
#   Chao & Lee (1992). Journal of the American Statistical Association, 87:210-217.
#   Also implemented in the R package 'vegan' as estimateR()
# =============================================================================

# ---- 1. Load required packages ---------------------------------------------
if (!requireNamespace("vegan", quietly = TRUE)) {
  install.packages("vegan", repos = "https://cloud.r-project.org")
}
library(vegan)

# ---- 2. Test data: species abundance counts from 3 communities -------------
# Each row = one community; each column = one species; values = individual counts
# Simulated subtropical forest plot data (stems per species)

species_names <- c(
  "Quercus", "Pinus", "Acer", "Betula", "Fagus",
  "Tilia", "Fraxinus", "Ulmus", "Carpinus", "Prunus",
  "Salix", "Populus", "Alnus", "Sorbus", "Ilex",
  "Rhododendron", "Viburnum", "Cornus", "Sambucus", "Lonicera"
)

community_data <- data.frame(
  Community_A = c(45, 32, 28, 18, 15, 12, 8, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0),
  Community_B = c(30, 25, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4, 3, 2, 1, 1, 0, 0, 0, 0),
  Community_C = c(50, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
  row.names = species_names
)

cat("=== Test Data: Species Abundance Matrix ===\n")
print(community_data)

# ---- 3. Calculate ACE richness estimator ------------------------------------
# vegan::estimateR() returns: S.obs, S.chao1, se.chao1, S.ACE, se.ACE, S.ace.1
# We extract ACE (column 4) and its standard error (column 5)

cat("\n=== ACE Richness Estimation ===\n\n")

ace_results <- data.frame(
  Community = character(),
  Observed_S = integer(),
  ACE_S = numeric(),
  SE_ACE = numeric(),
  ACE_95CI_Lower = numeric(),
  ACE_95CI_Upper = numeric(),
  Undetected_Est = numeric(),
  stringsAsFactors = FALSE
)

for (comm in names(community_data)) {
  abund <- community_data[[comm]]
  abund <- abund[abund > 0]  # remove zeros

  est <- estimateR(abund)

  obs_s   <- est["S.obs"]
  ace_s   <- est["S.ACE"]
  se_ace  <- est["se.ACE"]
  ci_lo   <- max(ace_s - 1.96 * se_ace, obs_s)
  ci_hi   <- ace_s + 1.96 * se_ace
  unseen  <- ace_s - obs_s

  ace_results <- rbind(ace_results, data.frame(
    Community = comm,
    Observed_S = obs_s,
    ACE_S = round(ace_s, 2),
    SE_ACE = round(se_ace, 2),
    ACE_95CI_Lower = round(ci_lo, 2),
    ACE_95CI_Upper = round(ci_hi, 2),
    Undetected_Est = round(unseen, 2),
    stringsAsFactors = FALSE
  ))
}

print(ace_results, row.names = FALSE)

# ---- 4. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n")
for (i in seq_len(nrow(ace_results))) {
  r <- ace_results[i, ]
  cat(sprintf(
    "\n%s: Observed %d species, ACE estimates %.1f (95%% CI: [%.1f, %.1f]).\n",
    r$Community, r$Observed_S, r$ACE_S, r$ACE_95CI_Lower, r$ACE_95CI_Upper
  ))
  cat(sprintf(
    "  -> Estimated %.1f undetected species remain in the sample.\n",
    r$Undetected_Est
  ))
  if (r$Undetected_Est < 1) {
    cat("  -> Sampling appears nearly complete; few species likely missed.\n")
  } else if (r$Undetected_Est < 3) {
    cat("  -> Moderate undersampling; a few species probably remain undetected.\n")
  } else {
    cat("  -> Substantial undersampling; many species likely remain undetected.\n")
  }
}

# ---- 5. Visualization -------------------------------------------------------
# Bar plot comparing observed vs. ACE-estimated richness

old_par <- par(mfrow = c(1, 2), mar = c(5, 4, 4, 2))

# Panel 1: Observed vs ACE
barplot_data <- rbind(
  ace_results$Observed_S,
  ace_results$ACE_S - ace_results$Observed_S
)
colors <- c("#4A90D9", "#E8A838")
bp <- barplot(
  barplot_data,
  names.arg = ace_results$Community,
  col = colors,
  ylim = c(0, max(ace_results$ACE_95CI_Upper) * 1.15),
  ylab = "Species Richness",
  main = "Observed vs. ACE-Estimated Richness",
  beside = FALSE
)
# Add error bars for ACE
segments(
  bp, ace_results$ACE_95CI_Lower,
  bp, ace_results$ACE_95CI_Upper,
  lwd = 2, col = "darkred"
)
segments(
  bp - 0.1, ace_results$ACE_95CI_Upper,
  bp + 0.1, ace_results$ACE_95CI_Upper,
  lwd = 2, col = "darkred"
)
segments(
  bp - 0.1, ace_results$ACE_95CI_Lower,
  bp + 0.1, ace_results$ACE_95CI_Lower,
  lwd = 2, col = "darkred"
)
legend("topright", legend = c("Observed", "Estimated Undetected", "95% CI"),
       fill = c(colors, NA), border = c("black", "black", "darkred"),
       lty = c(NA, NA, 1), lwd = c(NA, NA, 2), cex = 0.8)

# Panel 2: Rare species profile (≤10 individuals) — drives ACE
rare_profile <- data.frame(
  Community = rep(names(community_data), each = 11),
  Count_class = rep(0:10, times = 3),
  Frequency = integer(33)
)
idx <- 1
for (comm in names(community_data)) {
  abund <- community_data[[comm]]
  for (k in 0:10) {
    rare_profile$Frequency[idx] <- sum(abund == k)
    idx <- idx + 1
  }
}
rare_profile <- rare_profile[rare_profile$Count_class > 0, ]

plot(NULL, xlim = c(1, 10), ylim = c(0, max(rare_profile$Frequency) + 1),
     xlab = "Abundance Count (k)", ylab = "Number of Species with k Individuals",
     main = "Rare Species Frequency Profile (k ≤ 10)",
     type = "n")
comm_cols <- c("#4A90D9", "#E8A838", "#50B86C")
for (j in seq_along(names(community_data))) {
  sub <- rare_profile[rare_profile$Community == names(community_data)[j], ]
  lines(sub$Count_class, sub$Frequency, type = "b", pch = 16 + j,
        col = comm_cols[j], lwd = 2)
}
legend("topright", legend = names(community_data), col = comm_cols,
       pch = 17:19, lty = 1, lwd = 2, cex = 0.8)

par(old_par)

cat("\n=== ACE Richness Estimation Complete ===\n")
