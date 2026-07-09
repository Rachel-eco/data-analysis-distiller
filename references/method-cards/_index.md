# 方法知识库总索引

> 自动维护 — 每次蒸馏入料后更新此文件
> 
> **分类原则**：统计方法（stat-/eco-前缀）与描述指数（index-前缀）分区存放，不混放。
> - `stat-*`：通用推断统计与描述统计方法
> - `eco-*`：生态学专用分析方法（排序、网络等）
> - `index-*`：有专有名称的描述性计算指数（多样性指数、相似性指数、环境指数等）

---

## 一、统计方法（stat- / eco-）

> 推断检验、回归分析、多元排序、群落分析方法——回答"差异是否显著""关系是什么""结构如何"

| method_id | 名称(中文) | 名称(英文) | 类别 | 标签 | 置信度 | 添加日期 |
|-----------|-----------|-----------|------|------|--------|---------|
| stat-t-test | 独立样本t检验 | Independent Samples t-test | 推断统计/均值比较 | 两组比较,连续变量,正态分布 | confirmed | 2026-07-08 |
| stat-anova | 单因素方差分析 | One-way ANOVA | 推断统计/均值比较 | 多组比较,连续变量,正态分布,方差齐性 | confirmed | 2026-07-08 |
| stat-two-way-anova | 双因素方差分析 | Two-way ANOVA | 推断统计/方差分析 | 多组比较,两因子,交互效应,连续变量,正态分布,方差齐性 | confirmed | 2026-07-08 |
| stat-tukey-hsd | Tukey HSD 事后多重比较 | Tukey's HSD Post Hoc Test | 推断统计/方差分析 | 多重比较,事后检验,方差分析后,控制FWER,等样本量 | confirmed | 2026-07-08 |
| stat-shapiro-wilk | Shapiro-Wilk 正态性检验 | Shapiro-Wilk Normality Test | 推断统计/前置检验 | 正态性,前置检验,分布检验,样本量小 | confirmed | 2026-07-08 |
| stat-spearman-correlation | Spearman 秩相关分析 | Spearman Rank Correlation Analysis | 描述统计/关联分析 | 非参数,秩相关,单调关系,等级变量,不要求正态 | confirmed | 2026-07-08 |
| stat-linear-regression | 简单线性回归 | Simple Linear Regression | 推断统计/回归分析 | 连续变量,线性关系,预测,相关 | confirmed | 2026-07-08 |
| stat-chi-square | 卡方独立性检验 | Chi-square Test of Independence | 推断统计/分类数据分析 | 分类变量,列联表,关联性,频数 | confirmed | 2026-07-08 |
| stat-mann-whitney | Mann-Whitney U 检验 | Mann-Whitney U Test | 推断统计/均值比较 | 两组比较,非正态,秩和检验,序数数据 | confirmed | 2026-07-08 |
| stat-correlation | Pearson 相关分析 | Pearson Correlation Analysis | 描述统计/关联分析 | 连续变量,线性关系,双变量,相关 | confirmed | 2026-07-08 |
| stat-multiple-regression | 多元线性回归 | Multiple Linear Regression | 推断统计/回归分析 | 连续变量,多自变量,预测,模型选择,共线性 | confirmed | 2026-07-08 |
| stat-logistic-regression | 逻辑回归（二项） | Binary Logistic Regression | 推断统计/回归分析 | 分类变量,二分类,概率,发生比,GLM | confirmed | 2026-07-08 |
| stat-kruskal-wallis | Kruskal-Wallis 检验 | Kruskal-Wallis H Test | 推断统计/均值比较 | 多组比较,非正态,秩和检验,方差不齐 | confirmed | 2026-07-08 |
| stat-repeated-measures-anova | 重复测量方差分析 | Repeated Measures ANOVA | 推断统计/均值比较 | 重复测量,纵向数据,组内设计,球形检验 | confirmed | 2026-07-08 |
| stat-exponential-regression | 指数回归（曲线估计） | Exponential Regression (Curve Estimation) | 推断统计/回归分析 | 连续变量,指数关系,曲线估计,生长模型,非线性回归 | approximate | 2026-07-09 |
| eco-nmds | 非度量多维标度排序 | Non-Metric Multidimensional Scaling | 多元分析/排序 | 排序,非线性,距离矩阵,群落结构,β多样性,无分布假设 | confirmed | 2026-07-08 |
| eco-permanova | 置换多元方差分析 | PERMANOVA | 推断统计/方差分析 | 多元方差,置换检验,距离矩阵,群落结构,非参数,β多样性 | confirmed | 2026-07-08 |
| eco-rda | 冗余分析 | Redundancy Analysis | 多元分析/排序 | 约束排序,环境解释,线性响应,VIF筛选,AIC选择,置换检验 | confirmed | 2026-07-08 |
| eco-co-occurrence-network | 共现网络分析 | Co-occurrence Network Analysis | 生态专用/群落分析 | 网络,共现,物种互作,关键物种,拓扑性质,稳健性 | confirmed | 2026-07-08 |
| eco-zi-pi | Zi-Pi 关键物种识别 | Zi-Pi Keystone Taxa Identification | 生态专用/群落分析 | 关键物种,网络模块,模块连接度,超级节点,网络枢纽 | confirmed | 2026-07-08 |
| eco-network-robustness | 网络稳健性分析 | Network Robustness Analysis | 生态专用/群落分析 | 网络稳健性,自然连通性,网络效率,临界移除,抗干扰 | confirmed | 2026-07-08 |

