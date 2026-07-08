# 方法知识库总索引

> 自动维护 — 每次蒸馏入料后更新此文件

| method_id | 名称(中文) | 名称(英文) | 类别 | 标签 | 置信度 | 添加日期 |
|-----------|-----------|-----------|------|------|--------|---------|
| stat-t-test | 独立样本t检验 | Independent Samples t-test | 推断统计/均值比较 | 两组比较,连续变量,正态分布 | confirmed | 2026-07-08 |
| stat-anova | 单因素方差分析 | One-way ANOVA | 推断统计/均值比较 | 多组比较,连续变量,正态分布,方差齐性 | confirmed | 2026-07-08 |
| stat-two-way-anova | 双因素方差分析 | Two-way ANOVA | 推断统计/方差分析 | 多组比较,两因子,交互效应,连续变量,正态分布,方差齐性 | confirmed | 2026-07-08 |
| stat-tukey-hsd | Tukey HSD 事后多重比较 | Tukey's HSD Post Hoc Test | 推断统计/方差分析 | 多重比较,事后检验,方差分析后,控制FWER,等样本量 | confirmed | 2026-07-08 |
| stat-shapiro-wilk | Shapiro-Wilk 正态性检验 | Shapiro-Wilk Normality Test | 推断统计/均值比较 | 正态性,前置检验,分布检验,样本量小 | confirmed | 2026-07-08 |
| stat-spearman-correlation | Spearman 秩相关分析 | Spearman Rank Correlation Analysis | 描述统计/关联分析 | 非参数,秩相关,单调关系,等级变量,不要求正态 | confirmed | 2026-07-08 |
| stat-permanova | 置换多元方差分析 | PERMANOVA | 推断统计/方差分析 | 多元方差,置换检验,距离矩阵,群落结构,非参数,β多样性 | confirmed | 2026-07-08 |
| stat-linear-regression | 简单线性回归 | Simple Linear Regression | 推断统计/回归分析 | 连续变量,线性关系,预测,相关 | confirmed | 2026-07-08 |
| stat-chi-square | 卡方独立性检验 | Chi-square Test of Independence | 推断统计/分类数据分析 | 分类变量,列联表,关联性,频数 | confirmed | 2026-07-08 |
| stat-mann-whitney | Mann-Whitney U 检验 | Mann-Whitney U Test | 推断统计/均值比较 | 两组比较,非正态,秩和检验,序数数据 | confirmed | 2026-07-08 |
| stat-correlation | Pearson 相关分析 | Pearson Correlation Analysis | 描述统计/关联分析 | 连续变量,线性关系,双变量,相关 | confirmed | 2026-07-08 |
| stat-multiple-regression | 多元线性回归 | Multiple Linear Regression | 推断统计/回归分析 | 连续变量,多自变量,预测,模型选择,共线性 | confirmed | 2026-07-08 |
| stat-logistic-regression | 逻辑回归（二项） | Binary Logistic Regression | 推断统计/回归分析 | 分类变量,二分类,概率,发生比,GLM | confirmed | 2026-07-08 |
| stat-kruskal-wallis | Kruskal-Wallis 检验 | Kruskal-Wallis H Test | 推断统计/均值比较 | 多组比较,非正态,秩和检验,方差不齐 | confirmed | 2026-07-08 |
| stat-repeated-measures-anova | 重复测量方差分析 | Repeated Measures ANOVA | 推断统计/均值比较 | 重复测量,纵向数据,组内设计,球形检验 | confirmed | 2026-07-08 |
| eco-shannon-index | Shannon 多样性指数 | Shannon Diversity Index | 生态专用/多样性 | α多样性,信息熵,群落多样性,物种丰富度,均匀度 | confirmed | 2026-07-08 |
| eco-chao1-index | Chao1 丰富度估计 | Chao1 Richness Estimator | 生态专用/多样性 | α多样性,丰富度,稀有种,未观测物种,下界估计 | confirmed | 2026-07-08 |
| eco-bray-curtis | Bray-Curtis 相异度 | Bray-Curtis Dissimilarity | 生态专用/群落分析 | β多样性,半度量,丰度差异,群落比较,排序基础 | confirmed | 2026-07-08 |
| eco-nmds | 非度量多维标度排序 | Non-Metric Multidimensional Scaling | 多元分析/排序 | 排序,非线性,距离矩阵,群落结构,β多样性,无分布假设 | confirmed | 2026-07-08 |
| eco-permanova | 置换多元方差分析 | PERMANOVA | 推断统计/方差分析 | 多元方差,置换检验,距离矩阵,群落结构,非参数,β多样性 | confirmed | 2026-07-08 |
| eco-rda | 冗余分析 | Redundancy Analysis | 多元分析/排序 | 约束排序,环境解释,线性响应,VIF筛选,AIC选择,置换检验 | confirmed | 2026-07-08 |
| eco-co-occurrence-network | 共现网络分析 | Co-occurrence Network Analysis | 生态专用/群落分析 | 网络,共现,物种互作,关键物种,拓扑性质,稳健性 | confirmed | 2026-07-08 |
| eco-zi-pi | Zi-Pi 关键物种识别 | Zi-Pi Keystone Taxa Identification | 生态专用/群落分析 | 关键物种,网络模块,模块连接度,超级节点,网络枢纽 | confirmed | 2026-07-08 |
| eco-network-robustness | 网络稳健性分析 | Network Robustness Analysis | 生态专用/群落分析 | 网络稳健性,自然连通性,网络效率,临界移除,抗干扰 | confirmed | 2026-07-08 |

---

**统计**：共 22 条方法 | confirmed: 22 | approximate: 0 | simplified: 0

### 来源论文

| 论文 | 蒸馏日期 | 提取方法数 |
|------|---------|-----------|
| Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070 | 2026-07-08 | 12 |
