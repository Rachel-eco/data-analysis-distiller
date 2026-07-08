---
method_id: eco-chao1-index
name_cn: Chao1 丰富度估计
name_en: Chao1 Richness Estimator
category: [生态专用, 多样性]
sub_category: α多样性
tags: [α多样性, 丰富度, 稀有种, 未观测物种, 下界估计]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 估计群落真实物种丰富度（考虑未观测到的稀有种）
- 采样不完整时对物种数的下界估计
- 生态学典型场景：比较火烧与未烧样地间细菌/真菌群落的Chao1指数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种个体计数（非相对丰度） |
| 数据类型 | 非负整数计数 |
| 采样要求 | 需有足够稀有种（频率为1和2的物种）信息 |

## 前置检验
1. 确认数据为个体计数（非相对丰度）
2. 检查数据中是否存在singleton（f1）和doubleton（f2）
3. 若f2=0，Chao1使用修正公式

## 执行步骤
1. 统计观测物种数 S_obs
2. 统计singleton数 f1（仅出现1次的物种）和doubleton数 f2（出现2次的物种）
3. 计算Chao1：S_chao1 = S_obs + f1²/(2×f2)（当f2>0）
4. 若f2=0，使用修正公式：S_chao1 = S_obs + f1(f1-1)/2
5. 计算Chao1置信区间（方差估计）
6. 比较各组Chao1差异

## 效应量
- Chao1本身为丰富度估计值
- 与S_obs的差值反映未观测物种数量

## 常见误用 ⚠️
- 对相对丰度数据计算Chao1（需个体计数）
- 采样极不充分时过度信赖Chao1估计
- 混淆Chao1（基于个体丰度）与Chao2（基于出现频率）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 基于出现频率（incidence） | Chao2估计 |
| 更精确的丰富度估计 | ACE (Abundance-based Coverage Estimator) |
| 不需估计未观测物种 | 观测物种丰富度 S_obs |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.diversity import alpha_diversity

counts = np.array([[10,5,3,2,1,1,0,0]])  # 含2个singleton
chao1 = alpha_diversity('chao1', counts)
print("Chao1:", chao1)
```

### R (vegan)
```r
library(vegan)
counts <- c(10,5,3,2,1,1,0,0)
estimateR(counts)  # 包含Chao1
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Chao (1984) J. Applied Probability 21:637-647; Magurran (2004) Ch.4
3. 验证状态: confirmed
