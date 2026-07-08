---
method_id: eco-shannon-index
name_cn: Shannon 多样性指数
name_en: Shannon Diversity Index
category: [生态专用, 多样性]
sub_category: α多样性
tags: [α多样性, 信息熵, 群落多样性, 物种丰富度, 均匀度]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 量化群落的α多样性（综合丰富度和均匀度）
- 比较不同处理或生境下的群落多样性差异
- 生态学典型场景：比较火烧与未烧样地间细菌/真菌群落的Shannon指数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种（OTU/ASV）丰度表，行为样本，列为物种 |
| 数据类型 | 个体计数或相对丰度 |
| 最小样本量 | 无严格限制，但需包含足够物种信息 |
| 分布假设 | 无 |

## 前置检验
1. 确认数据为物种丰度（非环境变量）
2. 检查是否需要抽平（rarefaction）以统一测序深度
3. 去除singleton或低丰度类群（视研究需要）

## 执行步骤
1. 对每个样本，计算各物种相对丰度 p_i = n_i / N
2. 计算Shannon指数：H' = -Σ(p_i × ln(p_i))，仅对p_i > 0的项求和
3. 可选：计算Shannon均匀度：J = H' / ln(S)，S为物种数
4. 比较各组Shannon指数差异（通常用ANOVA或Kruskal-Wallis）
5. 可视化：箱线图展示各组Shannon指数分布

## 效应量
- Shannon指数本身即为效应度量
- 典型范围：0-5（微生物群落常见2-6）
- 均匀度J范围0-1

## 常见误用 ⚠️
- 不抽平直接比较不同测序深度的样本
- 混淆Shannon指数与Shannon均匀度
- 对不包含物种丰度的环境数据计算Shannon指数
- 忽略Shannon指数对稀有种的敏感性（与Simpson指数不同）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 更侧重优势种 | Simpson指数（对稀有种不敏感） |
| 仅关注物种数 | 物种丰富度(S) / Chao1 |
| 仅关注均匀度 | Pielou均匀度(J) |
| 需同时考虑多个指数 | Hill多样性指数族 |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.diversity import alpha_diversity

# 测试数据：3个样本的物种丰度表
counts = np.array([
    [10, 5, 3, 2, 0, 1],  # 样本1
    [8, 6, 4, 1, 1, 0],   # 样本2
    [15, 2, 1, 0, 0, 0],  # 样本3
])

# Shannon指数
shannon = alpha_diversity('shannon', counts)
print("Shannon indices:", shannon)

# 手动计算
def shannon_index(counts_row):
    p = counts_row[counts_row > 0] / counts_row.sum()
    return -np.sum(p * np.log(p))

for i, row in enumerate(counts):
    print(f"样本{i+1}: H'={shannon_index(row):.4f}")
```

### R (vegan)
```r
library(vegan)
# 测试数据
counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0), nrow=3, byrow=TRUE)
diversity(counts, index="shannon")
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证源: Shannon (1948) Bell System Technical Journal
4. 验证状态: confirmed
