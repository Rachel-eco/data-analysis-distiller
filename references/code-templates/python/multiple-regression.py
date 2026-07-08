"""
多元线性回归 — 完整可执行模板
包含：共线性检验 + 模型拟合 + 残差诊断 + 模型选择
"""
import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from scipy import stats

# ============ 测试数据 ============
np.random.seed(42)
n = 50
df = pd.DataFrame({
    'x1': np.random.normal(10, 3, n),
    'x2': np.random.normal(5, 2, n),
    'x3': np.random.normal(20, 5, n),
})
df['y'] = 2.5 + 0.8 * df['x1'] + 1.2 * df['x2'] + np.random.normal(0, 2, n)

# ============ Step 1: 共线性检验 (VIF) ============
X = df[['x1', 'x2', 'x3']]
X_const = sm.add_constant(X)
vif_data = pd.DataFrame()
vif_data['feature'] = X_const.columns
vif_data['VIF'] = [variance_inflation_factor(X_const.values, i) for i in range(X_const.shape[1])]
print("=== VIF 检验 ===")
print(vif_data.to_string(index=False))
high_vif = vif_data[vif_data['VIF'] > 10]
if len(high_vif) > 0:
    print(f"⚠ 存在严重共线性: {high_vif['feature'].tolist()}")

# ============ Step 2: 拟合全模型 ============
y = df['y']
model = sm.OLS(y, X_const).fit()
print("\n=== 回归结果 ===")
print(model.summary())

# ============ Step 3: 残差诊断 ============
residuals = model.resid
_, p_norm = stats.shapiro(residuals)
print(f"\n残差正态性 (Shapiro-Wilk): p = {p_norm:.4f}")
if p_norm < 0.05:
    print("⚠ 残差不满足正态性，考虑稳健回归或变量变换")

# Breusch-Pagan 方差齐性检验
from statsmodels.stats.diagnostic import het_breuschpagan
bp_stat, bp_p, _, _ = het_breuschpagan(residuals, X_const)
print(f"Breusch-Pagan 方差齐性: p = {bp_p:.4f}")
if bp_p < 0.05:
    print("⚠ 异方差，考虑加权最小二乘(WLS)")

# ============ Step 4: 异常值检测 (Cook's distance) ============
influence = model.get_influence()
cooks_d = influence.cooks_distance[0]
n_obs = len(df)
threshold = 4 / n_obs
outliers = np.where(cooks_d > threshold)[0]
print(f"\nCook's distance 阈值: {threshold:.4f}")
if len(outliers) > 0:
    print(f"⚠ 潜在异常值 (索引): {outliers.tolist()}")
else:
    print("无严重异常值")

# ============ Step 5: 模型摘要 ============
print(f"\n=== 模型摘要 ===")
print(f"R² = {model.rsquared:.4f}")
print(f"调整R² = {model.rsquared_adj:.4f}")
print(f"F = {model.fvalue:.4f}, p = {model.f_pvalue:.4f}")
print(f"AIC = {model.aic:.2f}")
