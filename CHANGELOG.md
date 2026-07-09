# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2026-07-09

### Added
- 🆕 **描述指数独立入库体系**：有专有名称的描述性计算指标（多样性、相似性、环境指数等）使用 `index-` 前缀独立分区存放，与统计方法（`stat-`/`eco-`）不混放
- 🆕 **12 条描述指数卡片**：
  - `index-shannon-wiener`: Shannon-Wiener 多样性指数
  - `index-simpson`: Simpson 多样性指数
  - `index-margalef`: Margalef 丰富度指数
  - `index-pielou`: Pielou 均匀度指数
  - `index-berger-parker`: Berger-Parker 优势度指数
  - `index-chao1`: Chao1 丰富度估计量
  - `index-ace`: ACE 丰富度估计量
  - `index-sorensen`: Sørensen 相似性指数
  - `index-jaccard`: Jaccard 相似性指数
  - `index-bray-curtis`: Bray-Curtis 相异度
  - `index-importance-value`: 重要值 (IV)
  - `index-ndvi`: 归一化植被指数 (NDVI)
- 🆕 **24 个代码模板**（12 Python + 12 R），覆盖全部描述指数，均验证可执行
- 🆕 **5 条新增统计方法卡片**：
  - `stat-two-way-anova`: 双因素方差分析
  - `stat-tukey-hsd`: Tukey HSD 事后多重比较
  - `stat-shapiro-wilk`: Shapiro-Wilk 正态性检验
  - `stat-spearman-correlation`: Spearman 秩相关分析
  - `stat-exponential-regression`: 指数回归（曲线估计）
- 🆕 **10 个新增统计方法代码模板**（5 Python + 5 R）
- 🆕 **Phase 2 指数推荐分支**：决策树新增描述指数路由，支持"算什么指数""推荐指标"触发
- 🆕 **双模板体系**：`method-card-template.md` 区分统计方法卡片模板与描述指数卡片模板
- 🆕 **蒸馏协议升级**：`distillation-protocol.md` 新增 Step 2B 描述指数识别分支与分类判断规则

### Changed
- ⬆️ 版本号从 `v1.0.0` 升级至 `v1.1.0`
- 🔄 `_index.md` 总索引重构为双分区（统计方法 + 描述指数）
- 🔄 `_category-map.md` 分类图谱新增描述指数顶层分类（α多样性 / 丰富度估计 / β多样性 / 群落结构 / 环境指数）
- 🔄 `decision-tree.md` 决策树新增指数计算分支
- 🔄 `distillation-protocol.md` 核心原则更新为"分类提取、分区入库、不混放"

### Verified
- All 22 Python code templates pass execution tests
- Directory structure integrity: 88/88 checks passed
- Security scan: 0 hardcoded paths, 0 credentials, 0 internal identifiers, 0 network dependencies

### Summary
| Metric | v1.0.0 | v1.1.0 | Δ |
|--------|--------|--------|---|
| Method cards | 10 | 33 (+23) | stat-15, eco-6, index-12 |
| Code templates | 20 | 44 (+24) | Python 22, R 22 |
| Total files | 54 | 98 (+44) | |
| Total size | ~50 KB | 799.1 KB | |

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
- V1.2: CCA 典范对应分析 + TWINSPAN 群落分类
- V1.5: Batch distillation + method recommendation scoring + vegetation-survey integration
- V2.0: Interactive decision tree UI + auto report generation