**统计方法合计**：21 条 | confirmed: 20 | approximate: 1

---

## 二、描述指数（index-）

> 有专有名称的描述性计算指标——回答"这个值是多少""多样性多高""相似度多大"
> 
> 与统计方法的区别：描述指数是对数据的直接计算/汇总，不涉及假设检验与p值。
> 用途：数据分析时推荐可计算的专门指标，或作为统计检验的输入变量。

| method_id | 名称(中文) | 名称(英文) | 类别 | 标签 | 置信度 | 添加日期 |
|-----------|-----------|-----------|------|------|--------|---------|
| index-shannon-wiener | Shannon-Wiener 多样性指数 | Shannon-Wiener Diversity Index | 描述指数/α多样性 | 信息熵,α多样性,群落多样性,物种丰富度,均匀度 | confirmed | 2026-07-09 |
| index-simpson | Simpson 多样性指数 | Simpson Diversity Index | 描述指数/α多样性 | 优势度,α多样性,群落多样性,常见种权重 | confirmed | 2026-07-09 |
| index-margalef | Margalef 丰富度指数 | Margalef Richness Index | 描述指数/α多样性 | 物种丰富度,α多样性,对数关系,简单直观 | confirmed | 2026-07-09 |
| index-pielou | Pielou 均匀度指数 | Pielou Evenness Index | 描述指数/α多样性 | 均匀度,α多样性,Shannon归一化,分布等均性 | confirmed | 2026-07-09 |
| index-berger-parker | Berger-Parker 优势度指数 | Berger-Parker Dominance Index | 描述指数/α多样性 | 优势度,α多样性,最丰物种占比,简单直观 | confirmed | 2026-07-09 |
| index-chao1 | Chao1 丰富度估计量 | Chao1 Richness Estimator | 描述指数/丰富度估计 | 丰富度估计,稀有种,未观测物种,下界估计,非参数 | confirmed | 2026-07-09 |
| index-ace | ACE 丰富度估计量 | Abundance-based Coverage Estimator | 描述指数/丰富度估计 | 丰富度估计,覆盖率,稀有种,样本完整性,非参数 | confirmed | 2026-07-09 |
| index-sorensen | Sørensen 相似性指数 | Sørensen Similarity Index | 描述指数/β多样性 | β多样性,相似性,存在缺失,群落比较,对称性 | confirmed | 2026-07-09 |
| index-jaccard | Jaccard 相似性指数 | Jaccard Similarity Index | 描述指数/β多样性 | β多样性,相似性,存在缺失,群落比较,集合论 | confirmed | 2026-07-09 |
| index-bray-curtis | Bray-Curtis 相异度 | Bray-Curtis Dissimilarity | 描述指数/β多样性 | β多样性,半度量,丰度差异,群落比较,排序基础 | confirmed | 2026-07-09 |
| index-importance-value | 重要值 | Importance Value (IV) | 描述指数/群落结构 | 相对多度,相对盖度,相对频度,群落结构,优势种 | confirmed | 2026-07-09 |
| index-ndvi | 归一化植被指数 | Normalized Difference Vegetation Index | 描述指数/环境指数 | 遥感,植被覆盖,近红外,红光波段,生态系统 | confirmed | 2026-07-09 |

**描述指数合计**：12 条 | confirmed: 12

---

## 总览

| 分类 | 前缀 | 数量 | 说明 |
|------|------|------|------|
| 统计方法 | stat- | 15 | 通用推断统计与描述统计 |
| 统计方法 | eco- | 6 | 生态学专用分析方法（排序、网络等） |
| 描述指数 | index- | 12 | 有专有名称的描述性计算指标 |
| **总计** | — | **33** | confirmed: 32 \| approximate: 1 |

---

### 来源论文

| 论文 | 蒸馏日期 | 提取方法数 |
|------|---------|-----------|
| Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070 | 2026-07-08 | 12 |
| 王文俊等 (2017) 云南松天然更新幼苗和幼树期的生长动态分析. 福建林业科技 44(3):75-81 | 2026-07-09 | 2 |
| 描述指数体系（生态学标准指数） | 2026-07-09 | 12 |
