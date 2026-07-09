# =============================================================================
# Importance Value Index (IVI)
# =============================================================================
#
# Description:
#   The Importance Value Index (IVI) is a composite measure that combines
#   three relative measures to quantify the ecological importance of each
#   species in a plant community. It is widely used in forest ecology and
#   phytosociology to rank species by their dominance.
#
# Formula:
#   IV = (RA + RC + RF) / 3
#   IVI = RA + RC + RF  (sum form, ranges 0-300)
#
#   Where:
#     RA = Relative Abundance (density) = (density_i / Σdensity) × 100
#     RC = Relative Cover (dominance)   = (cover_i / Σcover) × 100
#     RF = Relative Frequency           = (frequency_i / Σfrequency) × 100
#
#   density_i   = number of individuals of species i per unit area
#   cover_i     = basal area or canopy cover of species i
#   frequency_i = proportion of sampling units containing species i
#
# Range:
#   IV:  0 - 100 (average form)
#   IVI: 0 - 300 (sum form, more commonly reported)
#
# Use case:
#   - Identifying dominant species in forest communities
#   - Constructing importance value tables for phytosociological classification
#   - Comparing species importance across different stands or sites
#
# Reference:
#   Curtis & McIntosh (1951). Ecology, 32:476-496.
# =============================================================================

# ---- 1. Helper function -----------------------------------------------------
importance_value <- function(species, density, cover, frequency) {
  n <- length(species)

  # Relative measures (as percentages)
  RA <- (density / sum(density)) * 100
  RC <- (cover / sum(cover)) * 100
  RF <- (frequency / sum(frequency)) * 100

  # Importance Value (average form, 0-100)
  IV <- (RA + RC + RF) / 3

  # Importance Value Index (sum form, 0-300)
  IVI <- RA + RC + RF

  data.frame(
    Species    = species,
    Density    = density,
    Cover      = round(cover, 2),
    Frequency  = frequency,
    RA         = round(RA, 2),
    RC         = round(RC, 2),
    RF         = round(RF, 2),
    IV         = round(IV, 2),
    IVI        = round(IVI, 2)
  )
}

# ---- 2. Test data: temperate deciduous forest plot --------------------------
# Data from a 1-ha forest sampling plot with 10 subplots
# density = stems/ha, cover = basal area (m²/ha), frequency = subplots present / 10

species_data <- data.frame(
  Species    = c("Quercus_robur", "Fagus_sylvatica", "Fraxinus_excelsior",
                 "Acer_pseudoplatanus", "Tilia_cordata", "Carpinus_betulus",
                 "Betula_pendula", "Prunus_avium", "Sorbus_aucuparia",
                 "Ulmus_glabra", "Ilex_aquifolium", "Corylus_avellana"),
  Density    = c(85, 120, 45, 60, 30, 70, 15, 25, 10, 8, 40, 55),
  Cover      = c(18.5, 12.3, 6.8, 4.2, 3.5, 2.8, 1.5, 1.2, 0.8, 0.5, 1.0, 0.6),
  Frequency  = c(9, 10, 7, 8, 5, 8, 3, 4, 2, 2, 6, 7),
  stringsAsFactors = FALSE
)

cat("=== Test Data: Forest Plot Species Data ===\n")
print(species_data)

# ---- 3. Calculate Importance Values -----------------------------------------
iv_table <- importance_value(
  species_data$Species,
  species_data$Density,
  species_data$Cover,
  species_data$Frequency
)

# Sort by IVI (descending) — most important species first
iv_table <- iv_table[order(-iv_table$IVI), ]

cat("\n=== Importance Value Table (sorted by IVI) ===\n\n")
print(iv_table, row.names = FALSE)

# ---- 4. Verify totals -------------------------------------------------------
cat("\n=== Verification ===\n")
cat(sprintf("  Σ RA  = %.2f (should be 100)\n", sum(iv_table$RA)))
cat(sprintf("  Σ RC  = %.2f (should be 100)\n", sum(iv_table$RC)))
cat(sprintf("  Σ RF  = %.2f (should be 100)\n", sum(iv_table$RF)))
cat(sprintf("  Σ IVI = %.2f (should be 300)\n", sum(iv_table$IVI)))

# ---- 5. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n\n")

# Top 3 dominant species
top3 <- head(iv_table, 3)
cat("Top 3 dominant species:\n")
for (i in seq_len(nrow(top3))) {
  r <- top3[i, ]
  cat(sprintf("  %d. %s (IVI = %.1f): RA=%.1f%%, RC=%.1f%%, RF=%.1f%%\n",
              i, gsub("_", " ", r$Species), r$IVI, r$RA, r$RC, r$RF))

  # Identify which component contributes most
  components <- c(RA = r$RA, RC = r$RC, RF = r$RF)
  dominant_comp <- names(which.max(components))
  comp_labels <- c(RA = "abundance/density", RC = "cover/basal area", RF = "frequency")
  cat(sprintf("     Dominance driven by: %s\n", comp_labels[dominant_comp]))
}

# Rare/unimportant species
cat("\nLeast important species (IVI < 10):\n")
minor <- iv_table[iv_table$IVI < 10, ]
if (nrow(minor) > 0) {
  for (i in seq_len(nrow(minor))) {
    cat(sprintf("  - %s (IVI = %.1f)\n",
                gsub("_", " ", minor$Species[i]), minor$IVI[i]))
  }
} else {
  cat("  None — all species have IVI ≥ 10\n")
}

# Cumulative importance
iv_table$Cumulative_IVI <- cumsum(iv_table$IVI)
cat(sprintf("\nTop 3 species account for %.1f%% of total IVI (300)\n",
            iv_table$Cumulative_IVI[3]))

# ---- 6. Visualization -------------------------------------------------------
old_par <- par(mfrow = c(1, 2), mar = c(8, 4, 4, 2))

# Panel 1: Stacked bar chart of RA, RC, RF components
species_labels <- gsub("_", " ", iv_table$Species)
barplot_data <- rbind(iv_table$RA, iv_table$RC, iv_table$RF)
colnames(barplot_data) <- species_labels

bp <- barplot(
  barplot_data,
  col = c("#4A90D9", "#E8A838", "#50B86C"),
  ylim = c(0, max(iv_table$IVI) * 1.15),
  ylab = "Importance Value Index (IVI)",
  main = "IVI Decomposition by Species",
  las = 2, cex.names = 0.7
)
# Add IVI values on top
text(bp, iv_table$IVI + 2, labels = sprintf("%.0f", iv_table$IVI),
     cex = 0.7, adj = c(0.5, 0))
legend("topright", legend = c("Rel. Abundance", "Rel. Cover", "Rel. Frequency"),
       fill = c("#4A90D9", "#E8A838", "#50B86C"), cex = 0.75)

# Panel 2: Rank-abundance style plot (Whittaker plot)
par(mar = c(8, 4, 4, 2))
plot(1:nrow(iv_table), iv_table$IVI,
     type = "b", pch = 19, col = "#4A90D9", lwd = 2,
     xlab = "Species Rank", ylab = "Importance Value (IV)",
     main = "Importance Value Rank Plot",
     xaxt = "n", cex = 1.2)
axis(1, at = 1:nrow(iv_table), labels = species_labels, las = 2, cex.axis = 0.7)
# Add horizontal lines for interpretation
abline(h = c(10, 20, 30), lty = 2, col = "grey60")
text(nrow(iv_table) + 0.5, c(10, 20, 30), labels = c("10", "20", "30"),
     cex = 0.7, col = "grey60", xpd = TRUE)

par(old_par)

cat("\n=== Importance Value Analysis Complete ===\n")
