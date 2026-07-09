"""
简单线性回归 — 完整可执行模板
包含：残差诊断 + 主分析 + 效应量 + 可视化
"""
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

# ============ 测试数据 ============
np.random.seed(42)
n = 30
x = np.random.uniform(10, 50, n)
y = 2.5 * x + 10 + np.random.normal(0, 8, n)
df = pd.DataFrame({'x': x, 'y': y})

# ============ Step 1: 拟合模型 ============
X = sm.add_constant(df['x'])
model = sm.OLS(df['y'], X).fit()
print(model.summary())

# ============ Step 2: 残差诊断 ============
residuals = model.resid
_, p_norm = stats.shapiro(residuals)
print(f"\n残差正态性 p={p_norm:.4f}")

# ============ Step 3: Cook's distance ============
influence = model.get_influence()
cooks_d = influence.cooks_distance[0]
print(f"最大 Cook's distance: {np.max(cooks_d):.4f}")
outliers = np.where(cooks_d > 4/len(df))[0]
if len(outliers) > 0:
    print(f"⚠ 异常值索引: {outliers}")

# ============ Step 4: 报告 ============
print(f"\n回归方程: Y = {model.params.iloc[0]:.4f} + {model.params.iloc[1]:.4f} * X")
print(f"R² = {model.rsquared:.4f}, 调整R² = {model.rsquared_adj:.4f}")
print(f"F = {model.fvalue:.4f}, p = {model.f_pvalue:.4f}")
