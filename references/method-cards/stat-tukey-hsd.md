---
method_id: stat-tukey-hsd
name_cn: Tukey HSD 事后多重比较
name_en: Tukey's Honestly Significant Difference Post Hoc Test
category: [推断统计, 方差分析]
sub_category: 事后比较
tags: [多重比较, 事后检验, 方差分析后, 控制FWER, 等样本量]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- ANOVA 主效应显著后，进行所有成对组间比较
- 适用于等样本量（或近似等样本量）的设计
- 控制家族错误率（FWER），使整体I类错误率保持在α水平
- 生态学典型场景：比较不同火烧处理或不同土层间的土壤性质差异

## 数据要求
| 要求 | 说明 |
|------|------|
| 前置条件 | ANOVA主效应或交互效应显著 |
| 样本量 | 各组样本量相等时功效最优；不等时使用Tukey-Kramer修正 |
| 分布假设 | 继承ANOVA的正态性和方差齐性假设 |
| 组数 | ≥3组（2组时退化为t检验） |

## 前置检验
1. ANOVA主效应/交互效应显著 → 才执行事后比较
2. 正态性和方差齐性已在前置检验中确认

## 执行步骤
1. 确认ANOVA结果中待比较的效应显著
2. 计算HSD临界值：q_α(k, df_error) × √(MS_error / n)
3. 比较各组均值差与HSD临界值
4. 报告：各组均值差、95%置信区间、调整后p值
5. 可视化：字母标记法或置信区间图

## 效应量
- Cohen's d: (M1 - M2) / SD_pooled
- 小=0.2, 中=0.5, 大=0.8
- 报告成对比较的效应量比整体ANOVA效应量更有信息量

## 常见误用 ⚠️
- ANOVA主效应不显著时仍执行事后比较
- 多次对同一数据使用不同事后检验（选最显著的结果）
- 不等样本量时使用未修正的Tukey HSD（应使用Tukey-Kramer）
- 将事后比较p值等同于独立t检验p值

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 不等样本量 | Tukey-Kramer / Games-Howell |
| 方差不齐 | Games-Howell检验 |
| 仅比较特定组 | Bonferroni / Holm-Bonferroni / Dunnett |
| 非参数事后比较 | Dunn检验 / Conover检验 |

## 代码模板
### Python (statsmodels)
```python
import numpy as np
import pandas as pd
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# 测试数据
np.random.seed(42)
values = np.concatenate([np.random.normal(5,1,10), np.random.normal(7,1,10), np.random.normal(6,1,10)])
groups = ['A']*10 + ['B']*10 + ['C']*10

# Tukey HSD
tukey = pairwise_tukeyhsd(values, groups, alpha=0.05)
print(tukey)
```

### R
```r
set.seed(42)
data <- data.frame(
  value = c(rnorm(10,5,1), rnorm(10,7,1), rnorm(10,6,1)),
  group = rep(c("A","B","C"), each=10)
)
model <- aov(value ~ group, data=data)
TukeyHSD(model)
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Quinn & Keough (2002) Ch.4; Tukey (1949) Biometrics 5:99-114
3. 验证状态: confirmed
