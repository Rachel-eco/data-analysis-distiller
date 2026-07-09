---
method_id: stat-spearman-correlation
name_cn: Spearman 秩相关分析
name_en: Spearman Rank Correlation Analysis
category: [描述统计, 关联分析]
sub_category: 非参数相关
tags: [非参数, 秩相关, 单调关系, 等级变量, 不要求正态]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 检验两个变量间的单调关系（不限于线性）
- 数据不满足正态分布或为等级/序数数据时
- 生态学典型场景：优势菌群相对丰度与土壤理化性质的相关性；共现网络构建中物种间关联
- 对异常值比Pearson相关更稳健

## 数据要求
| 要求 | 说明 |
|------|------|
| 变量类型 | 连续或序数变量均可 |
| 最小样本量 | ≥4（推荐≥10） |
| 分布假设 | 无正态性要求，仅需连续或可排序 |
| 关系类型 | 检测单调关系（非线性单调也可检测） |

## 前置检验
1. 检查数据是否为连续或可排序变量
2. 散点图检查是否存在单调趋势
3. 若数据正态且关系线性 → 可考虑Pearson相关（功效更高）

## 执行步骤
1. 将两个变量的观测值分别转换为秩次
2. 计算秩次差的平方和：Σd²
3. 计算Spearman ρ：ρ = 1 - 6Σd² / (n(n²-1))，或用Pearson公式对秩次计算
4. 检验H0: ρ = 0，计算p值
5. 报告：ρ值、p值、样本量n
6. 可视化：散点图 + 拟合线

## 效应量
- ρ 本身即为效应量
- |ρ| 小=0.1, 中=0.3, 大=0.5
- ρ² 可解释为方差解释比例（类似R²）

## 常见误用 ⚠️
- 将Spearman ρ解释为线性相关系数（应为单调相关）
- 有大量结值（ties）时不做修正
- 对明显非线性非单调关系使用Spearman（应考虑其他方法）
- 在共现网络中仅依赖Spearman p值不设|r|阈值

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 数据正态+线性关系 | Pearson相关（功效更高） |
| 非单调非线性关系 | 距离相关 (Distance Correlation) |
| 有大量结值 | Kendall's τ |
| 控制协变量 | 偏相关分析 |

## 代码模板
### Python (scipy)
```python
import numpy as np
from scipy.stats import spearmanr

# 测试数据
np.random.seed(42)
x = np.random.uniform(1, 10, 30)
y = 2 * np.log(x) + np.random.normal(0, 0.5, 30)  # 单调非线性关系

rho, p = spearmanr(x, y)
print(f"Spearman rho={rho:.4f}, p={p:.4f}")
```

### R
```r
set.seed(42)
x <- runif(30, 1, 10)
y <- 2 * log(x) + rnorm(30, 0, 0.5)
cor.test(x, y, method = "spearman")
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Hollander & Wolfe (1999) Nonparametric Statistical Methods, Ch.8
3. 验证源: Quinn & Keough (2002) Ch.5
4. 验证状态: confirmed
