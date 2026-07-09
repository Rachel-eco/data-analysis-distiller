---
method_id: stat-repeated-measures-anova
name_cn: 重复测量方差分析
name_en: Repeated Measures ANOVA
category: [推断统计, 均值比较]
sub_category: 参数检验
tags: [重复测量, 纵向数据, 组内设计, 球形检验]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 同一组受试者在多个时间点/条件下的均值比较
- 分析组内因素的主效应及交互效应
- 典型应用：不同时间点的生态指标变化、不同处理条件下的响应比较

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续 |
| 自变量类型 | 组内因素（重复测量）+ 可选组间因素 |
| 球形性 | 差值的方差应相等（Mauchly 检验） |
| 正态性 | 差值近似正态 |
| 样本量 | 受试者数 ≥ 10（推荐 ≥ 20） |

## 前置检验
1. 正态性检验（差值或残差）
2. Mauchly 球形性检验
3. 若球形性不满足 → 使用 Greenhouse-Geisser 或 Huynh-Feldt 校正

## 执行步骤
1. 检查数据格式（宽格式 ↔ 长格式转换）
2. 正态性 + 球形性检验
3. 执行重复测量ANOVA
4. 若球形性不满足 → 报告校正后的自由度和p值
5. 若显著 → 事后成对比较（Bonferroni / Holm 校正）
6. 报告 F值、df、p值、η²p（偏 eta 方）
7. 可视化：个体轨迹图 + 均值变化图

## 效应量
- η²p（偏 eta 方）= SS_effect / (SS_effect + SS_error)
- 小=0.01, 中=0.06, 大=0.14

## 常见误用 ⚠️
- 忽略球形性假设（导致I类错误膨胀）
- 将重复测量数据当独立样本处理
- 缺失值处理不当（列表删除 vs 插补）
- 不报告校正因子（ε）
- 时间序列数据误用重复测量ANOVA（应考虑自相关）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 球形性严重违反 | 线性混合效应模型 |
| 非正态 | 非参数重复测量（Friedman） |
| 有缺失值 | 线性混合效应模型（更灵活） |
| 复杂设计 | 混合效应模型 |

## 代码模板
### Python (pingouin 推荐)
```python
import pingouin as pg

# 重复测量 ANOVA（长格式数据）
# df: subject (受试者ID), time (时间点), value (因变量)
result = pg.rm_anova(data=df, dv='value', within='time', subject='subject')
print(result)

# 球形性检验
spher = pg.sphericity(data=df, dv='value', within='time', subject='subject')
print(spher)

# 事后比较
posthoc = pg.pairwise_ttests(data=df, dv='value', within='time', 
                              subject='subject', padjust='bonferroni')
print(posthoc)
```

### R
```r
# 重复测量 ANOVA (afex 包)
library(afex)
result <- aov_ez(data = df, id = "subject", dv = "value", within = "time")
summary(result)

# 球形性检验自动执行并报告校正
# afex 默认使用 Greenhouse-Geisser 校正

# 线性混合效应模型（更灵活的替代）
library(lme4)
model <- lmer(value ~ time + (1|subject), data = df)
anova(model)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.11
2. Maxwell & Delaney (2004) Designing Experiments and Analyzing Data, Ch.14
3. 验证状态: confirmed
