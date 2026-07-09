---
method_id: index-simpson
name_cn: Simpson 多样性指数
name_en: Simpson Diversity Index
category: [描述指数, α多样性]
sub_category: 优势度多样性
tags: [α多样性, 优势度, 群落多样性, 描述性计算, 对稀有不敏感]
added_from: "Magurran (2004) Measuring Biological Diversity, Ch.4"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 量化群落中优势种的贡献（对稀有种不敏感）
- 当关注群落中常见物种的多样性时使用
- 与Shannon指数互补：Shannon偏重稀有种，Simpson偏重优势种
- 生态学典型场景：评估群落受干扰后优势种变化

## 公式

**Simpson 指数 (D)：**
```
D = Σ(p_i²)    p_i 为第i物种相对丰度
```

**Simpson 多样性指数 (1-D)：**
```
1 - D = 1 - Σ(p_i²)
```
含义：随机抽取两个个体属于不同物种的概率

**Simpson 倒数指数 (1/D)：**
```
1/D = 1 / Σ(p_i²)
```
含义：等价物种数（有效物种数）

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种丰度表，行为样本，列为物种 |
| 数据类型 | 个体计数或相对丰度 |
| 最小样本量 | 无严格限制 |
| 分布假设 | 无（描述性指数） |

## 前置检验
1. 确认数据为物种丰度
2. 检查是否需要抽平
3. 确认研究关注的是优势种而非稀有种

## 执行步骤
1. 对每个样本，计算各物种相对丰度 p_i = n_i / N
2. 计算Simpson指数 D = Σ(p_i²)
3. 转换为常用形式：1-D（多样性）或 1/D（等价物种数）
4. 比较各组Simpson指数差异
5. 可视化：箱线图展示各组Simpson指数分布

## 值域与解释
- D 范围：(0, 1]，D越大优势种越突出
- 1-D 范围：[0, 1)，1-D越大多样性越高
- 1/D 范围：[1, S]，1/D=S时完全均匀
- 对稀有种不敏感：添加稀有种几乎不影响Simpson值

## 常见误用 ⚠️
- 混淆 D、1-D、1/D 三种形式（文献中均称"Simpson指数"但含义不同）
- 与Shannon指数混用比较（两者度量侧重点不同）
- 不说明使用哪种Simpson形式

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需对稀有种敏感 | Shannon-Wiener指数 |
| 仅关注最优势种 | Berger-Parker指数 |
| 需统一框架 | Hill多样性指数族（q=0丰富度, q=1 Shannon, q=2 Simpson） |

## 代码模板
### Python (numpy)
```python
import numpy as np

# 测试数据
counts = np.array([
    [10, 5, 3, 2, 0, 1],
    [8, 6, 4, 1, 1, 0],
    [15, 2, 1, 0, 0, 0],
])

def simpson_index(counts_row):
    """计算Simpson指数的三种形式"""
    row = counts_row[counts_row > 0]
    N = row.sum()
    p = row / N
    D = np.sum(p ** 2)          # Simpson concentration
    inv_D = 1 / D               # Simpson reciprocal (effective species)
    one_minus_D = 1 - D         # Simpson diversity (Gini-Simpson)
    return D, one_minus_D, inv_D

print("样本 | D | 1-D | 1/D")
print("-" * 50)
for i, row in enumerate(counts):
    D, one_minus_D, inv_D = simpson_index(row)
    print(f"  {i+1}  | {D:.4f} | {one_minus_D:.4f} | {inv_D:.4f}")
```

### R (vegan)
```r
library(vegan)

counts <- matrix(c(10,5,3,2,0,1, 8,6,4,1,1,0, 15,2,1,0,0,0),
                 nrow=3, byrow=TRUE)

# Simpson指数 (vegan返回1/D形式)
simpson_inv <- diversity(counts, index="simpson")
# Gini-Simpson (1-D)
simpson_gini <- diversity(counts, index="ginisimpson")

data.frame(Sample=1:3, InvSimpson=round(simpson_inv,4),
           GiniSimpson=round(simpson_gini,4))
```

## 参考文献
1. 方法教材: Magurran (2004) Measuring Biological Diversity, Ch.4
2. 原始论文: Simpson (1949) Measurement of Diversity. Nature 163:688
3. Hill框架: Hill (1973) Diversity and Evenness: A Unifying Notation. Ecology 54:427-432
4. 验证状态: confirmed
