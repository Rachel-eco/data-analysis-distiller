---
method_id: stat-chi-square
name_cn: 卡方独立性检验
name_en: Chi-square Test of Independence
category: [推断统计, 分类数据分析]
sub_category: 非参数检验
tags: [分类变量, 列联表, 关联性, 频数]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 检验两个分类变量之间是否存在显著关联
- 分析列联表中频数的分布是否独立
- 典型应用：物种有无与生境类型的关联、处理效果（成功/失败）与分组的关系

## 数据要求
| 要求 | 说明 |
|------|------|
| 变量类型 | 两个分类变量 |
| 数据形式 | 频数列联表（R×C表） |
| 期望频数 | 所有单元格 E ≥ 5（2×2表允许 E ≥ 1） |
| 独立性 | 每个观测只归入一个单元格 |
| 样本量 | 总 N ≥ 20（推荐 ≥ 40） |

## 前置检验
1. 检查列联表是否正确构建
2. 计算期望频数，确认是否满足 E ≥ 5
3. 若期望频数过小 → 合并类别 / 使用 Fisher 精确检验

## 执行步骤
1. 构建观测频数列联表
2. 计算期望频数 E = (行合计 × 列合计) / 总合计
3. 计算卡方统计量 χ² = Σ[(O-E)²/E]
4. 报告 χ²值、自由度 df=(R-1)(C-1)、p值
5. 若显著 → 计算残差或事后比较定位差异来源
6. 报告效应量（Cramér's V 或 φ）

## 效应量
- Cramér's V = √(χ² / (N × min(R-1, C-1)))
- φ（2×2表专用）= √(χ² / N)
- 小=0.10, 中=0.30, 大=0.50

## 常见误用 ⚠️
- 期望频数 < 5 时仍使用卡方检验
- 对连续变量强行离散化后做卡方
- 多个2×2表不做多重比较校正
- 混淆关联与因果

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 期望频数 < 5 | Fisher 精确检验 |
| 有序分类变量 | Mantel-Haenszel 趋势检验 |
| 多个分类变量 | 对数线性模型 |
| 配对分类数据 | McNemar 检验 |

## 代码模板
### Python (scipy)
```python
from scipy import stats
import numpy as np

# 观测频数列联表
observed = np.array([[a, b], [c, d]])  # 替换为实际频数

# 卡方独立性检验
chi2, p_val, dof, expected = stats.chi2_contingency(observed, correction=False)
print(f"χ² = {chi2:.4f}, df = {dof}, p = {p_val:.4f}")
print(f"期望频数:\n{expected}")

# 检查期望频数
if np.any(expected < 5):
    print("⚠ 存在期望频数 < 5，考虑使用 Fisher 精确检验")
    # 2×2 表的 Fisher 精确检验
    _, p_fisher = stats.fisher_exact(observed)
    print(f"Fisher exact p = {p_fisher:.4f}")

# Cramér's V
n = observed.sum()
k = min(observed.shape) - 1
cramers_v = np.sqrt(chi2 / (n * k))
print(f"Cramér's V = {cramers_v:.4f}")
```

### R
```r
# 卡方独立性检验
# observed: 列联表矩阵
result <- chisq.test(observed, correct = FALSE)
print(result)

# 期望频数
result$expected

# Fisher 精确检验（期望频数过小时）
fisher.test(observed)

# Cramér's V
library(vcd)
assocstats(observed)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.7
2. Agresti (2007) An Introduction to Categorical Data Analysis, Ch.3
3. 验证状态: confirmed
