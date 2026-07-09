# =============================================================================
# Bray-Curtis Dissimilarity Index
# =============================================================================
#
# Description:
#   The Bray-Curtis dissimilarity quantifies the compositional dissimilarity
#   between two communities based on abundance data. Unlike Jaccard/Sørensen,
#   it accounts for species abundances, not just presence-absence.
#
# Formula:
#   BC = Σ|xi - yi| / Σ(xi + yi)
#
#   Where:
#     xi = abundance of species i in community 1
#     yi = abundance of species i in community 2
#     Summation is over all species present in either community
#
# Range: [0, 1]
#   0 = identical communities (same species at same abundances)
#   1 = completely dissimilar (no shared species)
#
# Properties:
#   - Not a true metric (does not satisfy triangle inequality)
#   - Is a semimetric; can be transformed to a metric: sqrt(BC)
#   - Sensitive to abundant species; less influenced by rare species
#   - Also known as the "Steinhaus" distance in some literature
#
# Use case:
#   - Most widely used dissimilarity in community ecology
#   - Input for NMDS ordination (metaMDS in vegan)
#   - PERMANOVA / ADONIS tests
#   - Comparing communities where abundance matters
#
# Reference:
#   Bray & Curtis (1957). Ecological Monographs, 27:325-349.
# =============================================================================

# ---- 1. Helper function (manual calculation for clarity) --------------------
bray_curtis <- function(comm1, comm2) {
  numerator <- sum(abs(comm1 - comm2))
  denominator <- sum(comm1 + comm2)

  if (denominator == 0) return(NA)

  bc <- numerator / denominator

  list(
    dissimilarity = bc,
    similarity    = 1 - bc,
    numerator     = numerator,
    denominator   = denominator
  )
}

# ---- 2. Load vegan for verification and ordination --------------------------
if (!requireNamespace("vegan", quietly = TRUE)) {
  install.packages("vegan", repos = "https://cloud.r-project.org")
}
library(vegan)

# ---- 3. Test data: species abundance across 5 stream sites ------------------
# Macroinvertebrate counts from 5 stream sampling sites

taxa <- c(
  "Baetis_rhodani", "Ephemerella_ignita", "Gammarus_pulex",
  "Hydropsyche_spp", "Rhyacophila_dorsalis", "Simulium_spp",
  "Chironomidae", "Ancylus_fluviatilis", "Limnephilidae",
  "Dicranota_spp", "Nemoura_spp", "Leuctra_spp",
  "Perlidae", "Elmidae", "Oligochaeta"
)

abundance_data <- data.frame(
  Site_Up1 = c(120, 85, 200, 45, 30, 150, 300, 20, 15, 10, 40, 35, 25, 50, 80),
  Site_Up2 = c(110, 90, 180, 50, 35, 140, 280, 25, 18, 12, 38, 30, 22, 55, 75),
  Site_Mid = c(60, 40, 100, 80, 60, 200, 350, 50, 40, 30, 20, 15, 10, 30, 120),
  Site_Down1 = c(30, 15, 50, 60, 40, 250, 400, 80, 60, 45, 10, 8, 5, 20, 150),
  Site_Down2 = c(25, 10, 40, 55, 35, 260, 420, 85, 65, 50, 8, 5, 3, 15, 160),
  row.names = taxa
)

cat("=== Test Data: Macroinvertebrate Abundance Matrix ===\n")
print(abundance_data)

# ---- 4. Calculate pairwise Bray-Curtis dissimilarity ------------------------
sites <- names(abundance_data)
n_sites <- length(sites)

bc_matrix <- matrix(NA, nrow = n_sites, ncol = n_sites,
                    dimnames = list(sites, sites))
diag(bc_matrix) <- 0.0

cat("\n=== Pairwise Bray-Curtis Dissimilarity ===\n\n")

