# =============================================================================
# Sørensen Similarity Index
# =============================================================================
#
# Description:
#   The Sørensen index (also called Sørensen-Dice coefficient) measures the
#   similarity between two communities based on presence-absence data.
#   It gives more weight to shared species than to unique species.
#
# Formula:
#   S_sorensen = 2c / (A + B)
#
#   Where:
#     c = number of species shared by both communities
#     A = total number of species in community A
#     B = total number of species in community B
#
# Range: [0, 1]
#   0 = completely dissimilar (no shared species)
#   1 = identical species composition
#
# Use case:
#   - Comparing species composition between sites or treatments
#   - Beta diversity analysis in ecology
#   - Often preferred over Jaccard when shared species are of primary interest
#
# Reference:
#   Sørensen (1948). Kongelige Danske Videnskabernes Selskab, 5(4):1-34.
# =============================================================================

# ---- 1. Helper function -----------------------------------------------------
sorensen_index <- function(comm1, comm2) {
  # Convert to presence-absence (binary)
  pa1 <- as.integer(comm1 > 0)
  pa2 <- as.integer(comm2 > 0)

  A <- sum(pa1)              # species in community 1
  B <- sum(pa2)              # species in community 2
  c_shared <- sum(pa1 & pa2) # shared species

  if (A + B == 0) return(NA)

  index <- 2 * c_shared / (A + B)

  list(
    index     = index,
    A_only    = A - c_shared,
    B_only    = B - c_shared,
    shared    = c_shared,
    A_total   = A,
    B_total   = B
  )
}

# ---- 2. Test data: presence-absence matrix for 4 forest plots ---------------
# 1 = present, 0 = absent; 15 species across 4 plots

species <- c(
  "Quercus_robur", "Fagus_sylvatica", "Pinus_sylvestris", "Betula_pendula",
  "Acer_pseudoplatanus", "Fraxinus_excelsior", "Tilia_cordata", "Carpinus_betulus",
  "Prunus_avium", "Sorbus_aucuparia", "Ilex_aquifolium", "Ulmus_glabra",
  "Populus_tremula", "Salix_caprea", "Alnus_glutinosa"
)

presence_absence <- data.frame(
  Plot_North = c(1,1,1,1,1,1,0,0,0,0,0,0,0,0,0),
  Plot_Central = c(1,1,1,1,1,1,1,1,1,0,0,0,0,0,0),
  Plot_South = c(0,0,1,1,1,1,1,1,1,1,1,1,0,0,0),
  Plot_West = c(1,1,0,0,0,0,0,0,0,0,0,0,1,1,1),
  row.names = species
)

cat("=== Test Data: Presence-Absence Matrix ===\n")
print(presence_absence)

# ---- 3. Calculate pairwise Sørensen similarity -----------------------------
plots <- names(presence_absence)
n_plots <- length(plots)

# Initialize similarity matrix
sorensen_matrix <- matrix(NA, nrow = n_plots, ncol = n_plots,
                          dimnames = list(plots, plots))
diag(sorensen_matrix) <- 1.0

cat("\n=== Pairwise Sørensen Similarity ===\n\n")

for (i in 1:(n_plots - 1)) {
  for (j in (i + 1):n_plots) {
    res <- sorensen_index(presence_absence[[i]], presence_absence[[j]])
    sorensen_matrix[i, j] <- res$index
    sorensen_matrix[j, i] <- res$index

    cat(sprintf("  %s vs %s:\n", plots[i], plots[j]))
    cat(sprintf("    Shared = %d, A-only = %d, B-only = %d\n",
                res$shared, res$A_only, res$B_only))
    cat(sprintf("    Sørensen = 2×%d / (%d+%d) = %.4f\n",
                res$shared, res$A_total, res$B_total, res$index))
  }
}

cat("\n=== Sørensen Similarity Matrix ===\n")
print(round(sorensen_matrix, 4))

# ---- 4. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n")
cat("Sørensen index scale (general ecological guidance):\n")
cat("  0.00 - 0.25 : Very low similarity (high turnover)\n")
cat("  0.25 - 0.50 : Low similarity\n")
cat("  0.50 - 0.75 : Moderate similarity\n")
cat("  0.75 - 1.00 : High similarity (similar composition)\n\n")

for (i in 1:(n_plots - 1)) {
  for (j in (i + 1):n_plots) {
    val <- sorensen_matrix[i, j]
    if (val >= 0.75) level <- "High"
    else if (val >= 0.50) level <- "Moderate"
    else if (val >= 0.25) level <- "Low"
    else level <- "Very low"

    cat(sprintf("  %s vs %s: %.3f -> %s similarity\n",
                plots[i], plots[j], val, level))
  }
}

# ---- 5. Visualization -------------------------------------------------------
old_par <- par(mfrow = c(1, 2), mar = c(5, 4, 4, 2))

# Panel 1: Heatmap of similarity matrix
image(1:n_plots, 1:n_plots, sorensen_matrix,
      col = colorRampPalette(c("#FFFFFF", "#4A90D9", "#1A3A6B"))(100),
      xlab = "", ylab = "", main = "Sørensen Similarity Heatmap",
      axes = FALSE, zlim = c(0, 1))
axis(1, at = 1:n_plots, labels = plots, las = 2, cex.axis = 0.8)
axis(2, at = 1:n_plots, labels = plots, las = 2, cex.axis = 0.8)
# Add values in cells
for (i in 1:n_plots) {
  for (j in 1:n_plots) {
    text(i, j, sprintf("%.2f", sorensen_matrix[i, j]), cex = 0.9)
  }
}

# Panel 2: Bar plot of pairwise similarities
pair_labels <- character()
pair_values <- numeric()
idx <- 1
for (i in 1:(n_plots - 1)) {
  for (j in (i + 1):n_plots) {
    pair_labels[idx] <- paste0(plots[i], "\nvs\n", plots[j])
    pair_values[idx] <- sorensen_matrix[i, j]
    idx <- idx + 1
  }
}
barplot(pair_values, names.arg = pair_labels,
        col = ifelse(pair_values >= 0.75, "#50B86C",
                     ifelse(pair_values >= 0.50, "#E8A838", "#D94A4A")),
        ylim = c(0, 1), ylab = "Sørensen Index",
        main = "Pairwise Sørensen Similarity",
        cex.names = 0.7)
abline(h = c(0.25, 0.50, 0.75), lty = 2, col = "grey50")
text(length(pair_values) * 1.3, c(0.25, 0.50, 0.75),
     labels = c("0.25", "0.50", "0.75"), cex = 0.7, col = "grey50")

par(old_par)

cat("\n=== Sørensen Similarity Analysis Complete ===\n")
