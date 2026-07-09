"""
Berger-Parker 优势度指数 — 完整可执行模板
公式: d = N_max / N
其中 N_max = 最丰富物种的个体数, N = 总个体数
d 衡量最优势物种在群落中的垄断程度
d = 1 表示单一物种完全垄断; d = 1/S 表示完全均匀
常用于快速评估群落优势度, 对稀有物种不敏感
包含：计算 + 多群落比较 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 四个优势度不同的群落
communities = {
    "均匀群落": {
        "Sp1": 30, "Sp2": 28, "Sp3": 32, "Sp4": 27,
        "Sp5": 31, "Sp6": 29, "Sp7": 26, "Sp8": 30,
    },
    "中等优势群落": {
        "Sp1": 90, "Sp2": 40, "Sp3": 30, "Sp4": 25,
        "Sp5": 20, "Sp6": 15, "Sp7": 10, "Sp8": 5,
    },
    "强优势群落": {
        "Sp1": 180, "Sp2": 25, "Sp3": 12, "Sp4": 8,
        "Sp5": 5, "Sp6": 3, "Sp7": 2, "Sp8": 1,
    },
    "极端垄断群落": {
        "Sp1": 250, "Sp2": 5, "Sp3": 3, "Sp4": 1,
        "Sp5": 1,
    },
}

# ============ Berger-Parker 指数计算 ============
def berger_parker_index(abundances):
    """
    计算 Berger-Parker 优势度指数 d = N_max / N
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        d: Berger-Parker 指数值 [1/S, 1]
        N_max: 最优势物种的个体数
        dominant_idx: 最优势物种的索引
        S: 物种数
        N: 总个体数
    """
    abundances = np.asarray(abundances, dtype=float)
    S = len(abundances)
    N = abundances.sum()
    N_max = abundances.max()
    dominant_idx = np.argmax(abundances)
    d = N_max / N if N > 0 else 0.0
    return d, N_max, dominant_idx, S, N

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Berger-Parker 优势度指数分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    d, N_max, dom_idx, S, N = berger_parker_index(abundances)
    pi = abundances / N
    d_min = 1.0 / S                           # 完全均匀时的最小值

    results[name] = {
        "d": d, "N_max": N_max, "dom_idx": dom_idx,
        "S": S, "N": N, "d_min": d_min,
        "pi": pi, "species": species_names, "abundances": abundances,
    }

    print(f"\n【{name}】")
    print(f"  物种数 S = {S}, 总个体数 N = {N:.0f}")
    print(f"  最优势种: {species_names[dom_idx]} (N_max = {N_max:.0f})")
    print(f"  d = N_max / N = {N_max:.0f} / {N:.0f} = {d:.4f}")
    print(f"  d_min = 1/S = {d_min:.4f} (完全均匀时的值)")
    print(f"  d 范围: [{d_min:.4f}, 1.0000]")

    # 解读
    if d > 0.8:
        level = "极端优势 — 单一物种高度垄断群落"
    elif d > 0.5:
        level = "强优势 — 最优势种占半数以上"
    elif d > 0.3:
        level = "中等优势 — 最优势种有明显优势但不垄断"
    elif d > 0.15:
        level = "弱优势 — 物种分布较均匀"
    else:
        level = "均匀分布 — 无明显优势种"
    print(f"  解读: {level}")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Berger-Parker 优势度指数 — 群落比较", fontsize=14, fontweight="bold")

# 左图: Berger-Parker 指数对比
names = list(results.keys())
d_vals = [results[n]["d"] for n in names]
dmin_vals = [results[n]["d_min"] for n in names]

ax1 = axes[0]
x = np.arange(len(names))
bars = ax1.bar(x, d_vals, color="#e74c3c", edgecolor="white", linewidth=1, alpha=0.85)
# 标记 d_min 基线
for i, (d, d_min) in enumerate(zip(d_vals, dmin_vals)):
    ax1.plot([i - 0.4, i + 0.4], [d_min, d_min], "k--", linewidth=1, alpha=0.5)
    ax1.text(i, d_min - 0.02, f"d_min={d_min:.2f}", ha="center", fontsize=7, color="gray")
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9, rotation=10)
ax1.set_ylabel("d (Berger-Parker)")
ax1.set_ylim(0, 1.05)
ax1.set_title("Berger-Parker 优势度指数 (虚线=完全均匀基线)")
for bar, val in zip(bars, d_vals):
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
             f"{val:.3f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

# 右图: 各群落物种丰度柱状图, 优势种高亮
ax2 = axes[1]
colors_base = plt.cm.Set2(np.linspace(0, 1, 8))
for i, (name, r) in enumerate(results.items()):
    offset = i * 0.2
    for j, (sp, ab, p) in enumerate(zip(r["species"], r["abundances"], r["pi"])):
        color = "#e74c3c" if j == r["dom_idx"] else colors_base[j % 8]
        alpha = 1.0 if j == r["dom_idx"] else 0.6
        ax2.bar(j + offset, p, 0.18, color=color, edgecolor="white", linewidth=0.5, alpha=alpha)
ax2.set_xticks(np.arange(8) + 0.3)
ax2.set_xticklabels([f"Sp{i+1}" for i in range(8)], fontsize=8)
ax2.set_ylabel("相对丰度 (pi)")
ax2.set_title("物种相对丰度 (红色=最优势种)")
# 图例
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor="#e74c3c", label="最优势种"),
                   Patch(facecolor=colors_base[0], alpha=0.6, label="其他物种")]
ax2.legend(handles=legend_elements, fontsize=8)

plt.tight_layout()
plt.savefig("berger_parker_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: berger_parker_result.png")
