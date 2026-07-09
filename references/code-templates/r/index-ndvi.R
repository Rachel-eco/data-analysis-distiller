# =============================================================================
# NDVI (Normalized Difference Vegetation Index)
# =============================================================================
#
# Description:
#   NDVI is a widely used remote sensing index that quantifies vegetation
#   greenness and vigor by exploiting the characteristic spectral reflectance
#   of live vegetation: high reflectance in the NIR band and low reflectance
#   in the Red band.
#
# Formula:
#   NDVI = (NIR - Red) / (NIR + Red)
#
#   Where:
#     NIR = near-infrared reflectance band
#     Red = red visible reflectance band
#
# Range: [-1, +1]
#   -1.0 to 0.0 : Water, snow, clouds, bare soil, rock
#    0.0 to 0.1  : Bare soil / sparse vegetation
#    0.1 to 0.3  : Shrubs / grassland / senescing vegetation
#    0.3 to 0.6  : Moderate vegetation (open canopy)
#    0.6 to 0.8  : Dense / healthy vegetation (closed canopy)
#    0.8 to 1.0  : Very dense, peak green vegetation
#
# Use case:
#   - Monitoring vegetation health and phenology
#   - Land cover classification
#   - Detecting deforestation / land degradation
#   - Agricultural crop monitoring and yield estimation
#
# Reference:
#   Rouse et al. (1974). Proceedings of the 3rd ERTS Symposium, NASA SP-351.
# =============================================================================

# ---- 1. Helper function -----------------------------------------------------
calculate_ndvi <- function(red, nir) {
  # Input validation
  if (any(red < 0) || any(nir < 0)) {
    warning("Reflectance values should be non-negative.")
  }

  denominator <- nir + red
  ndvi <- ifelse(denominator == 0, NA, (nir - red) / denominator)

  ndvi
}

# Classify NDVI into land cover categories
classify_ndvi <- function(ndvi) {
  cut(ndvi,
      breaks = c(-Inf, 0, 0.1, 0.3, 0.6, 0.8, Inf),
      labels = c("Water/Bare", "Sparse", "Shrubland", "Moderate", "Dense", "Very Dense"),
      right = TRUE
  )
}

# ---- 2. Test data: simulated pixel reflectance for a landscape transect -----
# 50-pixel transect across: water -> bare soil -> grassland -> forest -> dense forest

set.seed(123)
n_pixels <- 50

# Simulate a landscape gradient with realistic reflectance values
# Red and NIR reflectance ranges (typical for Landsat-like sensors, 0-1 scale)
landscape_type <- rep(NA, n_pixels)
red_band <- numeric(n_pixels)
nir_band <- numeric(n_pixels)

# Water (pixels 1-8): low NIR, moderate Red
landscape_type[1:8] <- "Water"
red_band[1:8]  <- 0.02 + runif(8, 0, 0.03)
nir_band[1:8]  <- 0.01 + runif(8, 0, 0.02)

# Bare soil (pixels 9-15): moderate both, Red > NIR
landscape_type[9:15] <- "Bare Soil"
red_band[9:15]  <- 0.15 + runif(7, 0, 0.05)
nir_band[9:15]  <- 0.12 + runif(7, 0, 0.04)

# Grassland (pixels 16-25): moderate NDVI
landscape_type[16:25] <- "Grassland"
red_band[16:25]  <- 0.08 + runif(10, 0, 0.03)
nir_band[16:25]  <- 0.18 + runif(10, 0, 0.05)

# Open forest (pixels 26-35): moderate-high NDVI
landscape_type[26:35] <- "Open Forest"
red_band[26:35]  <- 0.04 + runif(10, 0, 0.02)
nir_band[26:35]  <- 0.25 + runif(10, 0, 0.06)

# Dense forest (pixels 36-50): high NDVI
landscape_type[36:50] <- "Dense Forest"
red_band[36:50]  <- 0.02 + runif(15, 0, 0.015)
nir_band[36:50]  <- 0.35 + runif(15, 0, 0.08)

cat("=== Test Data: Simulated Landscape Transect (50 pixels) ===\n\n")
transect_data <- data.frame(
  Pixel = 1:n_pixels,
  Landscape = landscape_type,
  Red = round(red_band, 4),
  NIR = round(nir_band, 4)
)
print(head(transect_data, 10))
cat("  ... (showing first 10 of 50 pixels)\n")

# ---- 3. Calculate NDVI ------------------------------------------------------
transect_data$NDVI <- round(calculate_ndvi(red_band, nir_band), 4)
transect_data$Class <- as.character(classify_ndvi(transect_data$NDVI))

cat("\n=== NDVI Calculation Results ===\n\n")
print(transect_data)

