---
method_id: index-ace
name_cn: ACE 丰富度估计量
name_en: ACE (Abundance-based Coverage Estimator)
category: [描述指数, 丰富度估计]
sub_category: 基于覆盖度的估计
tags: [α多样性, 丰富度, 覆盖度, 稀有种, 描述性计算]
added_from: "Chao & Lee (1992) J. American Statistical Association 87:210-217"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 基于样本覆盖度估计真实物种丰富度
- 比Chao1更精确（利用更多频率信息）
- 生态学典型场景：微生物群落丰富度估计（与Chao1互补验证）

## 公式

```
S_ace = S_abund + S_rare / C_rare + f1 / C_rare × γ²_rare
```
其中：
- S_rare = 丰度≤10的物种数，S_abund = 丰度>10的物种数
- C_rare = 1 - f1 / N_rare（N_rare = 稀有种总个体数）
- γ²_rare 为变异系数校正项

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种个体计数（非相对丰度） |
| 数据类型 | 非负整数计数 |
| 截断值 | 默认k=10（丰度≤10为稀有种） |

## 执行步骤
1. 将物种分为稀有种(≤k)和常见种(>k)
2. 计算样本覆盖度 C_rare
3. 计算变异系数校正 γ²
4. 代入ACE公式
5. 计算置信区间

## 值域与解释
- S_ace ≥ S_obs
- 通常 S_ace ≥ S_chao1（ACE利用更多频率信息）
- 与Chao1一起使用，两者接近时估计更可靠

## 常见误用 ⚠️
- 对相对丰度数据计算（需个体计数）
- 截断值k选择不当（默认10适用于大多数场景）
- 采样极不充分时估计不稳定

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 更简单稳健 | Chao1 |
| 基于出现频率 | ICE (Incidence-based Coverage Estimator) |

## 代码模板
### Python
```python
import numpy as np

def ace_estimator(counts_row, k=10):
    """计算ACE丰富度估计量"""
    row = counts_row[counts_row > 0]
    S_obs = len(row)
    S_rare = np.sum(row <= k)
    S_abund = S_obs - S_rare
    N_rare = row[row <= k].sum()
    f1 = np.sum(row == 1)
    C_rare = 1 - f1 / N_rare if N_rare > 0 else 1
    # 变异系数校正
    sum_i_fi = sum(i * np.sum(row == i) for i in range(1, k+1))
    sum_i2_fi = sum(i**2 * np.sum(row == i) for i in range(1, k+1))
    gamma2 = max(0, (S_rare / C_rare) * (sum_i2_fi / (N_rare * (N_rare-1))) -
                 (sum_i_fi / N_rare)**2 - 1) if N_rare > 1 else 0
    S_ace = S_abund + S_rare / C_rare + f1 / C_rare * gamma2
    return S_ace, S_obs

counts = np.array([[10,5,3,2,1,1,0,0]])
S_ace, S_obs = ace_estimator(counts[0])
print(f"ACE={S_ace:.2f}, S_obs={S_obs}")
```

### R (vegan)
```r
library(vegan)
counts <- c(10,5,3,2,1,1,0,0)
estimateR(counts)  # 包含ACE, Chao1, S_obs等
```

## 参考文献
1. 原始论文: Chao & Lee (1992) Estimating the Number of Classes via Sample Coverage. J. American Statistical Association 87:210-217
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证状态: confirmed
