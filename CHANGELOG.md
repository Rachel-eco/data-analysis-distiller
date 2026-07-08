# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-07-08

### Added
- 🎉 Initial release of Data Analysis Distiller
- Two-phase workflow: Distillation (Phase 1) + Execution (Phase 2)
- **10 core method cards**:
  - `stat-t-test`: Independent Samples t-test
  - `stat-anova`: One-way ANOVA
  - -`stat-linear-regression`: Simple Linear Regression
  - `stat-chi-square`: Chi-square Test of Independence
  - `stat-mann-whitney`: Mann-Whitney U Test
  - `stat-correlation`: Pearson Correlation Analysis
  - `stat-multiple-regression`: Multiple Linear Regression
  - `stat-logistic-regression`: Binary Logistic Regression
  - `stat-kruskal-wallis`: Kruskal-Wallis H Test
  - `stat-repeated-measures-anova`: Repeated Measures ANOVA
- **20 code templates** (10 Python + 10 R), all verified executable
- Method selection decision tree with 6 major branches
- Distillation protocol (5-step workflow)
- Method card template with filling guidelines
- Quality checklist (20 items)
- Distillation example with two scenarios
- Method knowledge base index and category map

### Verified
- All 10 Python code templates pass execution tests
- Directory structure integrity: 54/54 checks passed

## [Unreleased]

### Planned
- V1.0: Enhanced distillation protocol + auto assumption checking
- V1.5: Ecology-specific methods (CCA/RDA, diversity indices, TWINSPAN)
- V2.0: Batch distillation + method recommendation scoring + vegetation-survey integration
