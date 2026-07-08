---
method_id: stat-mann-whitney
name_cn: Mann-Whitney U 检验
name_en: Mann-Whitney U Test (Wilcoxon Rank-Sum)
category: [推断统计, 均值比较]
sub_category: 非参数检验
tags: [两组比较, 非正态, 秩和检验, 序数数据]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 比较两组独立样本的分布位置（中位数）是否存在差异
- 数据不满足正态性假设时替代独立样本t检验
- 典型应用：偏态分布的生态指标比较、等级数据两组比较

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续或等级（至少有序） |
| 自变量类型 | 二分类（独立组） |
| 分布假设 | 无正态性要求 |
| 独立性 | 观测值相互独立 |
| 样本量 | 每组 ≥ 4（小样本用精确检验） |

## 前置检验
1. 检查是否确实不满足参数检验假设（正态性）
2. 检查两组分布形状是否相似（若形状不同，检验的是分布差异而非仅位置差异）

## 执行步骤
1. 将两组数据合并排序赋秩
2. 计算每组的秩和
3. 计算 U 统计量
4. 报告 U值、z值（大样本近似）、p值
5. 报告效应量（秩双列相关 r）
6. 可视化：箱线图或小提琴图

## 效应量
- r = z / √N（z 为标准正态近似值，N 为总样本量）
- 小=0.10, 中=0.30, 大=0.50

## 常见误用 ⚠️
- 数据满足正态性时仍使用（降低统计功效）
- 有大量结值（ties）时不做校正
- 混淆"分布位置差异"与"分布差异"
- 配对数据误用 Mann-Whitney（应选 Wilcoxon 符号秩检验）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 满足正态性 | 独立样本t检验（功效更高） |
| 配对设计 | Wilcoxon 符号秩检验 |
| 多组比较 | Kruskal-Wallis 检验 |
| 精确p值 | 精确排列检验 |

## 代码模板
### Python (scipy)
```python
from scipy import stats
import numpy as np

group1 = np.array([...])
group2 = np.array([...])

# Mann-Whitney U 检验
u_stat, p_val = stats.mannwhitneyu(group1, group2, alternative='two-sided')
print(f"U = {u_stat:.4f}, p = {p_val:.4f}")

# 效应量 (rank-biserial correlation)
n1, n2 = len(group1), len(group2)
z = (u_stat - n1*n2/2) / np.sqrt(n1*n2*(n1+n2+1)/12)
r_rb = z / np.sqrt(n1 + n2)
print(f"rank-biserial r = {r_rb:.4f}")
```

### R
```r
# Mann-Whitney U 检验
result <- wilcox.test(value ~ group, data = df, exact = FALSE, correct = TRUE)
print(result)

# 效应量
library(effectsize)
rank_biserial(value ~ group, data = df)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.3
2. Hollander & Wolfe (1999) Nonparametric Statistical Methods, Ch.4
3. 验证状态: confirmed
