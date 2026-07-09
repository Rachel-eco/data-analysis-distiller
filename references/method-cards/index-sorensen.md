---
method_id: index-sorensen
name_cn: Sørensen 相似性指数
name_en: Sørensen Similarity Index
category: [描述指数, β多样性]
sub_category: 基于有无的相似性
tags: [β多样性, 相似性, 物种有无, 群落比较, 描述性计算]
added_from: "Legendre & Legendre (2012) Numerical Ecology, Ch.7"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 基于物种有无（presence/absence）比较两个群落的相似性
- 适用于定性数据（仅关注物种是否出现，不关注丰度）
- 生态学典型场景：比较两个样地的物种组成相似性

## 公式

**Sørensen 相似性系数：**
```
C_S = 2a / (2a + b + c)
```
其中 a = 两群落共有物种数，b = 仅群落1有，c = 仅群落2有

**Sørensen 相异度：**
```
D_S = 1 - C_S = (b + c) / (2a + b + c)
```

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种有无数据（0/1）或丰度数据（自动转为有无） |
| 数据类型 | 二值或可转为二值 |
| 适用对象 | 两两比较 |

## 执行步骤
1. 将丰度数据转为有无数据（>0为1，否则为0）
2. 统计共有物种数a和独有物种数b、c
3. 计算 C_S = 2a / (2a + b + c)
4. 生成相似性矩阵

## 值域与解释
- C_S 范围：[0, 1]
- C_S = 1：两群落物种完全相同
- C_S = 0：两群落无共有物种
- 对共有物种赋予双倍权重（比Jaccard更重视共有种）

## 常见误用 ⚠️
- 对丰度数据直接计算（应先转为有无）
- 与Jaccard混淆（Jaccard = a/(a+b+c)）
- 忽略Sørensen对共有种的加权特性

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需基于丰度 | Bray-Curtis相异度 |
| 等权共有种 | Jaccard相似性 |
| 多群落比较 | 多点Sørensen (dissembl) |

## 代码模板
### Python (numpy)
```python
import numpy as np

def sorensen_similarity(row1, row2):
    """计算Sørensen相似性"""
    p1 = row1 > 0
    p2 = row2 > 0
    a = np.sum(p1 & p2)  # 共有物种
    b = np.sum(p1 & ~p2)  # 仅群落1
    c = np.sum(~p1 & p2)  # 仅群落2
    if (2*a + b + c) == 0:
        return 0.0
    return 2*a / (2*a + b + c)

counts = np.array([[10,5,3,2,0,1], [8,6,0,2,1,0], [15,2,1,0,0,0]])
for i in range(len(counts)):
    for j in range(i+1, len(counts)):
        cs = sorensen_similarity(counts[i], counts[j])
        print(f"样本{i+1} vs 样本{j+1}: C_S = {cs:.4f}")
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,2,0,1, 8,6,0,2,1,0, 15,2,1,0,0,0), nrow=3, byrow=TRUE)
# 转为有无数据
pa <- ifelse(counts > 0, 1, 0)
vegdist(pa, method="bray")  # Bray on PA = Sørensen
```

## 参考文献
1. 原始论文: Sørensen (1948) A method of establishing groups of equal amplitude. Biologiske Skrifter 5:1-34
2. 方法教材: Legendre & Legendre (2012) Numerical Ecology, Ch.7
3. 验证状态: confirmed
