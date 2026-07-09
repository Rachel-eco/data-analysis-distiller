# =============================================================================
# Jaccard Similarity Index
# =============================================================================
#
# Description:
#   The Jaccard index measures similarity between two communities based on
#   presence-absence data. It is defined as the ratio of shared species to
#   the total number of unique species across both communities.
#
# Formula:
#   J = c / (A + B - c)
#
#   Where:
#     c = number of species shared by both communities
#     A = total number of species in community A
#     B = total number of species in community B
#     A + B - c = total unique species in the union
#
# Range: [0, 1]
#   0 = completely dissimilar (no shared species)
#   1 = identical species composition
#
# Relationship to Sørensen:
#   J = S / (2 - S)  where S is the Sørensen index
#   Jaccard is always ≤ Sørensen for the same pair
#
# Use case:
#   - Comparing species composition between sites
#   - Cluster analysis and ordination input
#   - Standard in many biodiversity and biogeography studies
#
# Reference:
#   Jaccard (1912). New Phytologist, 11:37-50.
# =============================================================================

# ---- 1. Helper function -----------------------------------------------------
jaccard_index <- function(comm1, comm2) {
  # Convert to presence-absence (binary)
  pa1 <- as.integer(comm1 > 0)
  pa2 <- as.integer(comm2 > 0)

  A <- sum(pa1)              # species in community 1
  B <- sum(pa2)              # species in community 2
  c_shared <- sum(pa1 & pa2) # shared species
  union_ab <- A + B - c_shared # species in union

  if (union_ab == 0) return(NA)

  index <- c_shared / union_ab

  list(
    index     = index,
    A_only    = A - c_shared,
    B_only    = B - c_shared,
    shared    = c_shared,
    union     = union_ab,
    A_total   = A,
    B_total   = B
  )
}

# ---- 2. Test data: presence-absence for 4 wetland sites ---------------------
# Different wetland types with varying species overlap

species <- c(
  "Phragmites_australis", "Typha_latifolia", "Carex_rostrata",
  "Juncus_effusus", "Sphagnum_palustre", "Drosera_rotundifolia",
  "Eriophorum_vaginatum", "Vaccinium_oxycoccos", "Menyanthes_trifoliata",
  "Potamogeton_natans", "Nuphar_lutea", "Myriophyllum_spicatum",
  "Ranunculus_aquatilis", "Alisma_plantago", "Sagittaria_sagittifolia"
)

presence_absence <- data.frame(
  Fen = c(1,1,1,1,1,1,1,1,1,0,0,0,0,0,0),
  Bog = c(0,0,0,1,1,1,1,1,0,0,0,0,0,0,0),
  Marsh = c(1,1,1,1,0,0,0,0,1,0,0,0,0,1,1),
  Pond = c(0,0,0,0,0,0,0,0,1,1,1,1,1,1,0),
  row.names = species
)

cat("=== Test Data: Wetland Presence-Absence Matrix ===\n")
print(presence_absence)

# ---- 3. Calculate pairwise Jaccard similarity -------------------------------
sites <- names(presence_absence)
n_sites <- length(sites)

# Initialize matrices
jaccard_matrix <- matrix(NA, nrow = n_sites, ncol = n_sites,
                         dimnames = list(sites, sites))
diag(jaccard_matrix) <- 1.0

# Also compute Jaccard dissimilarity (1 - J) for distance-based methods
jaccard_dissim <- matrix(NA, nrow = n_sites, ncol = n_sites,
                         dimnames = list(sites, sites))
diag(jaccard_dissim) <- 0.0

cat("\n=== Pairwise Jaccard Similarity ===\n\n")

for (i in 1:(n_sites - 1)) {
  for (j in (i + 1):n_sites) {
    res <- jaccard_index(presence_absence[[i]], presence_absence[[j]])
    jaccard_matrix[i, j] <- res$index
    jaccard_matrix[j, i] <- res$index
    jaccard_dissim[i, j] <- 1 - res$index
    jaccard_dissim[j, i] <- 1 - res$index

    cat(sprintf("  %s vs %s:\n", sites[i], sites[j]))
    cat(sprintf("    Shared = %d, A-only = %d, B-only = %d, Union = %d\n",
                res$shared, res$A_only, res$B_only, res$union))
    cat(sprintf("    Jaccard = %d / %d = %.4f\n",
                res$shared, res$union, res$index))
    cat(sprintf("    Jaccard dissimilarity = %.4f\n", 1 - res$index))
  }
}

cat("\n=== Jaccard Similarity Matrix ===\n")
print(round(jaccard_matrix, 4))

cat("\n=== Jaccard Dissimilarity Matrix ===\n")
print(round(jaccard_dissim, 4))

# ---- 4. Verify relationship with Sørensen -----------------------------------
cat("\n=== Jaccard-Sørensen Relationship Check ===\n")
cat("Formula: J = S / (2 - S), where S = Sørensen index\n\n")

for (i in 1:(n_sites - 1)) {
  for (j in (i + 1):n_sites) {
    J <- jaccard_matrix[i, j]
    S_from_J <- 2 * J / (1 + J)  # Sørensen from Jaccard
    J_from_S <- J                 # should match
    cat(sprintf("  %s vs %s: J=%.4f, Sørensen(imputed)=%.4f\n",
                sites[i], sites[j], J, S_from_J))
  }
}

# ---- 5. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n")
cat("Jaccard index scale:\n")
cat("  0.00 - 0.25 : Very low similarity (high species turnover)\n")
cat("  0.25 - 0.50 : Low-to-moderate similarity\n")
cat("  0.50 - 0.75 : Moderate-to-high similarity\n")
cat("  0.75 - 1.00 : High similarity (nearly identical composition)\n\n")

for (i in 1:(n_sites - 1)) {
  for (j in (i + 1):n_sites) {
    val <- jaccard_matrix[i, j]
    if (val >= 0.75) level <- "High"
    else if (val >= 0.50) level <- "Moderate"
    else if (val >= 0.25) level <- "Low"
    else level <- "Very low"

    cat(sprintf("  %s vs %s: J=%.3f, D=%.3f -> %s similarity\n",
                sites[i], sites[j], val, 1 - val, level))
  }
}

# ---- 6. Visualization -------------------------------------------------------
old_par <- par(mfrow = c(1, 2), mar = c(5, 4, 4, 2))

# Panel 1: Heatmap of Jaccard similarity
image(1:n_sites, 1:n_sites, jaccard_matrix,
      col = colorRampPalette(c("#FFFFFF", "#E8A838", "#8B4513"))(100),
      xlab = "", ylab = "", main = "Jaccard Similarity Heatmap",
      axes = FALSE, zlim = c(0, 1))
axis(1, at = 1:n_sites, labels = sites, las = 2, cex.axis = 0.9)
axis(2, at = 1:n_sites, labels = sites, las = 2, cex.axis = 0.9)
for (i in 1:n_sites) {
  for (j in 1:n_sites) {
    text(i, j, sprintf("%.2f", jaccard_matrix[i, j]), cex = 0.9)
  }
}

# Panel 2: Cluster dendrogram from Jaccard dissimilarity
# Convert to dist object and perform hierarchical clustering
jaccard_dist <- as.dist(jaccard_dissim)
hc <- hclust(jaccard_dist, method = "average")
plot(hc, main = "Cluster Dendrogram (Jaccard Dissimilarity)",
     xlab = "Wetland Site", ylab = "Dissimilarity",
     sub = "", cex = 0.9)

par(old_par)

cat("\n=== Jaccard Similarity Analysis Complete ===\n")
