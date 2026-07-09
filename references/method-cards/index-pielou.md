---
method_id: index-pielou
name_cn: Pielou 均匀度指数
name_en: Pielou Evenness Index
category: [描述指数, α多样性]
sub_category: 均匀度指数
tags: [α多样性, 均匀度, 物种分布, 描述性计算]
added_from: "Pielou (1966) J. Theoretical Biology 13:131-144"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 衡量群落中物种丰度分布的均匀程度
- 区分"物种多但不均匀"与"物种少但均匀"的群落
- 与Shannon指数配合使用：J = H'/ln(S)
- 生态学典型场景：评估干扰是否导致群落均匀度下降

## 公式

```
J = H' / ln(S)
```
其中 H' = Shannon-Wiener指数，S = 物种数

等价形式：
```
J = -Σ(p_i × ln(p_i)) / ln(S)
```

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种丰度表 |
| 数据类型 | 个体计数或相对丰度 |
| 最小样本量 | S > 1（仅一个物种时J无意义） |
| 分布假设 | 无（描述性指数） |

## 前置检验
1. 确认数据为物种丰度
2. 检查物种数 S > 1

## 执行步骤
1. 计算Shannon指数 H' = -Σ(p_i × ln(p_i))
2. 统计物种数 S
3. 计算均匀度 J = H' / ln(S)
4. 比较各组均匀度差异
5. 可视化：箱线图展示各组J分布

## 值域与解释
- J 范围：(0, 1]
- J = 1：所有物种丰度完全相等（最大均匀）
- J 接近0：少数物种占绝对优势（极不均匀）
- 典型生态数据：0.3-0.9

## 常见误用 ⚠️
- 与Shannon均匀度（同一公式）重复计算
- 对S极小的样本过度解读（S=2时J很不稳定）
- 忽略J对稀有种的敏感性

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 基于Simpson的均匀度 | E₁/D = (1/D) / S |
| 不依赖Shannon | Heip均匀度 E = (e^H' - 1) / (S - 1) |
| 基于优势度 | Berger-Parker指数（1/D_BP） |

## 代码模板
### Python (numpy)
```python
import numpy as np

counts = np.array([
    [10, 5, 3, 2, 0, 1],
    [8, 6, 4, 1, 1, 0],
    [15, 2, 1, 0, 0, 0],
])

def pielou_evenness(counts_row):
    """计算Pielou均匀度指数"""
    row = counts_row[counts_row > 0]
    S = len(row)
    if S <= 1:
        return 0.0, 0.0, S
    N = row.sum()
    p = row / N
    H = -np.sum(p * np.log(p))
    J = H / np.log(S)
    return J, H, S

print("样本 | J | H' | S")
print("-" * 45)
for i, row in enumerate(counts):
    J, H, S = pielou_evenness(row)
    print(f"  {i+1}  | {J:.4f} | {H:.4f} | {S}")
```

### R (vegan)
```r
library(vegan)

counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0),
                 nrow=3, byrow=TRUE)

H <- diversity(counts, index="shannon")
S <- specnumber(counts)
J <- H / log(S)

data.frame(Sample=1:3, Pielou=round(J,4), Shannon=round(H,4), S=S)
```

## 参考文献
1. 原始论文: Pielou (1966) The measurement of diversity in different types of biological collections. J. Theoretical Biology 13:131-144
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证状态: confirmed
