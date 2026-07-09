"""
Simpson 多样性指数 — 完整可执行模板
三种常用形式:
  1. Simpson 指数 (概率形式): λ = Σ(pi²)   — 值越大多样性越低
  2. Simpson 多样性指数: 1-λ = 1 - Σ(pi²)  — 值越大多样性越高
  3. Simpson 倒数指数: 1/λ = 1 / Σ(pi²)    — 等效物种数
包含：计算 + 三种形式对比 + 解读 + 可视化
"""
import numpy as np
import matplotlib.pyplot as plt

# ============ 测试数据 ============
# 三个群落的物种丰度数据
communities = {
    "群落A (均匀分布)": {
        "Sp1": 30, "Sp2": 28, "Sp3": 32, "Sp4": 27,
        "Sp5": 31, "Sp6": 29, "Sp7": 26, "Sp8": 30,
    },
    "群落B (中等偏斜)": {
        "Sp1": 80, "Sp2": 40, "Sp3": 25, "Sp4": 20,
        "Sp5": 15, "Sp6": 10, "Sp7": 6, "Sp8": 4,
    },
    "群落C (高度优势)": {
        "Sp1": 200, "Sp2": 12, "Sp3": 5, "Sp4": 3,
        "Sp5": 2, "Sp6": 1, "Sp7": 1, "Sp8": 1,
    },
}

# ============ Simpson 指数计算 ============
def simpson_index(abundances):
    """
    计算 Simpson 指数的三种形式
    
    参数:
        abundances: array-like, 各物种的个体数
    返回:
        lam:    Simpson 指数 λ = Σ(pi²)    (概率形式, 越大越不多样)
        one_minus_lam: 1 - λ               (多样性形式, 越大越多样)
        inv_lam: 1 / λ                     (倒数形式, 等效物种数)
        pi: 各物种相对丰度数组
    """
    abundances = np.asarray(abundances, dtype=float)
    N = abundances.sum()
    pi = abundances / N
    lam = np.sum(pi ** 2)                    # λ = Σ(pi²)
    one_minus_lam = 1.0 - lam                # 1 - λ
    inv_lam = 1.0 / lam if lam > 0 else np.inf  # 1/λ
    return lam, one_minus_lam, inv_lam, pi

# ============ 计算并输出结果 ============
results = {}
print("=" * 60)
print("Simpson 多样性指数分析")
print("=" * 60)

for name, species_data in communities.items():
    species_names = list(species_data.keys())
    abundances = np.array(list(species_data.values()))
    S = len(species_names)
    N = abundances.sum()
    lam, one_minus_lam, inv_lam, pi = simpson_index(abundances)

    results[name] = {
        "lam": lam, "one_minus_lam": one_minus_lam, "inv_lam": inv_lam,
        "S": S, "N": N, "pi": pi, "species": species_names,
    }

    print(f"\n【{name}】")
    print(f"  物种数 S = {S}, 总个体数 N = {N:.0f}")
    print(f"  λ  = Σ(pi²)     = {lam:.4f}  (概率形式, 越大→多样性越低)")
    print(f"  1-λ             = {one_minus_lam:.4f}  (多样性形式, 越大→多样性越高)")
    print(f"  1/λ             = {inv_lam:.4f}  (倒数形式, 等效物种数)")

    # 解读
    if one_minus_lam < 0.3:
        level = "低多样性 — 优势种高度垄断"
    elif one_minus_lam < 0.6:
        level = "中等多样性 — 存在明显优势种"
    elif one_minus_lam < 0.8:
        level = "较高多样性 — 物种分布较均匀"
    else:
        level = "高多样性 — 物种分布非常均匀"
    print(f"  解读: {level}")
    print(f"  等效物种数: {inv_lam:.1f} 种 (即 {inv_lam:.1f} 个等丰度物种可产生同等多样性)")

# ============ 可视化 ============
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Simpson 多样性指数 — 群落比较", fontsize=14, fontweight="bold")

# 左图: 三种形式的柱状对比
names = list(results.keys())
lam_vals = [results[n]["lam"] for n in names]
one_minus_vals = [results[n]["one_minus_lam"] for n in names]
inv_vals = [results[n]["inv_lam"] for n in names]

x = np.arange(len(names))
w = 0.25
ax1 = axes[0]
ax1.bar(x - w, lam_vals, w, label="λ (概率形式)", color="#e74c3c", edgecolor="white")
ax1.bar(x, one_minus_vals, w, label="1-λ (多样性形式)", color="#2ecc71", edgecolor="white")
ax1.bar(x + w, inv_vals, w, label="1/λ (倒数形式)", color="#3498db", edgecolor="white")
ax1.set_xticks(x)
ax1.set_xticklabels(names, fontsize=9)
ax1.set_ylabel("指数值")
ax1.legend(fontsize=8)
ax1.set_title("三种 Simpson 指数形式对比")

# 右图: 物种相对丰度分布
ax2 = axes[1]
for i, (name, r) in enumerate(results.items()):
    offset = i * 0.28
    colors = plt.cm.Set3(np.linspace(0, 1, len(r["species"])))
    for j, (sp, p) in enumerate(zip(r["species"], r["pi"])):
        ax2.bar(j + offset, p, 0.25, color=colors[j], edgecolor="white", linewidth=0.5)
ax2.set_xticks(np.arange(8) + 0.28)
ax2.set_xticklabels([f"Sp{i+1}" for i in range(8)], fontsize=8)
ax2.set_ylabel("相对丰度 (pi)")
ax2.set_title("物种相对丰度分布")
# 添加图例标注
for i, name in enumerate(names):
    ax2.plot([], [], "s", color=plt.cm.tab10(i), label=name)
ax2.legend(fontsize=8)

plt.tight_layout()
plt.savefig("simpson_result.png", dpi=150, bbox_inches="tight")
plt.show()
print("\n图表已保存: simpson_result.png")
