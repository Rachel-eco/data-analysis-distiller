---
method_id: eco-bray-curtis
name_cn: Bray-Curtis 相异度
name_en: Bray-Curtis Dissimilarity
category: [生态专用, 群落分析]
sub_category: β多样性
tags: [β多样性, 半度量, 丰度差异, 群落比较, 排序基础]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 量化两个群落样本间的组成相异度（综合考虑物种丰度和有无）
- 作为NMDS、PERMANOVA等排序和检验方法的距离度量
- 生态学典型场景：基于Bray-Curtis相异度进行NMDS排序和PERMANOVA检验火烧对微生物群落结构的影响

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种（OTU/ASV）丰度表，非负数值 |
| 数据类型 | 个体计数或相对丰度均可 |
| 性质 | 半度量（不满足三角不等式），范围[0,1] |

## 前置检验
1. 确认数据为物种丰度矩阵
2. 检查是否需要数据转换（如sqrt转换使Bray-Curtis更接近度量性质）
3. 确认样本间可比（测序深度等）

## 执行步骤
1. 对每对样本i和j，计算：BC_ij = Σ|x_ik - x_jk| / Σ(x_ik + x_jk)
2. 生成n×n相异度矩阵
3. 检查相异度矩阵性质（对称性、对角线为0）
4. 后续应用：输入NMDS排序或PERMANOVA检验
5. 可视化：NMDS排序图展示样本间Bray-Curtis距离

## 效应量
- Bray-Curtis值本身即为效应度量
- 0=完全相同，1=完全不同
- 典型生态数据：0.3-0.8

## 常见误用 ⚠️
- 将Bray-Curtis作为严格度量距离使用（实际为半度量）
- 不做数据转换直接用于PCA（应使用NMDS或PCoA）
- 混淆Bray-Curtis（基于丰度）与Jaccard（基于有无）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 仅考虑物种有无 | Jaccard相异度 |
| 需要度量距离 | √BC 或 Aitchison距离（对数转换后Euclidean） |
| 稀疏数据（很多零） | Ružička相异度 |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.diversity import beta_diversity

counts = np.array([[10,5,3,0], [8,6,0,2], [1,1,1,1]])
bc_matrix = beta_diversity('braycurtis', counts)
print(bc_matrix)
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,0, 8,6,0,2, 1,1,1,1), nrow=3, byrow=TRUE)
vegdist(counts, method="bray")
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Bray & Curtis (1957) Ecological Monographs 27:325-349; Legendre & Legendre (2012) Ch.7
3. 验证状态: confirmed