for (i in 1:(n_sites - 1)) {
  for (j in (i + 1):n_sites) {
    res <- bray_curtis(abundance_data[[i]], abundance_data[[j]])
    bc_matrix[i, j] <- res$dissimilarity
    bc_matrix[j, i] <- res$dissimilarity

    cat(sprintf("  %s vs %s:\n", sites[i], sites[j]))
    cat(sprintf("    Σ|xi-yi| = %d, Σ(xi+yi) = %d\n",
                res$numerator, res$denominator))
    cat(sprintf("    BC = %.4f (similarity = %.4f)\n",
                res$dissimilarity, res$similarity))
  }
}

cat("\n=== Bray-Curtis Dissimilarity Matrix ===\n")
print(round(bc_matrix, 4))

# ---- 5. Verify with vegan ---------------------------------------------------
cat("\n=== Verification with vegan::vegdist() ===\n")
bc_vegan <- as.matrix(vegdist(t(abundance_data), method = "bray"))
print(round(bc_vegan, 4))

max_diff <- max(abs(bc_matrix - bc_vegan))
cat(sprintf("\nMax absolute difference (manual vs vegan): %.2e\n", max_diff))
if (max_diff < 1e-10) {
  cat("✓ Manual calculation matches vegan perfectly.\n")
} else {
  cat("✗ Discrepancy detected — check implementation.\n")
}

# ---- 6. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n")
cat("Bray-Curtis dissimilarity scale:\n")
cat("  0.00 - 0.20 : Very similar (nearly identical composition & abundance)\n")
cat("  0.20 - 0.40 : Similar\n")
cat("  0.40 - 0.60 : Moderately dissimilar\n")
cat("  0.60 - 0.80 : Dissimilar\n")
cat("  0.80 - 1.00 : Very dissimilar (almost no shared species/abundance)\n\n")

for (i in 1:(n_sites - 1)) {
  for (j in (i + 1):n_sites) {
    val <- bc_matrix[i, j]
    if (val >= 0.80) level <- "Very dissimilar"
    else if (val >= 0.60) level <- "Dissimilar"
    else if (val >= 0.40) level <- "Moderately dissimilar"
    else if (val >= 0.20) level <- "Similar"
    else level <- "Very similar"

    cat(sprintf("  %s vs %s: BC=%.3f -> %s\n",
                sites[i], sites[j], val, level))
  }
}

# ---- 7. Visualization -------------------------------------------------------
old_par <- par(mfrow = c(1, 2), mar = c(5, 4, 4, 2))

# Panel 1: Heatmap of Bray-Curtis dissimilarity
image(1:n_sites, 1:n_sites, bc_matrix,
      col = colorRampPalette(c("#F7FBFF", "#6BAED6", "#08306B"))(100),
      xlab = "", ylab = "", main = "Bray-Curtis Dissimilarity Heatmap",
      axes = FALSE, zlim = c(0, 1))
axis(1, at = 1:n_sites, labels = sites, las = 2, cex.axis = 0.8)
axis(2, at = 1:n_sites, labels = sites, las = 2, cex.axis = 0.8)
for (i in 1:n_sites) {
  for (j in 1:n_sites) {
    text(i, j, sprintf("%.2f", bc_matrix[i, j]), cex = 0.85,
         col = ifelse(bc_matrix[i, j] > 0.5, "white", "black"))
  }
}

# Panel 2: NMDS ordination based on Bray-Curtis
set.seed(42)
nmds <- metaMDS(t(abundance_data), distance = "bray", k = 2,
                 trace = FALSE, autotransform = TRUE)

plot(nmds, type = "n", main = "NMDS Ordination (Bray-Curtis)")
points(nmds, col = c("#D94A4A", "#E8A838", "#50B86C", "#4A90D9", "#8B5CF6"),
       pch = 19, cex = 1.5)
text(nmds, labels = sites, pos = 3, cex = 0.8)
# Add stress value
text(par("usr")[1], par("usr")[4],
     labels = sprintf("Stress = %.3f", nmds$stress),
     adj = c(0, 1), cex = 0.9, col = "grey30")

par(old_par)

cat("\n=== Bray-Curtis Dissimilarity Analysis Complete ===\n")
