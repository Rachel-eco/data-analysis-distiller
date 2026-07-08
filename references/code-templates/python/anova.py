"""
单因素方差分析 — 完整可执行模板
包含：前置检验 + 主分析 + 事后比较 + 效应量
"""
from scipy import stats
import numpy as np
import pandas as pd
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# ============ 测试数据 ============
np.random.seed(42)
df = pd.DataFrame({
    'value': np.concatenate([
        np.random.normal(25, 3, 15),  # 组1
        np.random.normal(22, 3, 15),  # 组2
        np.random.normal(28, 3, 15),  # 组3
    ]),
    'group': ['A']*15 + ['B']*15 + ['C']*15
})

groups = [df[df['group']==g]['value'].values for g in df['group'].unique()]

# ============ Step 1: 正态性检验（残差） ============
residuals = df['value'] - df.groupby('group')['value'].transform('mean')
_, p_norm = stats.shapiro(residuals)
print(f"残差正态性 p={p_norm:.4f}")

# ============ Step 2: 方差齐性检验 ============
_, p_levene = stats.levene(*groups)
print(f"Levene p={p_levene:.4f}")

# ============ Step 3: 单因素 ANOVA ============
f_stat, p_val = stats.f_oneway(*groups)
print(f"\nANOVA: F = {f_stat:.4f}, p = {p_val:.4f}")

# ============ Step 4: 效应量 (η²) ============
ss_between = sum(len(g) * (np.mean(g) - np.mean(df['value']))**2 for g in groups)
ss_total = np.sum((df['value'] - np.mean(df['value']))**2)
eta_sq = ss_between / ss_total
print(f"η² = {eta_sq:.4f}")

# ============ Step 5: 事后比较 (Tukey HSD) ============
if p_val < 0.05:
    tukey = pairwise_tukeyhsd(df['value'], df['group'])
    print(f"\nTukey HSD:\n{tukey}")
