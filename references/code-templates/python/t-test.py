"""
独立样本 t 检验 — 完整可执行模板
包含：前置检验 + 主分析 + 效应量 + 结果报告
"""
from scipy import stats
import numpy as np

# ============ 测试数据 ============
group1 = np.array([23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3, 22.5, 25.8])
group2 = np.array([20.3, 19.8, 21.2, 18.9, 20.6, 19.4, 21.8, 20.1, 19.2, 20.9])

# ============ Step 1: 正态性检验 ============
_, p_norm1 = stats.shapiro(group1)
_, p_norm2 = stats.shapiro(group2)
print(f"Shapiro-Wilk: group1 p={p_norm1:.4f}, group2 p={p_norm2:.4f}")
normal = p_norm1 > 0.05 and p_norm2 > 0.05

# ============ Step 2: 方差齐性检验 ============
_, p_levene = stats.levene(group1, group2)
print(f"Levene: p={p_levene:.4f}")
equal_var = p_levene > 0.05

# ============ Step 3: t 检验 ============
if normal:
    t_stat, p_val = stats.ttest_ind(group1, group2, equal_var=equal_var)
    test_name = "Welch t" if not equal_var else "Student t"
    print(f"\n{test_name}检验: t = {t_stat:.4f}, p = {p_val:.4f}")
else:
    u_stat, p_val = stats.mannwhitneyu(group1, group2, alternative='two-sided')
    print(f"\nMann-Whitney U: U = {u_stat:.4f}, p = {p_val:.4f}")

# ============ Step 4: 效应量 ============
sd_pooled = np.sqrt(((len(group1)-1)*np.var(group1,ddof=1) +
                      (len(group2)-1)*np.var(group2,ddof=1)) /
                     (len(group1)+len(group2)-2))
cohens_d = (np.mean(group1) - np.mean(group2)) / sd_pooled
print(f"Cohen's d = {cohens_d:.4f}")

# ============ Step 5: 描述统计 ============
for i, g in enumerate([group1, group2], 1):
    print(f"Group{i}: M={np.mean(g):.2f}, SD={np.std(g,ddof=1):.2f}, n={len(g)}")
