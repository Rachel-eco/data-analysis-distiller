"""
逻辑回归（二项）— 完整可执行模板
包含：模型拟合 + OR值 + AUC + ROC曲线
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import roc_auc_score, roc_curve

# ============ 测试数据 ============
np.random.seed(42)
n = 100
df = pd.DataFrame({
    'x1': np.random.normal(0, 1, n),
    'x2': np.random.normal(0, 1, n),
})
logit = -1 + 2*df['x1'] + 1.5*df['x2']
prob = 1 / (1 + np.exp(-logit))
df['y'] = np.random.binomial(1, prob)

# ============ Step 1: 拟合逻辑回归 ============
X = sm.add_constant(df[['x1', 'x2']])
model = sm.Logit(df['y'], X).fit(disp=0)
print(model.summary())

# ============ Step 2: OR 值和 95% CI ============
params = model.params
conf = model.conf_int()
print("\nOR 值:")
for name in ['x1', 'x2']:
    or_val = np.exp(params[name])
    ci_lo = np.exp(conf.loc[name, 0])
    ci_hi = np.exp(conf.loc[name, 1])
    p = model.pvalues[name]
    print(f"  {name}: OR={or_val:.3f}, 95%CI=[{ci_lo:.3f}, {ci_hi:.3f}], p={p:.4f}")

# ============ Step 3: AUC ============
y_pred = model.predict(X)
auc = roc_auc_score(df['y'], y_pred)
print(f"\nAUC = {auc:.4f}")
