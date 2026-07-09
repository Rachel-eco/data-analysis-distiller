"""
重复测量方差分析 — 完整可执行模板
包含：球形性检验 + 主分析 + 事后比较 + 混合模型替代
"""
import numpy as np
import pandas as pd

# ============ 测试数据 ============
# 长格式：subject(受试者ID), time(时间点), value(因变量)
np.random.seed(42)
subjects = np.arange(1, 11)  # 10名受试者
times = ['T1', 'T2', 'T3']
records = []
for s in subjects:
    baseline = np.random.normal(50, 5)
    for t_idx, t in enumerate(times):
        value = baseline + t_idx * 3 + np.random.normal(0, 2)
        records.append({'subject': s, 'time': t, 'value': value})
df = pd.DataFrame(records)

print("数据预览:")
print(df.head(12))
print(f"受试者数: {df['subject'].nunique()}, 时间点数: {df['time'].nunique()}")

# ============ Step 1: 重复测量 ANOVA (pingouin) ============
try:
    import pingouin as pg
    
    # 重复测量 ANOVA
    result = pg.rm_anova(data=df, dv='value', within='time', subject='subject')
    print("\n=== 重复测量 ANOVA ===")
    print(result)
    
    # ============ Step 2: 球形性检验 ============
    spher = pg.sphericity(data=df, dv='value', within='time', subject='subject')
    print(f"\n球形性检验: W={spher[0]:.4f}, p={spher[1]:.4f}")
    if spher[1] < 0.05:
        print("⚠ 球形性不满足，ANOVA结果已自动使用 Greenhouse-Geisser 校正")
        print("建议考虑使用线性混合效应模型作为更稳健的替代")
    
    # ============ Step 3: 效应量 ============
    # 偏 eta 方已在 rm_anova 结果中
    
    # ============ Step 4: 事后成对比较 ============
    posthoc = pg.pairwise_ttests(data=df, dv='value', within='time',
                                  subject='subject', padjust='bonferroni')
    print("\n=== 事后比较 (Bonferroni 校正) ===")
    print(posthoc[['A', 'B', 'T', 'p-corr', 'hedges']])
    
except ImportError:
    print("请安装 pingouin: pip install pingouin")
    print("\n--- 备选方案：使用 statsmodels ---")
    import statsmodels.api as sm
    from statsmodels.stats.anova import AnovaRM
    
    # 宽格式转换
    df_wide = df.pivot(index='subject', columns='time', values='value').reset_index()
    
    try:
        rm_result = AnovaRM(data=df, depvar='value', subject='subject', within=['time']).fit()
        print(rm_result)
    except Exception as e:
        print(f"AnovaRM 出错: {e}")
        print("建议使用线性混合效应模型 (lme4 / statsmodels MixedLM)")

# ============ Step 5: 线性混合效应模型替代 ============
print("\n=== 线性混合效应模型 (更灵活的替代) ===")
try:
    import statsmodels.formula.api as smf
    mixed_model = smf.mixedlm("value ~ time", df, groups=df["subject"])
    mixed_result = mixed_model.fit()
    print(mixed_result.summary())
except Exception as e:
    print(f"混合模型拟合: {e}")
    print("R 用户推荐使用 lme4::lmer()")

# ============ Step 6: 描述统计 ============
print("\n=== 各时间点描述统计 ===")
desc = df.groupby('time')['value'].agg(['mean', 'std', 'count'])
print(desc)
