"""
Margalef 丰富度指数 — 完整可执行模板
公式: D_Mg = (S - 1) / ln(N)
其中 S = 物种数, N = 总个体数
D_Mg 反映物种丰富度与总丰度的关系, 对样本量部分校正
值越大表示物种越丰富; 适用于比较不同样本量的群落
包含：计算 + 多群落比较 + 与原始物种数对比 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 四个不同规模群落的物种丰度数据
communities = {
    "热带雨林": {
        "Dipterocarpus": 35, "Shorea": 30, "Hopea": 25, "Vatica": 22,
        "Anisoptera": 18, "Parashorea": 15, "Dryobalanops": 12, "Neobalanocarpus": 10,
        "Dipterocarpus2": 8, "Shorea2": 6, "Hopea2": 5, "Vatica2": 4,
        "Anisoptera2": 3, "Parashorea2": 2, "Dryobalanops2": 2,
    },
    "温带森林": {
        "Quercus": 60, "Acer": 45, "Betula": 35, "Fagus": 28,
        "Pinus": 20, "Tsuga": 15, "Fraxinus": 10, "Ulmus": 8,
    },
    "草原": {
        "Festuca": 80, "Bromus": 55, "Stipa": 40, "Poa": 30,
        "Carex": 20, "Agropyron": 12, "Lolium": 8, "Elymus": 5,
        "Koeleria": 3,
    },
    "荒漠": {
        "Larrea": 120, "Ambrosia": 25, "Atriplex": 10, "Hilaria": 5,
    },
}

# ============ Margalef 指数计算 ============
def margalef_index(abundances):
    """
    计算 Margalef 丰富度指数
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        D_Mg: Margalef 指数值
        S: 物种数
        N: 总个体数
    """
    abundances = np.asarray(abundances, dtype=float)
    S = len(abundances)                       # 物种数 (非零项)
    N = abundances.sum()                      # 总个体数
    if N <= 1:
        return 0.0, S, N
    D_Mg = (S - 1) / np.log(N)               # D_Mg = (S-1) / ln(N)
    return D_Mg, S, N

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Margalef 丰富度指数分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    D_Mg, S, N = margalef_index(abundances)

    results[name] = {
        "D_Mg": D_Mg, "S": S, "N": N,
        "species": species_names, "abundances": abundances,
    }

    print(f"\n【{name}】")
    print(f"  物种数 S = {S}, 总个体数 N = {N:.0f}")
    print(f"  D_Mg = (S-1) / ln(N) = ({S}-1) / ln({N:.0f}) = {D_Mg:.4f}")

    # 解读
    if D_Mg < 2.0:
        level = "低丰富度 — 物种贫乏"
    elif D_Mg < 3.5:
        level = "中等丰富度 — 物种数适中"
    elif D_Mg < 5.0:
        level = "较高丰富度 — 物种较丰富"
    else:
        level = "高丰富度 — 物种非常丰富"
    print(f"  解读: {level}")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Margalef 丰富度指数 — 群落比较", fontsize=14, fontweight="bold")

# 左图: Margalef 指数对比
names = list(results.keys())
dmg_vals = [results[n]["D_Mg"] for n in names]
s_vals = [results[n]["S"] for n in names]

ax1 = axes[0]
colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(names)))
bars = ax1.bar(names, dmg_vals, color=colors, edgecolor="white", linewidth=1)
ax1.set_ylabel("D_Mg")
ax1.set_title("Margalef 丰富度指数")
for bar, val, s in zip(bars, dmg_vals, s_vals):
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05,
             f"D_Mg={val:.2f}\n(S={s})", ha="center", va="bottom", fontsize=8)

# 右图: 物种丰度分布 (堆叠柱状图)
ax2 = axes[1]
x_pos = np.arange(len(names))
for i, (name, r) in enumerate(results.items()):
    sorted_ab = np.sort(r["abundances"])[::-1]
    cumulative = np.cumsum(sorted_ab) / r["N"]
    ax2.plot(np.arange(1, len(sorted_ab) + 1), cumulative,
             "o-", label=name, markersize=5, linewidth=1.5)
ax2.set_xlabel("物种排名")
ax2.set_ylabel("累积相对丰度")
ax2.set_title("物种累积丰度曲线 (Whittaker)")
ax2.legend(fontsize=8)
ax2.set_xlim(1, max(s_vals))

plt.tight_layout()
plt.savefig("margalef_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: margalef_result.png")
