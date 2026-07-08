# 快速入门指南 | Quick Start Guide

5 分钟上手 Data Analysis Distiller，开始蒸馏论文或选择分析方法。

---

## 📖 两种使用模式

### 模式一：蒸馏论文（Phase 1）

从论文中提取数据分析方法，生成标准化方法卡片入库。

**触发词**：`蒸馏论文`、`提取方法`、`distill`、`入料`

**输入格式**：
- 论文 PDF 文件
- 论文网页 URL
- 论文摘要/方法部分文本

**示例**：

```
蒸馏这篇论文中使用的统计方法：

"我们在4个海拔梯度（1800、2200、2600、3000 m）设置了样地，
使用单因素ANOVA比较土壤有机碳含量，用Pearson相关分析碳氮关联，
对非正态的物种丰富度数据用Kruskal-Wallis检验。"
```

**输出**：蒸馏报告，包含识别的方法列表、验证结果、入库状态。

### 模式二：选择分析方法（Phase 2）

描述你的数据分析需求，获得方法推荐和执行指导。

**触发词**：`选方法`、`怎么做分析`、`which test`、`帮我选分析方法`

**示例**：

```
我的数据：
- 因变量：植物生物量（连续）
- 自变量：施肥处理（4个水平：对照、低氮、中氮、高氮）
- 每组12个重复
- 数据近似正态分布

该用什么统计方法？
```

**输出**：推荐方法 + 适用理由 + 前置检验 + 执行步骤 + 代码模板。

---

## 🌳 决策树速查

不知道用什么方法？按以下问题逐步确认：

### Step 1：因变量是什么类型？

| 因变量类型 | 进入分支 | 常见方法 |
|-----------|---------|---------|
| 连续（身高、重量、浓度...） | [连续变量分支] | t检验、ANOVA、回归 |
| 二分类（有/无、生/死...） | [二分类分支] | 逻辑回归、卡方检验 |
| 多分类（物种A/B/C...） | [多分类分支] | 多项逻辑回归 |
| 等级（轻/中/重...） | [等级变量分支] | 非参数检验 |
| 计数（个体数、频次...） | [计数变量分支] | 泊松/负二项回归 |
| 生存时间 | [生存分析分支] | Cox回归 |

### Step 2：连续变量 → 自变量是什么？

| 自变量 | 组数 | 正态? | → 推荐方法 |
|--------|------|-------|-----------|
| 分类 | 2组 | 是 | 独立样本 t 检验 |
| 分类 | 2组 | 否 | Mann-Whitney U 检验 |
| 分类 | 3+组 | 是 | 单因素 ANOVA |
| 分类 | 3+组 | 否 | Kruskal-Wallis 检验 |
| 连续 | — | 是 | 简单线性回归 / Pearson 相关 |
| 多个 | — | 是 | 多元线性回归 |
| 重复测量 | — | 是 | 重复测量 ANOVA |

> 📖 完整决策树见 [`references/decision-tree.md`](../references/decision-tree.md)

---

## 💻 使用代码模板

### Python

```bash
# 安装依赖
pip install -r requirements.txt
```

```python
# 示例：独立样本 t 检验
# 文件：references/code-templates/python/t-test.py
from scipy import stats
import numpy as np

group1 = np.array([23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3, 22.5, 25.8])
group2 = np.array([20.3, 19.8, 21.2, 18.9, 20.6, 19.4, 21.8, 20.1, 19.2, 20.9])

# 前置检验
_, p_norm1 = stats.shapiro(group1)
_, p_norm2 = stats.shapiro(group2)
_, p_levene = stats.levene(group1, group2)
print(f"正态性: p1={p_norm1:.4f}, p2={p_norm2:.4f}")
print(f"方差齐性: p={p_levene:.4f}")

# t 检验
t_stat, p_val = stats.ttest_ind(group1, group2)
print(f"t = {t_stat:.4f}, p = {p_val:.4f}")

# Cohen's d
sd_pooled = np.sqrt(((len(group1)-1)*np.var(group1,ddof=1) +
                      (len(group2)-1)*np.var(group2,ddof=1)) /
                     (len(group1)+len(group2)-2))
d = (np.mean(group1) - np.mean(group2)) / sd_pooled
print(f"Cohen's d = {d:.4f}")
```

### R

```r
# 示例：独立样本 t 检验
# 文件：references/code-templates/r/t-test.R
df <- data.frame(
  value = c(23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3, 22.5, 25.8,
            20.3, 19.8, 21.2, 18.9, 20.6, 19.4, 21.8, 20.1, 19.2, 20.9),
  group = rep(c("A", "B"), each = 10)
)

# 前置检验
by(df$value, df$group, \(x) shapiro.test(x))
car::leveneTest(value ~ group, data = df)

# t 检验
result <- t.test(value ~ group, data = df, var.equal = TRUE)
print(result)

# 效应量
effectsize::cohens_d(value ~ group, data = df)
```

---

## 📚 可用代码模板一览

| 方法 | Python | R |
|------|--------|---|
| 独立样本 t 检验 | [`t-test.py`](../references/code-templates/python/t-test.py) | [`t-test.R`](../references/code-templates/r/t-test.R) |
| 单因素 ANOVA | [`anova.py`](../references/code-templates/python/anova.py) | [`anova.R`](../references/code-templates/r/anova.R) |
| Pearson 相关 | [`correlation.py`](../references/code-templates/python/correlation.py) | [`correlation.R`](../references/code-templates/r/correlation.R) |
| 简单线性回归 | [`linear-regression.py`](../references/code-templates/python/linear-regression.py) | [`linear-regression.R`](../references/code-templates/r/linear-regression.R) |
| 多元线性回归 | [`multiple-regression.py`](../references/code-templates/python/multiple-regression.py) | [`multiple-regression.R`](../references/code-templates/r/multiple-regression.R) |
| 逻辑回归 | [`logistic-regression.py`](../references/code-templates/python/logistic-regression.py) | [`logistic-regression.R`](../references/code-templates/r/logistic-regression.R) |
| 卡方检验 | [`chi-square.py`](../references/code-templates/python/chi-square.py) | [`chi-square.R`](../references/code-templates/r/chi-square.R) |
| Mann-Whitney U | [`mann-whitney.py`](../references/code-templates/python/mann-whitney.py) | [`mann-whitney.R`](../references/code-templates/r/mann-whitney.R) |
| Kruskal-Wallis | [`kruskal-wallis.py`](../references/code-templates/python/kruskal-wallis.py) | [`kruskal-wallis.R`](../references/code-templates/r/kruskal-wallis.R) |
| 重复测量 ANOVA | [`repeated-measures-anova.py`](../references/code-templates/python/repeated-measures-anova.py) | [`repeated-measures-anova.R`](../references/code-templates/r/repeated-measures-anova.R) |

---

## 🔧 常见问题

### Q: 代码模板运行报错？

确保已安装所需依赖：
```bash
pip install -r requirements.txt  # Python
install.packages(c("car", "effectsize", "emmeans"))  # R
```

### Q: 如何添加新方法？

详见 [`CONTRIBUTING.md`](../CONTRIBUTING.md)

### Q: 方法卡片中的信息有误？

请提交 [Issue](../../issues/new)，标签选择 `bug`，说明具体问题和正确信息。

### Q: 我的方法不在知识库中？

提交 [Issue](../../issues/new)，标签选择 `enhancement`，或按 [`CONTRIBUTING.md`](../CONTRIBUTING.md) 自行贡献。
