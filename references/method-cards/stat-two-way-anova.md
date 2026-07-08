---
method_id: stat-two-way-anova
name_cn: 双因素方差分析
name_en: Two-way ANOVA
category: [推断统计, 方差分析]
sub_category: 参数检验
tags: [多组比较, 两因子, 交互效应, 连续变量, 正态分布, 方差齐性]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 检验两个分类自变量（因子）及其交互作用对连续因变量的影响
- 生态学典型场景：比较处理（如火烧/未烧）× 土壤深度对土壤理化性质或微生物α多样性的影响
- 需要同时评估主效应和交互效应的实验设计

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续变量（如土壤pH、酶活性、Shannon指数） |
| 自变量类型 | 两个分类变量（因子），每个因子≥2水平 |
| 最小样本量 | 每个组合（cell）≥2个重复，推荐≥5 |
| 分布假设 | 残差正态分布、各组方差齐性、观测独立 |
| 设计类型 | 完全随机设计或随机区组设计 |

## 前置检验
1. Shapiro-Wilk 正态性检验 — 检验各组残差是否正态；若不满足 → 考虑数据转换或非参数替代
2. Hartley / Levene 方差齐性检验 — 检验各组方差是否齐性；若不满足 → Welch 修正或非参数替代
3. 独立性检查 — 确保观测间无时空自相关

## 执行步骤
1. 检查数据完整性，确认完全/不完全交叉设计
2. 执行前置检验（正态性、方差齐性）
3. 拟合双因素模型：Y ~ FactorA + FactorB + FactorA:FactorB
4. 检查交互效应显著性：若交互显著 → 进行简单效应分析（simple effect tests）
5. 若交互不显著 → 分别报告两个主效应
6. 对显著主效应执行事后多重比较（如 Tukey HSD）
7. 报告：F值、df、p值、效应量(η²)，多重比较结果

## 效应量
- 偏η² (partial eta-squared): SS_effect / (SS_effect + SS_error)
- 小=0.01, 中=0.06, 大=0.14
- 广义η² (generalized eta-squared) 更推荐用于有交互效应的设计

## 常见误用 ⚠️
- 交互效应显著时仍单独解读主效应（应先做简单效应分析）
- 不做前置检验直接进行ANOVA
- 重复测量数据误用独立样本双因素ANOVA（应使用重复测量ANOVA或混合模型）
- 事后比较不校正p值，增加I类错误率

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 方差不齐 | Welch 双因素ANOVA / 异方差ANOVA |
| 非正态分布 | 对齐秩双因素ANOVA (Aligned Rank Transform) / 置换检验 |
| 重复测量 | 重复测量ANOVA / 线性混合效应模型 |
| 有协变量 | 双因素协方差分析 (Two-way ANCOVA) |

## 代码模板
### Python (statsmodels)
```python
import numpy as np
import pandas as pd
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from scipy.stats import shapiro, levene

# 测试数据
np.random.seed(42)
data = pd.DataFrame({
    'value': np.concatenate([
        np.random.normal(5, 1, 15), np.random.normal(7, 1, 15),  # A1
        np.random.normal(6, 1, 15), np.random.normal(8, 1, 15),  # A2
    ]),
    'factorA': ['A1']*30 + ['A2']*30,
    'factorB': ['B1']*15 + ['B2']*15 + ['B1']*15 + ['B2']*15,
})

# 前置检验
stat_sw, p_sw = shapiro(data['value'])
stat_lv, p_lv = levene(
    data.loc[(data.factorA=='A1') & (data.factorB=='B1'), 'value'],
    data.loc[(data.factorA=='A1') & (data.factorB=='B2'), 'value'],
    data.loc[(data.factorA=='A2') & (data.factorB=='B1'), 'value'],
    data.loc[(data.factorA=='A2') & (data.factorB=='B2'), 'value'],
)
print(f"Shapiro-Wilk p={p_sw:.4f}, Levene p={p_lv:.4f}")

# 双因素ANOVA
model = ols('value ~ C(factorA) * C(factorB)', data=data).fit()
anova_table = anova_lm(model, typ=2)
print(anova_table)

# 效应量 (partial eta-squared)
ss_effect = anova_table['sum_sq']
ss_error = anova_table.loc['Residual', 'sum_sq']
partial_eta_sq = ss_effect / (ss_effect + ss_error)
print("Partial eta-squared:\n", partial_eta_sq)

# 事后比较 (Tukey HSD)
tukey = pairwise_tukeyhsd(data['value'], data['factorA'] + '_' + data['factorB'])
print(tukey)
```

### R
```r
# 测试数据
set.seed(42)
data <- data.frame(
  value = c(rnorm(15, 5, 1), rnorm(15, 7, 1), rnorm(15, 6, 1), rnorm(15, 8, 1)),
  factorA = rep(c("A1", "A2"), each = 30),
  factorB = rep(rep(c("B1", "B2"), each = 15), 2)
)

# 前置检验
shapiro.test(residuals(lm(value ~ factorA * factorB, data)))
bartlett.test(value ~ interaction(factorA, factorB), data)

# 双因素ANOVA
model <- aov(value ~ factorA * factorB, data = data)
summary(model)

# 效应量
library(effectsize)
eta_squared(model, partial = TRUE)

# 事后比较
TukeyHSD(model)
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.4
3. 验证源: Sokal & Rohlf (1995) Biometry, Ch.9
4. 验证状态: confirmed
