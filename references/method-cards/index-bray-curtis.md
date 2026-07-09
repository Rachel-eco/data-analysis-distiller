---
method_id: index-bray-curtis
name_cn: Bray-Curtis 相异度
name_en: Bray-Curtis Dissimilarity
category: [描述指数, β多样性]
sub_category: 基于丰度的相异度
tags: [β多样性, 半度量, 丰度差异, 群落比较, 排序基础, 描述性计算]
added_from: "Bray & Curtis (1957) Ecological Monographs 27:325-349"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 基于物种丰度量化两个群落的组成相异度
- 作为NMDS、PERMANOVA等排序和检验方法的距离度量
- 生态学典型场景：基于Bray-Curtis进行NMDS排序和PERMANOVA检验

## 公式

```
BC_ij = Σ|x_ik - x_jk| / Σ(x_ik + x_jk)
```
对物种k=1到S求和

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种丰度表，非负数值 |
| 数据类型 | 个体计数或相对丰度均可 |
| 性质 | 半度量（不满足三角不等式），范围[0,1] |

## 前置检验
1. 确认数据为物种丰度矩阵
2. 检查是否需要数据转换（如√转换使更接近度量性质）
3. 确认样本间可比（测序深度等）

## 执行步骤
1. 对每对样本i和j，计算 BC_ij
2. 生成n×n相异度矩阵
3. 检查矩阵性质（对称性、对角线为0）
4. 后续应用：输入NMDS排序或PERMANOVA检验
5. 可视化：NMDS排序图

## 值域与解释
- BC 范围：[0, 1]
- 0 = 完全相同，1 = 完全不同
- 典型生态数据：0.3-0.8

## 常见误用 ⚠️
- 将Bray-Curtis作为严格度量距离使用（实际为半度量）
- 不做数据转换直接用于PCA（应使用NMDS或PCoA）
- 混淆Bray-Curtis（基于丰度）与Jaccard（基于有无）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 仅考虑物种有无 | Jaccard / Sørensen |
| 需要度量距离 | √BC 或 Aitchison距离 |
| 稀疏数据 | Ružička相异度 |

## 代码模板
### Python (scipy)
```python
import numpy as np
from scipy.spatial.distance import braycurtis

counts = np.array([[10,5,3,0], [8,6,0,2], [1,1,1,1]])
for i in range(len(counts)):
    for j in range(i+1, len(counts)):
        bc = braycurtis(counts[i], counts[j])
        print(f"样本{i+1} vs 样本{j+1}: BC = {bc:.4f}")
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,0, 8,6,0,2, 1,1,1,1), nrow=3, byrow=TRUE)
vegdist(counts, method="bray")
```

## 参考文献
1. 原始论文: Bray & Curtis (1957) An ordination of the upland forest communities. Ecological Monographs 27:325-349
2. 方法教材: Legendre & Legendre (2012) Numerical Ecology, Ch.7
3. 验证状态: confirmed
