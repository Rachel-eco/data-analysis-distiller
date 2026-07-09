---
method_id: stat-correlation
name_cn: Pearson 相关分析
name_en: Pearson Correlation Analysis
category: [描述统计, 关联分析]
sub_category: 参数方法
tags: [连续变量, 线性关系, 双变量, 相关]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 衡量两个连续变量之间线性关系的强度和方向
- 不涉及因果推断，仅描述关联
- 典型应用：环境因子与物种多样性的相关性、形态性状间的相关性

## 数据要求
| 要求 | 说明 |
|------|------|
| 变量类型 | 两个连续变量 |
| 线性假设 | 关系近似线性 |
| 双变量正态 | 两变量联合近似二元正态分布 |
| 无异常值 | 对异常值敏感 |
| 样本量 | ≥ 10（推荐 ≥ 30） |

## 前置检验
1. 散点图检查线性关系
2. 双变量正态性检验（或分别检查正态性）
3. 异常值检测
4. 若不满足正态性 → 使用 Spearman 秩相关

## 执行步骤
1. 绘制散点图初步判断
2. 计算 Pearson 相关系数 r
3. 检验 r 是否显著异于 0
4. 报告 r值、p值、95%置信区间
5. 可视化：散点图 + 相关系数标注

## 效应量
- r 本身即为效应量
- r² = 决定系数（解释方差比例）
- 小=0.10, 中=0.30, 大=0.50

## 常见误用 ⚠️
- 非线性关系使用 Pearson r（低估关联）
- 混淆相关与因果
- 小样本高相关过度解读
- 不检查异常值（一个离群点即可改变 r）
- 多重相关不做校正

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 非正态/等级数据 | Spearman 秩相关 |
| 单调非线性 | Spearman / Kendall τ |
| 控制其他变量 | 偏相关分析 |
| 分类变量 | 卡方检验 / Cramér's V |

## 代码模板
### Python (scipy)
```python
from scipy import stats
import numpy as np

x = df['x'].values
y = df['y'].values

# Pearson 相关分析
r, p_val = stats.pearsonr(x, y)
print(f"Pearson r = {r:.4f}, p = {p_val:.4f}")

# 95% 置信区间 (Fisher z 变换)
z = np.arctanh(r)
se = 1 / np.sqrt(len(x) - 3)
z_lo, z_hi = z - 1.96*se, z + 1.96*se
r_lo, r_hi = np.tanh(z_lo), np.tanh(z_hi)
print(f"95% CI: [{r_lo:.4f}, {r_hi:.4f}]")

# Spearman 秩相关（非正态时）
rho, p_sp = stats.spearmanr(x, y)
print(f"Spearman ρ = {rho:.4f}, p = {p_sp:.4f}")
```

### R
```r
# Pearson 相关分析
cor.test(df$x, df$y, method = "pearson")

# Spearman 秩相关
cor.test(df$x, df$y, method = "spearman")

# 偏相关（控制 z 变量）
library(ppcor)
pcor.test(df$x, df$y, df$z)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.5
2. Cohen (1988) Statistical Power Analysis for the Behavioral Sciences
3. 验证状态: confirmed
