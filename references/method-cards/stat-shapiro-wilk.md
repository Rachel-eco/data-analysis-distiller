---
method_id: stat-shapiro-wilk
name_cn: Shapiro-Wilk 正态性检验
name_en: Shapiro-Wilk Normality Test
category: [推断统计, 均值比较]
sub_category: 前置检验
tags: [正态性, 前置检验, 分布检验, 样本量小]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 作为参数检验（t检验、ANOVA等）的前置检验，验证数据是否服从正态分布
- 样本量较小时（n < 50）功效优于其他正态性检验
- 生态学典型场景：ANOVA前检验土壤理化性质或多样性指数的正态性

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续变量 |
| 样本量 | 3 ≤ n ≤ 5000（推荐n < 50时使用） |
| 分布假设 | 无（检验目标即为正态性） |
| 独立性 | 观测值相互独立 |

## 前置检验
1. 无前置检验（本检验即为其他方法的前置检验）
2. 注意：大样本时几乎所有正态性检验都会拒绝H0，此时应结合Q-Q图和偏度/峰度判断

## 执行步骤
1. 对每组数据分别执行Shapiro-Wilk检验
2. 计算W统计量（越接近1越正态）
3. 获取p值：p < α → 拒绝正态性假设
4. 辅助诊断：绘制Q-Q图、直方图，计算偏度和峰度
5. 若正态性不满足 → 数据转换（log, sqrt）或选择非参数方法

## 效应量
- 正态性检验通常不报告效应量
- 替代指标：偏度(g1)和峰度(g2)的绝对值，越接近0越正态

## 常见误用 ⚠️
- 大样本(n>200)时p值几乎必然显著，过度依赖p值
- 对多组数据只做整体检验而非分组检验
- 正态性不满足时不尝试数据转换直接放弃参数方法
- 混淆Shapiro-Wilk与Kolmogorov-Smirnov（后者功效较低）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 大样本(n>5000) | Anderson-Darling / Kolmogorov-Smirnov |
| 需要更灵敏的检验 | Anderson-Darling（对尾部更敏感） |
| 直观判断 | Q-Q图 + 偏度峰度 |

## 代码模板
### Python (scipy)
```python
import numpy as np
from scipy.stats import shapiro, skew, kurtosis
import matplotlib.pyplot as plt

# 测试数据
np.random.seed(42)
data = np.random.normal(5, 1, 30)

# Shapiro-Wilk检验
stat, p = shapiro(data)
print(f"W={stat:.4f}, p={p:.4f}")
print(f"偏度={skew(data):.3f}, 峰度={kurtosis(data):.3f}")

# Q-Q图辅助诊断
from scipy.stats import probplot
probplot(data, plot=plt)
plt.show()
```

### R
```r
set.seed(42)
data <- rnorm(30, 5, 1)
shapiro.test(data)
qqnorm(data); qqline(data)
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Shapiro & Wilk (1965) Biometrika 52:591-611; Royston (1995)
3. 验证状态: confirmed
