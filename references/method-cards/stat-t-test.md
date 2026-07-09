---
method_id: stat-t-test
name_cn: 独立样本t检验
name_en: Independent Samples t-test
category: [推断统计, 均值比较]
sub_category: 参数检验
tags: [两组比较, 连续变量, 正态分布]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 比较两组独立样本的均值是否存在显著差异
- 因变量为连续变量，自变量为二分类变量
- 典型应用：处理组 vs 对照组、雄性 vs 雌性、两个不同地点

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续（区间/比率） |
| 自变量类型 | 二分类（独立组） |
| 最小样本量 | 每组 ≥ 30（严格时需功效分析） |
| 分布假设 | 两组均近似正态 |
| 方差假设 | 方差齐性（不满足时用Welch校正） |
| 独立性 | 观测值相互独立 |

## 前置检验
1. Shapiro-Wilk 正态性检验（每组）
2. Levene 方差齐性检验
3. 若正态性不满足 → 转向 Mann-Whitney U 检验

## 执行步骤
1. 检查数据格式与缺失值
2. 分组描述统计（均值、标准差、n）
3. 正态性检验 + 方差齐性检验
4. 选择标准t检验 / Welch t检验
5. 报告 t值、自由度、p值、效应量(Cohen's d)
6. 可视化：箱线图 + 均值点

## 效应量
- Cohen's d = (M₁ - M₂) / SD_pooled
- 小=0.2, 中=0.5, 大=0.8

## 常见误用 ⚠️
- 多次t检验代替ANOVA（增加I类错误率）
- 配对数据误用独立样本t检验
- 不报告效应量，仅报告p值
- 小样本不检查正态性

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 非正态 | Mann-Whitney U |
| 配对设计 | 配对t检验 |
| 多组比较 | 单因素ANOVA |
| 方差不齐 | Welch t检验 |

## 代码模板
### Python (scipy)
```python
from scipy import stats
import numpy as np

# 独立样本t检验
group1 = np.array([...])  # 第一组数据
group2 = np.array([...])  # 第二组数据

# 1. 正态性检验
stat1, p_norm1 = stats.shapiro(group1)
stat2, p_norm2 = stats.shapiro(group2)
print(f"Shapiro-Wilk: group1 p={p_norm1:.4f}, group2 p={p_norm2:.4f}")

# 2. 方差齐性检验
stat_levene, p_levene = stats.levene(group1, group2)
print(f"Levene: p={p_levene:.4f}")

# 3. t检验（Welch校正当方差不齐）
equal_var = p_levene > 0.05
t_stat, p_val = stats.ttest_ind(group1, group2, equal_var=equal_var)
print(f"t = {t_stat:.4f}, p = {p_val:.4f}, equal_var = {equal_var}")

# 4. Cohen's d
sd_pooled = np.sqrt(((len(group1)-1)*np.var(group1,ddof=1) + 
                      (len(group2)-1)*np.var(group2,ddof=1)) / 
                     (len(group1)+len(group2)-2))
cohens_d = (np.mean(group1) - np.mean(group2)) / sd_pooled
print(f"Cohen's d = {cohens_d:.4f}")
```

### R
```r
# 独立样本t检验
# 假设数据框 df 包含列 value (因变量) 和 group (自变量)

# 正态性检验
by(df$value, df$group, shapiro.test)

# 方差齐性检验
car::leveneTest(value ~ group, data = df)

# t检验
result <- t.test(value ~ group, data = df, var.equal = TRUE)  # 方差齐
# result <- t.test(value ~ group, data = df, var.equal = FALSE)  # Welch校正

# 效应量
library(effectsize)
cohens_d(value ~ group, data = df)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.3
2. Sokal & Rohlf (1995) Biometry, Ch.7
3. 验证状态: confirmed
