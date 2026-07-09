---
method_id: stat-kruskal-wallis
name_cn: Kruskal-Wallis 检验
name_en: Kruskal-Wallis H Test
category: [推断统计, 均值比较]
sub_category: 非参数检验
tags: [多组比较, 非正态, 秩和检验, 方差不齐]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 比较三个及以上独立组的分布位置是否存在差异
- 数据不满足正态性或方差齐性时替代单因素ANOVA
- 典型应用：偏态分布的生态指标多组比较、等级数据多组比较

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续或等级（至少有序） |
| 自变量类型 | 分类变量（≥3水平，独立组） |
| 分布假设 | 无正态性要求 |
| 独立性 | 观测值相互独立 |
| 样本量 | 每组 ≥ 5（推荐 ≥ 10） |

## 前置检验
1. 确认参数检验（ANOVA）确实不适用
2. 检查各组分布形状是否大致相似

## 执行步骤
1. 将所有组数据合并排序赋秩
2. 计算各组秩和
3. 计算 H 统计量
4. 报告 H值、自由度、p值
5. 若显著 → 事后成对比较（Dunn 检验，需校正p值）
6. 报告效应量（η²基于H）
7. 可视化：箱线图

## 效应量
- η² = (H - k + 1) / (N - k)（k 为组数，N 为总样本量）
- 小=0.01, 中=0.06, 大=0.14

## 常见误用 ⚠️
- 数据满足ANOVA假设时仍使用（降低统计功效）
- 显著后不做事后比较
- 事后比较不做多重比较校正
- 混淆"分布位置差异"与"分布差异"

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 满足参数假设 | 单因素ANOVA（功效更高） |
| 方差不齐但正态 | Welch ANOVA |
| 重复测量 | Friedman 检验 |
| 有协变量 | 非参数ANCOVA |

## 代码模板
### Python (scipy + scikit-posthocs)
```python
from scipy import stats
import numpy as np

groups = [df[df['group']==g]['value'].values for g in df['group'].unique()]

# Kruskal-Wallis 检验
h_stat, p_val = stats.kruskal(*groups)
print(f"H = {h_stat:.4f}, p = {p_val:.4f}")

# 效应量
k = len(groups)
N = sum(len(g) for g in groups)
eta_sq = (h_stat - k + 1) / (N - k)
print(f"η² = {eta_sq:.4f}")

# 事后比较 (Dunn 检验)
# pip install scikit-posthocs
import scikit_posthocs as sp
dunn_result = sp.posthoc_dunn(df, val_col='value', group_col='group', p_adjust='bonferroni')
print(dunn_result)
```

### R
```r
# Kruskal-Wallis 检验
result <- kruskal.test(value ~ group, data = df)
print(result)

# 效应量
library(effectsize)
eta_squared(result)

# 事后比较 (Dunn 检验)
library(FSA)
dunnTest(value ~ group, data = df, method = "bonferroni")
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.4
2. Hollander & Wolfe (1999) Nonparametric Statistical Methods, Ch.6
3. 验证状态: confirmed
