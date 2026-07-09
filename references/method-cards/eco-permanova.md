---
method_id: eco-permanova
name_cn: 置换多元方差分析
name_en: PERMANOVA (Permutational Multivariate Analysis of Variance)
category: [推断统计, 方差分析]
sub_category: 多元非参数检验
tags: [多元方差, 置换检验, 距离矩阵, 群落结构, 非参数, β多样性]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 检验分组因子对群落组成（多元响应）的显著影响
- 基于任意距离度量，不要求数据正态或多元正态
- 生态学典型场景：检验火烧处理、土层深度及其交互对细菌/真菌群落Bray-Curtis相异度的显著影响

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 距离/相异度矩阵或原始丰度表 |
| 距离度量 | 任意相异度指数（Bray-Curtis, Jaccard等） |
| 样本量 | 建议每组≥5，置换检验需要足够样本 |
| 设计 | 支持单因素、双因素、嵌套设计 |

## 前置检验
1. 检查组内离散度是否均匀（使用betadisper检验）— PERMANOVA对位置效应和离散效应均敏感
2. 若组内离散度不均匀 → 先用betadisper判断差异来源
3. 确认距离度量选择合理

## 执行步骤
1. 计算样本间距离矩阵
2. 执行PERMANOVA：将距离矩阵的方差分解为组间和组内
3. 计算伪F统计量
4. 置换检验（通常999或9999次）获取p值
5. 报告：伪F值、R²（效应量）、p值、置换次数
6. 若有交互效应 → 报告交互项结果

## 效应量
- R² = SS_group / SS_total（组间方差占总方差比例）
- 调整R²：修正因变量数导致的R²偏差
- 小=0.02, 中=0.09, 大=0.25

## 常见误用 ⚠️
- 不检查组内离散度均匀性（PERMANOVA对异方差敏感）
- 置换次数过少（<999）导致p值不精确
- 将R²直接等同于传统ANOVA的R²
- 对非平衡设计使用时未注意置换方案限制

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 组内离散度不均匀 | ANOSIM 或 PERMDISP |
| 需要约束排序 | db-RDA |
| 小样本 | Mantel检验（检验距离矩阵相关性） |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.stats.distance import permanova, DistanceMatrix
from skbio.diversity import beta_diversity

counts = np.array([[10,5,3,0,1], [8,6,0,2,1], [1,1,1,1,1], [12,4,2,1,0]])
dm = beta_diversity('braycurtis', counts)
grouping = ['A', 'A', 'B', 'B']
result = permanova(DistanceMatrix(dm), grouping, permutations=999)
print(result)
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,0,1, 8,6,0,2,1, 1,1,1,1,1, 12,4,2,1,0), nrow=4, byrow=TRUE)
dm <- vegdist(counts, method="bray")
grouping <- factor(c("A","A","B","B"))
adonis2(dm ~ grouping, permutations=999)

# 检查组内离散度
betadisper(dm, grouping) |> permutest()
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Anderson (2001) Austral Ecol 26:32-46; McArdle & Anderson (2001)
3. 验证状态: confirmed
