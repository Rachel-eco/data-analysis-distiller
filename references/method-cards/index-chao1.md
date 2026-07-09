---
method_id: index-chao1
name_cn: Chao1 丰富度估计量
name_en: Chao1 Richness Estimator
category: [描述指数, 丰富度估计]
sub_category: 基于丰度的估计
tags: [α多样性, 丰富度, 稀有种, 未观测物种, 下界估计, 描述性计算]
added_from: "Chao (1984) J. Applied Probability 21:637-647"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 估计群落真实物种丰富度（考虑未观测到的稀有种）
- 采样不完整时对物种数的下界估计
- 生态学典型场景：微生物群落中估计未检测到的OTU/ASV数量

## 公式

**标准公式（f2 > 0）：**
```
S_chao1 = S_obs + f1² / (2 × f2)
```

**修正公式（f2 = 0）：**
```
S_chao1 = S_obs + f1(f1 - 1) / 2
```

其中 S_obs = 观测物种数，f1 = singleton数，f2 = doubleton数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种个体计数（非相对丰度） |
| 数据类型 | 非负整数计数 |
| 采样要求 | 需有足够稀有种信息 |

## 前置检验
1. 确认数据为个体计数（非相对丰度）
2. 检查是否存在singleton(f1)和doubleton(f2)
3. 若f2=0，使用修正公式

## 执行步骤
1. 统计观测物种数 S_obs
2. 统计singleton数 f1 和doubleton数 f2
3. 计算Chao1（根据f2选择公式）
4. 计算置信区间（方差估计）
5. 比较各组Chao1差异

## 值域与解释
- S_chao1 ≥ S_obs（估计值≥观测值）
- 差值 S_chao1 - S_obs 反映未观测物种数量
- 对采样不完整的群落提供丰富度下界

## 常见误用 ⚠️
- 对相对丰度数据计算Chao1（需个体计数）
- 采样极不充分时过度信赖
- 混淆Chao1（基于丰度）与Chao2（基于出现频率）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 基于出现频率 | Chao2估计 |
| 更精确估计 | ACE (Abundance-based Coverage Estimator) |
| 不需估计 | 观测物种丰富度 S_obs |

## 代码模板
### Python (numpy)
```python
import numpy as np

def chao1(counts_row):
    """计算Chao1丰富度估计量"""
    row = counts_row[counts_row > 0]
    S_obs = len(row)
    f1 = np.sum(row == 1)  # singleton
    f2 = np.sum(row == 2)  # doubleton
    if f2 > 0:
        S_chao1 = S_obs + f1**2 / (2 * f2)
    else:
        S_chao1 = S_obs + f1 * (f1 - 1) / 2
    return S_chao1, S_obs, f1, f2

counts = np.array([[10,5,3,2,1,1,0,0]])
S_chao1, S_obs, f1, f2 = chao1(counts[0])
print(f"Chao1={S_chao1:.2f}, S_obs={S_obs}, f1={f1}, f2={f2}")
```

### R (vegan)
```r
library(vegan)
counts <- c(10,5,3,2,1,1,0,0)
estimateR(counts)  # 包含Chao1, ACE, S_obs等
```

## 参考文献
1. 原始论文: Chao (1984) Nonparametric Estimation of The Number of Classes in a Population. J. Applied Probability 21:637-647
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证状态: confirmed
