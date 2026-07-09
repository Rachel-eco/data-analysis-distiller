---
method_id: index-margalef
name_cn: Margalef 丰富度指数
name_en: Margalef Richness Index
category: [描述指数, α多样性]
sub_category: 丰富度指数
tags: [α多样性, 丰富度, 物种数, 个体总数, 描述性计算]
added_from: "Magurran (2004) Measuring Biological Diversity, Ch.4"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 衡量群落物种丰富度（校正个体总数后的物种数）
- 当样本间个体总数差异较大时，Margalef指数比原始物种数S更可比
- 生态学典型场景：比较不同采样努力量样地的物种丰富度

## 公式

```
d = (S - 1) / ln(N)
```
其中 S = 物种数，N = 个体总数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种丰度表（个体计数） |
| 数据类型 | 非负整数计数 |
| 最小样本量 | N > 1 |
| 分布假设 | 无（描述性指数） |

## 前置检验
1. 确认数据为个体计数（非相对丰度）
2. 检查N是否足够大（N很小时d不稳定）

## 执行步骤
1. 统计每个样本的物种数 S 和个体总数 N
2. 计算 d = (S - 1) / ln(N)
3. 比较各组Margalef指数差异
4. 可视化：箱线图展示各组分布

## 值域与解释
- d 范围：[0, +∞)
- d 越大：物种越丰富（相对于个体总数）
- 典型生态数据：1-10
- 对采样努力量有一定校正作用

## 常见误用 ⚠️
- 对相对丰度数据计算（需个体计数）
- 采样极不充分时过度信赖（仍受采样偏差影响）
- 与Menhinick指数(d = S/√N)混淆

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需估计未观测物种 | Chao1 / ACE |
| 另一种丰富度校正 | Menhinick指数 (S/√N) |
| 不需校正 | 观测物种丰富度 S_obs |

## 代码模板
### Python (numpy)
```python
import numpy as np

counts = np.array([
    [10, 5, 3, 2, 0, 1],
    [8, 6, 4, 1, 1, 0],
    [15, 2, 1, 0, 0, 0],
])

def margalef_index(counts_row):
    """计算Margalef丰富度指数"""
    row = counts_row[counts_row > 0]
    S = len(row)  # 物种数
    N = row.sum()  # 个体总数
    d = (S - 1) / np.log(N) if N > 1 else 0
    return d, S, N

print("样本 | d | S | N")
print("-" * 40)
for i, row in enumerate(counts):
    d, S, N = margalef_index(row)
    print(f"  {i+1}  | {d:.4f} | {S} | {N}")
```

### R (vegan)
```r
library(vegan)

counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0),
                 nrow=3, byrow=TRUE)

S <- specnumber(counts)
N <- rowSums(counts)
d <- (S - 1) / log(N)

data.frame(Sample=1:3, Margalef=round(d,4), S=S, N=N)
```

## 参考文献
1. 原始论文: Margalef (1958) Information theory in ecology. General Systems 3:36-71
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证状态: confirmed
