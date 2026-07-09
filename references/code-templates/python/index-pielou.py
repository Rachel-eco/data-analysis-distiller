"""
Pielou 均匀度指数 — 完整可执行模板
公式: J = H' / ln(S)
其中 H' = Shannon-Wiener 指数, S = 物种数
J 衡量物种丰度分布的均匀程度
J = 1 表示完全均匀 (所有物种丰度相等)
J → 0 表示极不均匀 (单一物种主导)
包含：计算 + Shannon-Wiener 联合计算 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 四个均匀度不同的群落
communities = {
    "完全均匀群落": {
        "Sp1": 25, "Sp2": 25, "Sp3": 25, "Sp4": 25,
        "Sp5": 25, "Sp6": 25, "Sp7": 25, "Sp8": 25,
    },
    "较均匀群落": {
        "Sp1": 30, "Sp2": 28, "Sp3": 25, "Sp4": 22,
        "Sp5": 20, "Sp6": 18, "Sp7": 15, "Sp8": 12,
    },
    "偏斜群落": {
        "Sp1": 100, "Sp2": 40, "Sp3": 25, "Sp4": 15,
        "Sp5": 10, "Sp6": 6, "Sp7": 3, "Sp8": 1,
    },
    "极不均匀群落": {
        "Sp1": 200, "Sp2": 8, "Sp3": 4, "Sp4": 3,
        "Sp5": 2, "Sp6": 1, "Sp7": 1, "Sp8": 1,
    },
}

# ============ Shannon-Wiener + Pielou 计算 ============
def shannon_wiener(abundances):
    """计算 Shannon-Wiener 指数 H'"""
    abundances = np.asarray(abundances, dtype=float)
    N = abundances.sum()
    pi = abundances / N
    pi = pi[pi > 0]
    return -np.sum(pi * np.log(pi))

def pielou_evenness(abundances):
    """
    计算 Pielou 均匀度指数 J = H' / ln(S)
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        J: Pielou 均匀度 (0, 1]
        H_prime: Shannon-Wiener 指数
        H_max: 最大可能 Shannon 值 = ln(S)
        S: 物种数
    """
    abundances = np.asarray(abundances, dtype=float)
    abundances = abundances[abundances > 0]
    S = len(abundances)
    H_prime = shannon_wiener(abundances)
    H_max = np.log(S) if S > 1 else 1.0
    J = H_prime / H_max if H_max > 0 else 0.0
    return J, H_prime, H_max, S

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Pielou 均匀度指数分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    N = abundances.sum()
    J, H_prime, H_max, S = pielou_evenness(abundances)
    pi = abundances / N

    results[name] = {
        "J": J, "H_prime": H_prime, "H_max": H_max, "S": S, "N": N,
        "pi": pi, "species": species_names,
    }

    print(f"\n【{name}】")
    print(f"  物种数 S = {S}, 总个体数 N = {N:.0f}")
    print(f"  H'  = {H_prime:.4f}")
    print(f"  H_max = ln(S) = {H_max:.4f}")
    print(f"  J   = H'/ln(S) = {J:.4f}")

    # 解读
    if J > 0.9:
        level = "高度均匀 — 物种丰度几乎相等"
    elif J > 0.7:
        level = "较均匀 — 物种丰度差异不大"
    elif J > 0.5:
        level = "中等均匀 — 存在明显优势种"
    elif J > 0.3:
        level = "较不均匀 — 优势种突出"
    else:
        level = "极不均匀 — 少数物种高度垄断"
    print(f"  解读: {level}")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Pielou 均匀度指数 — 群落比较", fontsize=14, fontweight="bold")

# 左图: 均匀度指数对比
names = list(results.keys())
j_vals = [results[n]["J"] for n in names]
h_vals = [results[n]["H_prime"] for n in names]
hmax_vals = [results[n]["H_max"] for n in names]

ax1 = axes[0]
x = np.arange(len(names))
w = 0.3
ax1.bar(x - w, h_vals, w, label="H' (Shannon)", color="#3498db", edgecolor="white")
ax1.bar(x, hmax_vals, w, label="H_max = ln(S)", color="#95a5a6", edgecolor="white")
ax1.bar(x + w, j_vals, w, label="J (Pielou)", color="#2ecc71", edgecolor="white")
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9, rotation=15)
ax1.set_ylabel("指数值")
ax1.legend(fontsize=8)
ax1.set_title("Shannon, H_max 与 Pielou 均匀度对比")

# 右图: 各群落物种相对丰度柱状图
ax2 = axes[1]
bar_width = 0.2
colors_list = ["#e74c3c", "#f39c12", "#27ae60", "#8e44ad"]
for i, (name, r) in enumerate(results.items()):
    offset = (i - 1.5) * bar_width
    ax2.bar(np.arange(len(r["species"])) + offset, r["pi"], bar_width,
            label=f"{name} (J={r['J']:.2f})", color=colors_list[i],
            edgecolor="white", linewidth=0.5, alpha=0.85)
ax2.set_xticks(np.arange(8))
ax2.set_xticklabels([f"Sp{i+1}" for i in range(8)], fontsize=8)
ax2.set_ylabel("相对丰度 (pi)")
ax2.set_title("物种相对丰度分布")
ax2.legend(fontsize=7)

plt.tight_layout()
plt.savefig("pielou_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: pielou_result.png")
