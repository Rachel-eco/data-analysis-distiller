---
method_id: stat-multiple-regression
name_cn: 多元线性回归
name_en: Multiple Linear Regression
category: [推断统计, 回归分析]
sub_category: 参数方法
tags: [连续变量, 多自变量, 预测, 模型选择, 共线性]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 用多个自变量预测一个连续因变量
- 评估多个因子对因变量的独立贡献
- 典型应用：多环境因子预测物种丰富度、多性状预测生态位宽度

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续 |
| 自变量类型 | 连续和/或分类（虚拟编码） |
| 线性假设 | 因变量与各自变量呈线性关系 |
| 独立性 | 残差相互独立 |
| 正态性 | 残差近似正态 |
| 方差齐性 | 残差方差恒定 |
| 无严重共线性 | VIF < 10（严格 < 5） |

## 前置检验
1. 散点图矩阵检查各自变量与因变量的关系
2. 计算自变量间相关系数，检查共线性
3. VIF（方差膨胀因子）检验
4. 残差诊断（正态性、方差齐性、独立性）
5. 异常值与高杠杆点检测（Cook's distance）

## 执行步骤
1. 数据预处理（标准化/中心化、缺失值处理）
2. 检查共线性（VIF）
3. 拟合全模型
4. 模型选择（逐步回归 / AIC / 全子集回归）
5. 残差诊断
6. 报告：回归系数、标准误、t值、p值、R²、调整R²、F值
7. 可视化：残差图、系数图、预测 vs 观测图

## 效应量
- 调整 R²（校正自变量数量的决定系数）
- f² = (R² / (1 - R²))（Cohen's f²）
- 小=0.02, 中=0.15, 大=0.35

## 常见误用 ⚠️
- 忽略共线性（高度相关自变量导致系数不稳定）
- 过度依赖逐步回归（可能遗漏重要变量）
- 样本量不足（推荐 N ≥ 10k + 1，k 为自变量数）
- 不做残差诊断
- 混淆统计显著与实际重要

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 非线性关系 | 多项式回归 / GAM |
| 高维数据 | 岭回归 / LASSO / 弹性网 |
| 因变量非正态 | GLM |
| 分层/嵌套结构 | 混合效应模型 |

## 代码模板
### Python (statsmodels)
```python
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

# 多元线性回归
X = df[['x1', 'x2', 'x3']]
X = sm.add_constant(X)
y = df['y']

# 1. 共线性检验 (VIF)
vif_data = pd.DataFrame()
vif_data['feature'] = X.columns
vif_data['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]
print(vif_data)

# 2. 拟合模型
model = sm.OLS(y, X).fit()
print(model.summary())

# 3. 残差诊断
residuals = model.resid
from scipy import stats
_, p_norm = stats.shapiro(residuals)
print(f"残差正态性 p={p_norm:.4f}")
```

### R
```r
# 多元线性回归
model <- lm(y ~ x1 + x2 + x3, data = df)
summary(model)

# 共线性检验
library(car)
vif(model)

# 残差诊断
par(mfrow = c(2, 2))
plot(model)

# 模型选择 (AIC)
library(MuMIn)
dredge(model)

# 混合效应模型（如有嵌套结构）
library(lme4)
mixed_model <- lmer(y ~ x1 + x2 + (1|group), data = df)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.6
2. Zuur et al. (2010) A Beginner's Guide to GLM and GLMM
3. 验证状态: confirmed
