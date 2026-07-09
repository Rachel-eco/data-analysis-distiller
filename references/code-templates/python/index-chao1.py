"""
Chao1 丰富度估计量 — 完整可执行模板
公式: S_chao1 = S_obs + f1² / (2 * f2)
其中 S_obs = 观测到的物种数
      f1 = 仅出现1次的物种数 (单例, singletons)
      f2 = 仅出现2次的物种数 (双例, doubletons)
Chao1 基于稀少物种信息估计未观测物种数, 是物种丰富度的下界估计
当 f2 = 0 时使用修正公式: S_chao1 = S_obs + f1(f1-1) / 2(f2+1)
包含：计算 + 置信区间 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 模拟三个群落的物种-个体计数表
# 用频度计数表示: 每个物种的个体数
communities = {
    "群落A (多稀有种)": {
        "Sp1": 50, "Sp2": 35, "Sp3": 28, "Sp4": 22,
        "Sp5": 15, "Sp6": 10, "Sp7": 8, "Sp8": 5,
        "Sp9": 3, "Sp10": 2, "Sp11": 1, "Sp12": 1, "Sp13": 1,
    },
    "群落B (中等稀有种)": {
        "Sp1": 60, "Sp2": 40, "Sp3": 30, "Sp4": 25,
        "Sp5": 18, "Sp6": 12, "Sp7": 8, "Sp8": 4,
        "Sp9": 2, "Sp10": 1,
    },
    "群落C (少稀有种)": {
        "Sp1": 55, "Sp2": 45, "Sp3": 40, "Sp4": 35,
        "Sp5": 30, "Sp6": 25, "Sp7": 20, "Sp8": 15,
        "Sp9": 10, "Sp10": 8,
    },
}

# ============ Chao1 估计量计算 ============
def chao1_estimator(abundances):
    """
    计算 Chao1 丰富度估计量
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        S_chao1: Chao1 估计的物种总数
        S_obs: 观测到的物种数
        f1: 单例数 (仅出现1次的物种数)
        f2: 双例数 (仅出现2次的物种数)
        S_est_hidden: 估计的未观测物种数
        var_chao1: Chao1 方差估计 (用于置信区间)
    """
    abundances = np.asarray(abundances, dtype=int)
    abundances = abundances[abundances > 0]
    S_obs = len(abundances)
    f1 = np.sum(abundances == 1)              # 单例数
    f2 = np.sum(abundances == 2)              # 双例数

    if f1 > 0:
        if f2 > 0:
            # 标准公式
            S_hidden = f1 ** 2 / (2 * f2)
            S_chao1 = S_obs + S_hidden
            # 方差估计 (Chao 1987)
            var_chao1 = (f2 * (0.25 * (f1 / f2) ** 4
                                + (f1 / f2) ** 3
                                + 0.5 * (f1 / f2) ** 2))
        else:
            # 修正公式 (f2 = 0)
            S_hidden = f1 * (f1 - 1) / (2 * (f2 + 1))
            S_chao1 = S_obs + S_hidden
            var_chao1 = f1 * (f1 - 1) / 2 + f1 * (2 * f1 - 1) ** 2 / 4 - f1 ** 4 / (4 * S_chao1)
    else:
        # f1 = 0: 所有物种至少出现2次, 估计无遗漏
        S_hidden = 0.0
        S_chao1 = S_obs
        var_chao1 = 0.0

    return S_chao1, S_obs, f1, f2, S_hidden, var_chao1

def chao1_ci(S_chao1, var_chao1, conf=0.95):
    """
    计算 Chao1 的近似置信区间
    
    使用对数变换确保下界 >= S_obs
    """
    if var_chao1 <= 0:
        return S_chao1, S_chao1
    z = 1.96 if conf == 00.95 else 1.645  # 95% CI
    # 对数变换方法
    R = S_chao1 - (S_chao1 - int(S_chao1))  # 估计的隐藏物种数
    if S_chao1 > 0 and var_chao1 > 0:
        C = np.exp(z * np.sqrt(np.log(1 + var_chao1 / (S_chao1 - int(S_chao1) + 1e-10) ** 2)))
        S_obs_part = int(S_chao1) - (S_chao1 - int(S_chao1))
        lower = S_obs_part + (S_chao1 - S_obs_part) / C
        upper = S_obs_part + (S_chao1 - S_obs_part) * C
    else:
        lower = upper = S_chao1
    return max(lower, int(S_chao1) - (S_chao1 - int(S_chao1))), upper

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Chao1 丰富度估计量分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    N = abundances.sum()

    S_chao1, S_obs, f1, f2, S_hidden, var_chao1 = chao1_estimator(abundances)

    # 置信区间
    ci_lo, ci_hi = chao1_ci(S_chao1, var_chao1)

    # 采样 completeness
    completeness = S_obs / S_chao1 * 100 if S_chao1 > 0 else 100

    results[name] = {
        "S_chao1": S_chao1, "S_obs": S_obs, "f1": f1, "f2": f2,
        "S_hidden": S_hidden, "completeness": completeness,
        "ci_lo": ci_lo, "ci_hi": ci_hi,
        "species": species_names, "abundances": abundances, "N": N,
    }

    print(f"\n【{name}】")
    print(f"  总个体数 N = {N}, 观测物种数 S_obs = {S_obs}")
    print(f"  单例数 f1 = {f1}, 双例数 f2 = {f2}")
    print(f"  估计隐藏物种数 = {S_hidden:.2f}")
    print(f"  S_chao1 = S_obs + f1²/(2*f2) = {S_obs} + {f1}²/(2×{f2}) = {S_chao1:.2f}")
    print(f"  95% CI: [{ci_lo:.2f}, {ci_hi:.2f}]")
    print(f"  采样完整度 = {completeness:.1f}%")

    # 解读
    if completeness > 95:
        level = "采样充分 — 几乎所有物种已被捕获"
    elif completeness > 80:
        level = "采样较充分 — 可能有少量物种未被发现"
    elif completeness > 60:
        level = "采样中等 — 估计仍有较多物种未被发现"
    else:
        level = "采样不足 — 大量物种可能未被发现, 估计不确定性高"
    print(f"  解读: {level}")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Chao1 丰富度估计量 — 群落比较", fontsize=14, fontweight="bold")

# 左图: S_obs vs S_chao1 对比
names = list(results.keys())
s_obs_vals = [results[n]["S_obs"] for n in names]
s_chao_vals = [results[n]["S_chao1"] for n in names]
ci_lo_vals = [results[n]["ci_lo"] for n in names]
ci_hi_vals = [results[n]["ci_hi"] for n in names]

ax1 = axes[0]
x = np.arange(len(names))
w = 0.35
bars1 = ax1.bar(x - w/2, s_obs_vals, w, label="S_obs (观测)", color="#3498db", edgecolor="white")
bars2 = ax1.bar(x + w/2, s_chao_vals, w, label="S_chao1 (估计)", color="#e67e22", edgecolor="white")
# 误差棒表示 95% CI
for i, (lo, hi, s_c) in enumerate(zip(ci_lo_vals, ci_hi_vals, s_chao_vals)):
    yerr = [[s_c - lo], [hi - s_c]]
    ax1.errorbar(x[i] + w/2, s_c, yerr=yerr, fmt="none", ecolor="black", capsize=4, linewidth=1.2)
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9)
ax1.set_ylabel("物种数")
ax1.legend(fontsize=9)
ax1.set_title("观测物种数 vs Chao1 估计值 (误差棒=95% CI)")

# 右图: 采样完整度
ax2 = axes[1]
comp_vals = [results[n]["completeness"] for n in names]
colors = ["#2ecc71" if c > 80 else "#f39c12" if c > 60 else "#e74c3c" for c in comp_vals]
bars = ax2.bar(names, comp_vals, color=colors, edgecolor="white", linewidth=1)
ax2.axhline(y=80, color="gray", linestyle="--", linewidth=1, alpha=0.7)
ax2.text(len(names) - 0.5, 81, "80% 基线", fontsize=8, color="gray", ha="right")
ax2.set_ylabel("采样完整度 (%)")
ax2.set_ylim(0, 105)
ax2.set_title("采样完整度 (S_obs / S_chao1 × 100%)")
for bar, val in zip(bars, comp_vals):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
             f"{val:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("chao1_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: chao1_result.png")
