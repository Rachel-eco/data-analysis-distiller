---
method_id: stat-logistic-regression
name_cn: 逻辑回归（二项）
name_en: Binary Logistic Regression
category: [推断统计, 回归分析]
sub_category: 广义线性模型
tags: [分类变量, 二分类, 概率, 发生比, GLM]
added_from: "Quinn & Keough, 2002, Experimental Design and Data Analysis"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 预测二分类因变量（0/1、有/无、成功/失败）
- 评估自变量对事件发生概率的影响
- 典型应用：物种出现/缺失预测、处理成功/失败的影响因子

## 数据要求
| 要求 | 说明 |
|------|------|
| 因变量类型 | 二分类（0/1） |
| 自变量类型 | 连续和/或分类 |
| 样本量 | 每个自变量至少 10-15 个事件和 10-15 个非事件 |
| 独立性 | 观测值相互独立 |
| 无完全分离 | 自变量不能完全预测因变量 |

## 前置检验
1. 检查因变量是否为二分类
2. 检查事件/非事件比例（严重不平衡需特殊处理）
3. 检查自变量间共线性（VIF）
4. 检查完全分离问题

## 执行步骤
1. 数据预处理（分类变量虚拟编码）
2. 拟合逻辑回归模型
3. 检查模型拟合优度（Hosmer-Lemeshow 检验）
4. 报告回归系数、标准误、OR值（发生比）、95%CI、p值
5. 报告模型整体检验（似然比卡方）、伪R²
6. 可视化：ROC曲线、预测概率分布

## 效应量
- OR（Odds Ratio，发生比）= exp(β)
- 伪R²（Nagelkerke / McFadden）
- AUC（ROC曲线下面积）：0.5=随机, 0.7=可接受, 0.8=良好, 0.9=优秀

## 常见误用 ⚠️
- 因变量非二分类时使用（应选多项逻辑回归）
- 严重不平衡数据不做处理
- 混淆 OR 与相对风险(RR)
- 不报告 AUC / 分类准确率
- 忽略模型拟合优度检验

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 多分类因变量 | 多项逻辑回归 |
| 有序因变量 | 有序逻辑回归 |
| 计数因变量 | 泊松回归 / 负二项回归 |
| 分层结构 | 广义线性混合模型(GLMM) |

## 代码模板
### Python (statsmodels)
```python
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import roc_auc_score, roc_curve
import matplotlib.pyplot as plt

X = df[['x1', 'x2', 'x3']]
X = sm.add_constant(X)
y = df['y']  # 0/1 二分类

# 拟合逻辑回归
model = sm.Logit(y, X).fit()
print(model.summary())

# OR 值和 95% CI
params = model.params
conf = model.conf_int()
or_table = pd.DataFrame({
    'OR': np.exp(params),
    'CI_low': np.exp(conf[0]),
    'CI_high': np.exp(conf[1]),
    'p': model.pvalues
})
print(or_table)

# AUC
y_pred = model.predict(X)
auc = roc_auc_score(y, y_pred)
print(f"AUC = {auc:.4f}")

# ROC 曲线
fpr, tpr, _ = roc_curve(y, y_pred)
plt.plot(fpr, tpr, label=f'AUC = {auc:.3f}')
plt.plot([0,1], [0,1], 'k--')
plt.legend(); plt.show()
```

### R
```r
# 逻辑回归
model <- glm(y ~ x1 + x2 + x3, data = df, family = binomial)
summary(model)

# OR 值和 95% CI
exp(cbind(OR = coef(model), confint(model)))

# 模型拟合优度
library(ResourceSelection)
hoslem.test(df$y, fitted(model))

# AUC
library(pROC)
roc(df$y, fitted(model))
```

## 参考文献
1. Quinn & Keough (2002) Experimental Design and Data Analysis for Biologists, Ch.7
2. Hosmer et al. (2013) Applied Logistic Regression, 3rd ed.
3. 验证状态: confirmed
