"""
Shannon-Wiener 多样性指数 — 完整可执行模板
公式: H' = -Σ(pi * ln(pi))
其中 pi = ni / N 为第 i 物种的相对丰度
H' 越大表示群落多样性越高；H' = 0 表示仅有一个物种
包含：计算 + 多群落比较 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 三个群落的物种丰度数据（物种名: 个体数）
communities = {
    "群落A (高多样性)": {
        "Quercus": 45, "Acer": 38, "Betula": 32, "Fagus": 28,
        "Pinus": 25, "Tsuga": 22, "Fraxinus": 18, "Ulmus": 15,
        "Carya": 12, "Juglans": 10,
    },
    "群落B (中等多样性)": {
        "Quercus": 80, "Acer": 45, "Betula": 30, "Fagus": 20,
        "Pinus": 15, "Tsuga": 10,
    },
    "群落C (低多样性)": {
        "Quercus": 180, "Acer": 15, "Betula": 5,
    },
}

# ============ Shannon-Wiener 指数计算 ============
def shannon_wiener(abundances):
    """
    计算 Shannon-Wiener 多样性指数 H'
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        H_prime: Shannon-Wiener 指数值
        pi: 各物种相对丰度数组
    """
    abundances = np.asarray(abundances, dtype=float)
    N = abundances.sum()
    pi = abundances / N                       # 相对丰度
    pi = pi[pi > 0]                           # 排除零值避免 log(0)
    H_prime = -np.sum(pi * np.log(pi))        # H' = -Σ(pi * ln(pi))
    return H_prime, pi

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Shannon-Wiener 多样性指数分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    S = len(species_names)                    # 物种数
    N = abundances.sum()                      # 总个体数
    H_prime, pi = shannon_wiener(abundances)
    H_max = np.log(S)                         # 最大可能 Shannon 值
    evenness = H_prime / H_max if H_max > 0 else 0  # Pielou 均匀度

    results[name] = {
        "H_prime": H_prime, "S": S, "N": N,
        "evenness": evenness, "pi": pi, "species": species_names,
    }

    print(f"\n【{name}】")
    print(f"  物种数 S = {S}, 总个体数 N = {N:.0f}")
    print(f"  H' = {H_prime:.4f}")
    print(f"  H_max = ln(S) = {H_max:.4f}")
    print(f"  均匀度 J = H'/ln(S) = {evenness:.4f}")

    # 解读
    if H_prime < 1.0:
        level = "低多样性 — 群落由少数优势种主导"
    elif H_prime < 2.0:
        level = "中等多样性 — 中等程度的物种分布"
    elif H_prime < 3.0:
        level = "较高多样性 — 物种分布较均匀"
    else:
        level = "高多样性 — 物种丰富且分布均匀"
    print(f"  解读: {level}")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Shannon-Wiener 多样性指数 — 群落比较", fontsize=14, fontweight="bold")

for ax, (name, r) in zip(axes, results.items()):
    # 绘制物种相对丰度柱状图
    colors = plt.cm.Set2(np.linspace(0, 1, len(r["species"])))
    bars = ax.bar(r["species"], r["pi"], color=colors, edgecolor="white", linewidth=0.8)
    ax.set_title(f"{name}\nH' = {r['H_prime']:.3f}, J = {r['evenness']:.3f}",
                 fontsize=10)
    ax.set_ylabel("相对丰度 (pi)")
    ax.set_ylim(0, max(r["pi"]) * 1.15)
    # 在柱顶标注百分比
    for bar, p in zip(bars, r["pi"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.005,
                f"{p:.1%}", ha="center", va="bottom", fontsize=7)
    ax.tick_params(axis="x", rotation=45, labelsize=7)

plt.tight_layout()
plt.savefig("shannon_wiener_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: shannon_wiener_result.png")