# ---- 4. Summary statistics by landscape type --------------------------------
cat("\n=== NDVI Summary by Landscape Type ===\n\n")
summary_stats <- aggregate(NDVI ~ Landscape, data = transect_data, FUN = function(x) {
  c(Mean = mean(x), SD = sd(x), Min = min(x), Max = max(x))
})
summary_stats <- do.call(data.frame, summary_stats)
colnames(summary_stats) <- c("Landscape", "Mean_NDVI", "SD", "Min", "Max")
summary_stats$Mean_NDVI <- round(summary_stats$Mean_NDVI, 4)
summary_stats$SD <- round(summary_stats$SD, 4)
summary_stats$Min <- round(summary_stats$Min, 4)
summary_stats$Max <- round(summary_stats$Max, 4)
print(summary_stats, row.names = FALSE)

# ---- 5. Result interpretation -----------------------------------------------
cat("\n=== Interpretation ===\n\n")
cat("NDVI classification thresholds:\n")
cat("  < 0.0  : Water, snow, clouds\n")
cat("  0.0-0.1: Bare soil, rock, artificial surfaces\n")
cat("  0.1-0.3: Shrubs, grassland, senescing crops\n")
cat("  0.3-0.6: Open canopy, moderate vegetation\n")
cat("  0.6-0.8: Dense, healthy vegetation\n")
cat("  > 0.8  : Very dense, peak greenness\n\n")

for (i in seq_len(nrow(summary_stats))) {
  r <- summary_stats[i, ]
  cat(sprintf("  %s: Mean NDVI = %.3f (range: %.3f - %.3f)\n",
              r$Landscape, r$Mean_NDVI, r$Min, r$Max))
}

# Overall transect statistics
cat(sprintf("\n  Overall: Mean NDVI = %.3f, SD = %.3f\n",
            mean(transect_data$NDVI), sd(transect_data$NDVI)))

# ---- 6. Visualization -------------------------------------------------------
old_par <- par(mfrow = c(2, 2), mar = c(5, 4, 4, 2))

# Panel 1: NDVI profile along transect
plot(transect_data$Pixel, transect_data$NDVI,
     type = "l", lwd = 2, col = "#50B86C",
     xlab = "Pixel Position (Transect)", ylab = "NDVI",
     main = "NDVI Profile Along Transect",
     ylim = c(-0.5, 1.0))
# Add classification bands
rect(par("usr")[1], -0.5, par("usr")[2], 0, col = rgb(0,0,1,0.08), border = NA)
rect(par("usr")[1], 0, par("usr")[2], 0.1, col = rgb(0.6,0.4,0.2,0.08), border = NA)
rect(par("usr")[1], 0.1, par("usr")[2], 0.3, col = rgb(0.8,0.8,0,0.08), border = NA)
rect(par("usr")[1], 0.3, par("usr")[2], 0.6, col = rgb(0,0.5,0,0.08), border = NA)
rect(par("usr")[1], 0.6, par("usr")[2], 0.8, col = rgb(0,0.7,0,0.08), border = NA)
rect(par("usr")[1], 0.8, par("usr")[2], 1.0, col = rgb(0,0.9,0,0.08), border = NA)
points(transect_data$Pixel, transect_data$NDVI, pch = 20, cex = 0.8, col = "#50B86C")
abline(h = c(0, 0.1, 0.3, 0.6, 0.8), lty = 2, col = "grey50", lwd = 0.8)

# Panel 2: NIR vs Red scatter plot (spectral space)
plot(transect_data$Red, transect_data$NIR,
     pch = 19, cex = 1.2,
     col = rainbow(5)[as.numeric(factor(landscape_type))],
     xlab = "Red Reflectance", ylab = "NIR Reflectance",
     main = "NIR vs. Red Spectral Space")
# Add 1:1 line (NDVI = 0)
abline(0, 1, lty = 2, col = "grey50")
text(0.15, 0.17, "NDVI = 0", cex = 0.7, col = "grey50")
legend("topleft", legend = unique(landscape_type),
       col = rainbow(5)[1:length(unique(landscape_type))],
       pch = 19, cex = 0.75)

# Panel 3: NDVI histogram with classification
hist(transect_data$NDVI, breaks = 20,
     col = "#4A90D9", border = "white",
     xlab = "NDVI", main = "NDVI Distribution",
     xlim = c(-0.5, 1.0))
abline(v = c(0, 0.1, 0.3, 0.6, 0.8), lty = 2, col = "red", lwd = 1.5)

# Panel 4: Box plot by landscape type
boxplot(NDVI ~ Landscape, data = transect_data,
        col = c("#4A90D9", "#E8A838", "#50B86C", "#D94A4A", "#8B5CF6"),
        ylab = "NDVI", main = "NDVI by Landscape Type",
        las = 2, cex.axis = 0.8)
abline(h = c(0, 0.1, 0.3, 0.6, 0.8), lty = 2, col = "grey50")

par(old_par)

cat("\n=== NDVI Analysis Complete ===\n")
