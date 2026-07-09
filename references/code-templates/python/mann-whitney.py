"""
Mann-Whitney U 检验 — 完整可执行模板
包含：前置检验 + 主分析 + 效应量 + 结果报告
"""
from scipy import stats
import numpy as np

# ============ 测试数据 ============
group1 = np.array([12, 15, 18, 22, 9, 14, 20, 16, 11, 25])
group2 = np.array([5, 8, 7, 10, 6, 9, 4, 11, 8, 7])

# ============ Step 1: 正态性检验（决定是否需要非参数方法）============
_, p_norm1 = stats.shapiro(group1)
_, p_norm2 = stats.shapiro(group2)
print(f"Shapiro-Wilk: group1 p={p_norm1:.4f}, group2 p={p_norm2:.4f}")
normal = p_norm1 > 0.05 and p_norm2 > 0.05

# ============ Step 2: 主分析 ============
if normal:
    # 满足正态性，推荐 t 检验（功效更高）
    print("数据满足正态性，推荐使用独立样本t检验（功效更高）")
    _, p_levene = stats.levene(group1, group2)
    equal_var = p_levene > 0.05
    t_stat, p_val = stats.ttest_ind(group1, group2, equal_var=equal_var)
    print(f"t检验: t = {t_stat:.4f}, p = {p_val:.4f}")
else:
    # 不满足正态性，使用 Mann-Whitney U
    u_stat, p_val = stats.mannwhitneyu(group1, group2, alternative='two-sided')
    print(f"\nMann-Whitney U检验: U = {u_stat:.4f}, p = {p_val:.4f}")

# ============ Step 3: 效应量 (rank-biserial correlation) ============
u_stat, _ = stats.mannwhitneyu(group1, group2, alternative='two-sided')
n1, n2 = len(group1), len(group2)
N = n1 + n2
# 标准正态近似
z = (u_stat - n1 * n2 / 2) / np.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
r_rb = z / np.sqrt(N)
print(f"Rank-biserial r = {r_rb:.4f}")
print(f"效应量解释: |r|<0.1(小), 0.1-0.3(中), >0.3(大)")

# ============ Step 4: 描述统计 ============
for i, g in enumerate([group1, group2], 1):
    print(f"Group{i}: Median={np.median(g):.2f}, IQR=[{np.percentile(g,25):.2f}, {np.percentile(g,75):.2f}], n={len(g)}")
