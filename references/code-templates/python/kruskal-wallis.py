"""
Kruskal-Wallis 检验 — 完整可执行模板
包含：前置检验 + 主分析 + 效应量 + 事后比较
"""
from scipy import stats
import numpy as np
import pandas as pd

# ============ 测试数据 ============
df = pd.DataFrame({
    'value': [23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3,
              18.3, 19.8, 17.2, 20.1, 18.6, 19.4, 17.8, 20.5,
              15.2, 14.8, 16.3, 13.9, 15.6, 14.2, 16.1, 13.5],
    'group': ['A']*8 + ['B']*8 + ['C']*8
})

# ============ Step 1: 正态性检验（确认是否需要非参数方法）============
for g in df['group'].unique():
    data = df[df['group'] == g]['value']
    _, p = stats.shapiro(data)
    print(f"Shapiro-Wilk ({g}): p = {p:.4f}")
    if p < 0.05:
        print(f"  ⚠ 组 {g} 不满足正态性，推荐非参数方法")

# ============ Step 2: Kruskal-Wallis 检验 ============
groups = [df[df['group'] == g]['value'].values for g in df['group'].unique()]
h_stat, p_val = stats.kruskal(*groups)
print(f"\nKruskal-Wallis 检验: H = {h_stat:.4f}, p = {p_val:.4f}")

# ============ Step 3: 效应量 ============
k = len(groups)  # 组数
N = sum(len(g) for g in groups)  # 总样本量
eta_sq = (h_stat - k + 1) / (N - k)
print(f"η² = {eta_sq:.4f}")
print(f"效应量解释: <0.01(小), 0.01-0.06(中), >0.06(大)")

# ============ Step 4: 事后比较 (Dunn 检验) ============
if p_val < 0.05:
    print("\n--- 事后多重比较 (Dunn 检验, Bonferroni 校正) ---")
    try:
        import scikit_posthocs as sp
        dunn_result = sp.posthoc_dunn(df, val_col='value', group_col='group', p_adjust='bonferroni')
        print(dunn_result)
    except ImportError:
        print("请安装 scikit-posthocs: pip install scikit-posthocs")
        # 手动成对比较（无校正）
        group_names = df['group'].unique()
        for i in range(len(group_names)):
            for j in range(i+1, len(group_names)):
                _, p_pair = stats.mannwhitneyu(
                    df[df['group'] == group_names[i]]['value'],
                    df[df['group'] == group_names[j]]['value'],
                    alternative='two-sided'
                )
                n_comparisons = k * (k - 1) / 2
                p_adj = min(p_pair * n_comparisons, 1.0)
                print(f"  {group_names[i]} vs {group_names[j]}: p_raw={p_pair:.4f}, p_adj={p_adj:.4f}")

# ============ Step 5: 描述统计 ============
print("\n--- 各组描述统计 ---")
for g in df['group'].unique():
    data = df[df['group'] == g]['value']
    print(f"组 {g}: Median={np.median(data):.2f}, IQR=[{np.percentile(data,25):.2f}, {np.percentile(data,75):.2f}], n={len(data)}")
