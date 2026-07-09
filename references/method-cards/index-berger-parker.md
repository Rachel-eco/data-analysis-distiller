---
method_id: index-berger-parker
name_cn: Berger-Parker 优势度指数
name_en: Berger-Parker Dominance Index
category: [描述指数, α多样性]
sub_category: 优势度指数
tags: [α多样性, 优势度, 最优势种, 描述性计算]
added_from: "Magurran (2004) Measuring Biological Diversity, Ch.4"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 衡量群落中最优势种的优势程度
- 关注单一物种对群落的控制力
- 生态学典型场景：评估干扰后优势种是否更突出

## 公式

```
D_BP = N_max / N
```
其中 N_max = 最丰度物种的个体数，N = 个体总数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种丰度表（个体计数） |
| 数据类型 | 非负整数计数 |
| 分布假设 | 无（描述性指数） |

## 执行步骤
1. 找出每个样本中最丰度物种的个体数 N_max
2. 计算个体总数 N
3. 计算 D_BP = N_max / N
4. 可选：均匀度形式 1/D_BP

## 值域与解释
- D_BP 范围：(0, 1]
- D_BP = 1：仅一个物种（完全优势）
- D_BP 越小：群落越均匀
- 仅考虑最优势种，忽略其余所有物种信息

## 常见误用 ⚠️
- 期望D_BP反映整体群落结构（实际仅看最优势种）
- 与Simpson指数混淆

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需综合优势度 | Simpson指数 |
| 需综合多样性 | Shannon-Wiener指数 |

## 代码模板
### Python (numpy)
```python
import numpy as np

counts = np.array([
    [10, 5, 3, 2, 0, 1],
    [8, 6, 4, 1, 1, 0],
    [15, 2, 1, 0, 0, 0],
])

def berger_parker(counts_row):
    row = counts_row[counts_row > 0]
    N_max = row.max()
    N = row.sum()
    return N_max / N

for i, row in enumerate(counts):
    print(f"样本{i+1}: D_BP = {berger_parker(row):.4f}")
```

### R (vegan)
```r
library(vegan)
counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0), nrow=3, byrow=TRUE)
# vegan无直接函数，手动计算
apply(counts, 1, function(x) max(x)/sum(x))
```

## 参考文献
1. 原始论文: Berger & Parker (1970) Diversity of planktonic Foraminifera. Deep-Sea Research 17:877-886
2. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
3. 验证状态: confirmed
