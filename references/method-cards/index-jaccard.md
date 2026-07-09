---
method_id: index-jaccard
name_cn: Jaccard 相似性指数
name_en: Jaccard Similarity Index
category: [描述指数, β多样性]
sub_category: 基于有无的相似性
tags: [β多样性, 相似性, 物种有无, 群落比较, 描述性计算]
added_from: "Legendre & Legendre (2012) Numerical Ecology, Ch.7"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 基于物种有无比较两个群落的相似性（等权处理共有种和独有种）
- 适用于定性数据
- 生态学典型场景：群落聚类分析中的距离度量

## 公式

**Jaccard 相似性系数：**
```
C_J = a / (a + b + c)
```
其中 a = 共有物种数，b = 仅群落1，c = 仅群落2

**Jaccard 相异度：**
```
D_J = 1 - C_J = (b + c) / (a + b + c)
```

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种有无数据或丰度数据（自动转为有无） |
| 数据类型 | 二值或可转为二值 |

## 执行步骤
1. 将丰度数据转为有无数据
2. 统计a、b、c
3. 计算 C_J = a / (a + b + c)
4. 生成相似性/相异度矩阵

## 值域与解释
- C_J 范围：[0, 1]
- C_J = 1：完全相同
- C_J = 0：无共有物种
- 关系：C_J = C_S / (2 - C_S)

## 常见误用 ⚠️
- 对丰度数据直接计算
- 与Sørensen混淆（Sørensen对共有种加权）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需基于丰度 | Bray-Curtis |
| 加权共有种 | Sørensen相似性 |

## 代码模板
### Python (numpy)
```python
import numpy as np

def jaccard_similarity(row1, row2):
    p1, p2 = row1 > 0, row2 > 0
    a = np.sum(p1 & p2)
    b = np.sum(p1 & ~p2)
    c = np.sum(~p1 & p2)
    return a / (a + b + c) if (a + b + c) > 0 else 0.0

counts = np.array([[10,5,3,2,0,1], [8,6,0,2,1,0], [15,2,1,0,0,0]])
for i in range(len(counts)):
    for j in range(i+1, len(counts)):
        cj = jaccard_similarity(counts[i], counts[j])
        print(f"样本{i+1} vs 样本{j+1}: C_J = {cj:.4f}")
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,2,0,1, 8,6,0,2,1,0, 15,2,1,0,0,0), nrow=3, byrow=TRUE)
pa <- ifelse(counts > 0, 1, 0)
vegdist(pa, method="jaccard")
```

## 参考文献
1. 原始论文: Jaccard (1912) The distribution of the flora in the alpine zone. New Phytologist 11:37-50
2. 方法教材: Legendre & Legendre (2012) Numerical Ecology, Ch.7
3. 验证状态: confirmed
