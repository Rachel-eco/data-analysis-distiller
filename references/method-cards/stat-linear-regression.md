---
method_id: stat-linear-regression
name_cn: 简单线性回归
name_en: Simple Linear Regression
category: [推断统计, 回归分析]
sub_category: 参数方法
tags: [连续变量, 线性关系, 预测, 相关]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 分析两个连续变量之间的线性关系
- 用一个自变量预测因变量
- 典型应用：温度与物种丰富度的关系、体长与体重的关系

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 连续 |
| 自变量类型 | 连续 |
| 最小样本量 | ≥ 20（推荐 ≥ 30） |
| 线性假设 | 因变量与自变量呈线性关系 |
| 独立性 | 残差相互独立 |
| 正态性 | 残差近似正态分布 |
| 方差齐性 | 残差方差恒定（同方差性） |

## 前置检验
1. 散点图检查线性关系
2. 残差正态性检验（Shapiro-Wilk）
3. 残差方差齐性检验（Breusch-Pagan 或视觉检查残差图）
4. 独立性检验（Durbin-Watson）
5. 异常值/高杠杆点检测（Cook's distance）

## 执行步骤
1. 绘制散点图初步判断线性关系
2. 拟合线性回归模型
3. 检查回归假设（残差诊断图）
4. 报告回归系数(b)、截距(a)、R²、F值、p值
5. 报告回归方程：Y = a + bX
6. 可视化：散点图 + 回归线 + 置信区间

## 效应量
- R²（决定系数）：自变量解释的方差比例
- 小=0.02, 中=0.15, 大=0.35（Cohen, 1988）

## 常见误用 ⚠️
- 不检查线性假设直接拟合
- 混淆相关与因果
- 外推到数据范围之外预测
- 忽略异常值和高杠杆点的影响
- 非线性关系强行用线性回归

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 非线性关系 | 多项式回归 / 非线性回归 |
| 多个自变量 | 多元线性回归 |
| 非正态残差 | 稳健回归 / 非参数方法 |
| 方差不齐 | 加权最小二乘(WLS) |

## 代码模板
### Python (scipy + statsmodels)
```python
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

# 简单线性回归
x = df['x'].values
y = df['y'].values

# 1. 拟合模型
X = sm.add_constant(x)  # 添加截距
model = sm.OLS(y, X).fit()
print(model.summary())

# 2. 残差诊断
residuals = model.resid
_, p_norm = stats.shapiro(residuals)
print(f"残差正态性 p={p_norm:.4f}")

# 3. Cook's distance (异常值检测)
influence = model.get_influence()
cooks_d = influence.cooks_distance[0]
print(f"最大 Cook's distance: {np.max(cooks_d):.4f}")

# 4. 可视化
import matplotlib.pyplot as plt
plt.scatter(x, y, alpha=0.6)
plt.plot(x, model.predict(X), 'r-')
plt.xlabel('X'); plt.ylabel('Y')
plt.show()
```

### R
```r
# 简单线性回归
model <- lm(y ~ x, data = df)
summary(model)

# 残差诊断
par(mfrow = c(2, 2))
plot(model)

# 正态性检验
shapiro.test(residuals(model))

# 异常值检测
cooks.distance(model)

# 置信区间
confint(model)
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.5
2. Cohen (1988) Statistical Power Analysis for the Behavioral Sciences
3. 验证状态: confirmed
