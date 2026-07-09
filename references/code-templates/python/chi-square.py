"""
卡方独立性检验 — 完整可执行模板
包含：期望频数检查 + 主分析 + 效应量
"""
from scipy import stats
import numpy as np

# ============ 测试数据（2×3 列联表） ============
observed = np.array([
    [30, 20, 10],  # 行1
    [15, 25, 30],  # 行2
])

# ============ Step 1: 卡方检验 ============
chi2, p_val, dof, expected = stats.chi2_contingency(observed, correction=False)
print(f"χ² = {chi2:.4f}, df = {dof}, p = {p_val:.4f}")
print(f"\n期望频数:\n{expected}")

# ============ Step 2: 期望频数检查 ============
if np.any(expected < 5):
    print("⚠ 存在期望频数 < 5，考虑合并类别或使用 Fisher 精确检验")
    if observed.shape == (2, 2):
        _, p_fisher = stats.fisher_exact(observed)
        print(f"Fisher exact p = {p_fisher:.4f}")

# ============ Step 3: 效应量 (Cramér's V) ============
n = observed.sum()
k = min(observed.shape) - 1
cramers_v = np.sqrt(chi2 / (n * k))
print(f"\nCramér's V = {cramers_v:.4f}")

# ============ Step 4: 标准化残差 ============
std_residuals = (observed - expected) / np.sqrt(expected)
print(f"\n标准化残差:\n{np.round(std_residuals, 2)}")
