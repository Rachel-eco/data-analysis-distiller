---
method_id: stat-anova
name_cn: 单因素方差分析
name_en: One-way ANOVA
category: [推断统计, 均值比较]
sub_category: 参数检验
tags: [多组比较, 连续变量, 正态分布, 方差齐性]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 比较三个及以上独立组的均值是否存在显著差异
- 因变量为连续变量，自变量为一个分类变量（≥3水平）
- 典型应用：不同处理浓度下的生长量比较、不同样地类型的物种丰富度比较

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续（区间/比率） |
| 自变量类型 | 分类变量（≥3水平，独立组） |
| 最小样本量 | 每组 ≥ 10，总 N ≥ 30 |
| 分布假设 | 各组均近似正态 |
| 方差假设 | 方差齐性（最大方差/最小方差 < 3） |
| 独立性 | 观测值相互独立 |

## 前置检验
1. Shapiro-Wilk 正态性检验（每组残差）
2. Levene 方差齐性检验
3. 若正态性不满足 → 转向 Kruskal-Wallis 检验
4. 若方差不齐 → 考虑 Welch ANOVA

## 执行步骤
1. 检查数据格式与缺失值
2. 各组描述统计（均值、标准差、n）
3. 正态性检验 + 方差齐性检验
4. 执行单因素ANOVA
5. 若显著 → 事后多重比较（Tukey HSD / Scheffé / Dunnett）
6. 报告 F值、自由度(df₁, df₂)、p值、效应量(η²)
7. 可视化：箱线图 + 均值点 + 事后比较标注

## 效应量
- η² = SS_between / SS_total（偏 eta 方）
- 小=0.01, 中=0.06, 大=0.14

## 常见误用 ⚠️
- 显著后不做事后比较，无法知道具体哪组间有差异
- 多次t检验代替ANOVA（膨胀I类错误率）
- 忽略方差齐性假设
- 事后比较未校正多重比较

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 非正态 | Kruskal-Wallis 检验 |
| 方差不齐 | Welch ANOVA + Games-Howell |
| 有协变量 | 协方差分析(ANCOVA) |
| 重复测量 | 重复测量ANOVA / 混合模型 |

## 代码模板
### Python (scipy + statsmodels)
```python
from scipy import stats
import numpy as np
import pandas as pd
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# 假设 df: DataFrame, 列 value (因变量), group (自变量)
groups = [df[df['group']==g]['value'].values for g in df['group'].unique()]

# 1. 正态性检验（残差）
residuals = df['value'] - df.groupby('group')['value'].transform('mean')
_, p_norm = stats.shapiro(residuals)
print(f"残差正态性 p={p_norm:.4f}")

# 2. 方差齐性检验
_, p_levene = stats.levene(*groups)
print(f"Levene p={p_levene:.4f}")

# 3. 单因素ANOVA
f_stat, p_val = stats.f_oneway(*groups)
print(f"F = {f_stat:.4f}, p = {p_val:.4f}")

# 4. 效应量 (eta-squared)
ss_between = sum(len(g) * (np.mean(g) - np.mean(df['value']))**2 for g in groups)
ss_total = np.sum((df['value'] - np.mean(df['value']))**2)
eta_sq = ss_between / ss_total
print(f"η² = {eta_sq:.4f}")

# 5. 事后比较 (Tukey HSD)
tukey = pairwise_tukeyhsd(df['value'], df['group'])
print(tukey)
```

### R
```r
# 单因素方差分析
# df: data.frame, 列 value (因变量), group (自变量)

# 正态性检验（残差）
shapiro.test(residuals(aov(value ~ group, data = df)))

# 方差齐性检验
car::leveneTest(value ~ group, data = df)

# ANOVA
result <- aov(value ~ group, data = df)
summary(result)

# 效应量
library(effectsize)
eta_squared(result)

# 事后比较
TukeyHSD(result)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.4
2. Sokal & Rohlf (1995) Biometry, Ch.9
3. 验证状态: confirmed
