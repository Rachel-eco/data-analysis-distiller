---
method_id: index-shannon-wiener
name_cn: Shannon-Wiener 多样性指数
name_en: Shannon-Wiener Diversity Index
category: [描述指数, α多样性]
sub_category: 信息熵多样性
tags: [α多样性, 信息熵, 群落多样性, 物种丰富度, 均匀度, 描述性计算]
added_from: "Magurran (2004) Measuring Biological Diversity, Ch.4"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 量化群落的α多样性（综合丰富度和均匀度的信息熵度量）
- 比较不同处理或生境下的群落多样性差异
- 生态学典型场景：比较火烧与未烧样地间细菌/真菌群落的Shannon指数
- 评估群落受干扰程度（低Shannon值暗示优势种突出）

## 公式

**Shannon-Wiener 指数 (H')：**
```
H' = -Σ(p_i × ln(p_i))    对所有 p_i > 0 求和
```
其中 p_i = n_i / N 为第i个物种的相对丰度

**Shannon 均匀度 (J)：**
```
J = H' / ln(S)
```
其中 S 为物种数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种（OTU/ASV）丰度表，行为样本，列为物种 |
| 数据类型 | 个体计数或相对丰度 |
| 最小样本量 | 无严格限制，但需包含足够物种信息 |
| 分布假设 | 无（描述性指数，非假设检验） |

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

## 值域与解释
- H' 范围：[0, +∞)，典型生态数据 1-5
- H' = 0：仅一个物种（完全优势）
- H' 越大：群落越均匀、物种越丰富
- 均匀度 J 范围：(0, 1]
- J 接近1：物种均匀分布；J 接近0：少数优势种主导

## 常见误用 ⚠️
- 不抽平直接比较不同测序深度的样本
- 混淆Shannon指数(H')与Shannon均匀度(J)
- 对不包含物种丰度的环境数据计算Shannon指数
- 忽略Shannon指数对稀有种的敏感性（与Simpson指数不同）
- 用ln还是log₂未统一（不同软件默认不同，结果不可直接比较）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 更侧重优势种 | Simpson指数（对稀有种不敏感） |
| 仅关注物种数 | 物种丰富度(S) / Chao1 |
| 仅关注均匀度 | Pielou均匀度(J) |
| 需同时考虑多个指数 | Hill多样性指数族 |

## 代码模板
### Python (scipy + numpy)
```python
import numpy as np
from scipy.stats import entropy

# 测试数据：3个样本的物种丰度表
counts = np.array([
    [10, 5, 3, 2, 0, 1],  # 样本1
    [8, 6, 4, 1, 1, 0],   # 样本2
    [15, 2, 1, 0, 0, 0],  # 样本3
])

def shannon_wiener(counts_row):
    """计算Shannon-Wiener指数和均匀度"""
    row = counts_row[counts_row > 0]  # 去除零
    N = row.sum()
    p = row / N
    H = -np.sum(p * np.log(p))  # 自然对数
    S = len(row)
    J = H / np.log(S) if S > 1 else 0
    return H, J, S

print("样本 | H' | J | S")
print("-" * 40)
for i, row in enumerate(counts):
    H, J, S = shannon_wiener(row)
    print(f"  {i+1}  | {H:.4f} | {J:.4f} | {S}")
```

### R (vegan)
```r
library(vegan)

# 测试数据
counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0),
                 nrow=3, byrow=TRUE)

# Shannon指数
H <- diversity(counts, index="shannon")
# 均匀度
J <- H / log(specnumber(counts))

data.frame(Sample=1:3, Shannon=round(H,4), Evenness=round(J,4))
```

## 参考文献
1. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
2. 原始论文: Shannon (1948) A Mathematical Theory of Communication. Bell System Technical Journal 27:379-423
3. 生态学经典: Pielou (1966) The measurement of diversity in different types of biological collections. J. Theoretical Biology 13:131-144
4. 验证状态: confirmed
