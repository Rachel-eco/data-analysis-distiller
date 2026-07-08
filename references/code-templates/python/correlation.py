"""
Pearson 相关分析 — 完整可执行模板
包含：前置检验 + 主分析 + 置信区间 + 非参数替代
"""
from scipy import stats
import numpy as np

# ============ 测试数据 ============
np.random.seed(42)
x = np.array([15.2, 18.6, 12.8, 22.1, 16.5, 19.3, 14.7, 20.9, 17.4, 13.6,
              21.3, 16.8, 18.1, 23.5, 15.9])
y = np.array([8.3, 10.5, 6.2, 12.8, 9.1, 11.2, 7.6, 13.1, 9.8, 7.0,
              12.4, 9.3, 10.1, 14.2, 8.7])

# ============ Step 1: 正态性检验 ============
_, p_norm_x = stats.shapiro(x)
_, p_norm_y = stats.shapiro(y)
print(f"Shapiro-Wilk: x p={p_norm_x:.4f}, y p={p_norm_y:.4f}")
normal = p_norm_x > 0.05 and p_norm_y > 0.05

# ============ Step 2: Pearson 相关分析 ============
if normal:
    r, p_val = stats.pearsonr(x, y)
    print(f"\nPearson r = {r:.4f}, p = {p_val:.4f}")
    
    # 95% 置信区间 (Fisher z 变换)
    z = np.arctanh(r)
    se = 1 / np.sqrt(len(x) - 3)
    z_lo, z_hi = z - 1.96 * se, z + 1.96 * se
    r_lo, r_hi = np.tanh(z_lo), np.tanh(z_hi)
    print(f"95% CI: [{r_lo:.4f}, {r_hi:.4f}]")
    
    # 决定系数
    print(f"R² = {r**2:.4f} (解释方差比例)")
else:
    print("数据不满足双变量正态性，使用 Spearman 秩相关")

# ============ Step 3: Spearman 秩相关（非参数替代）============
rho, p_sp = stats.spearmanr(x, y)
print(f"Spearman ρ = {rho:.4f}, p = {p_sp:.4f}")

# ============ Step 4: 效应量解读 ============
print("\n效应量解读:")
print(f"  |r| = {abs(r):.2f}: {'小' if abs(r)<0.1 else '中' if abs(r)<0.3 else '大'}效应")
print(f"  R² = {r**2:.2%} 的变异被解释")
