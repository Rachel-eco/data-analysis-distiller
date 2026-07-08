# Data Analysis Distiller 🔬📊

> 从科技论文中蒸馏数据分析方法，构建个人方法知识库；后续数据分析时自动匹配最佳方法，提供逐步执行指导与代码模板（Python + R）。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Methods](https://img.shields.io/badge/方法卡片-10+-blue.svg)](./references/method-cards/_index.md)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB.svg)](./references/code-templates/python/)
[![R](https://img.shields.io/badge/R-4.0+-276DC3.svg)](./references/code-templates/r/)
[![中文](https://img.shields.io/badge/语言-中文-red.svg)](./README.md)

**[English](#english-version) below**

---

## ✨ 核心功能

### Phase 1：蒸馏入料 — 从论文提取方法

```
论文 PDF/URL/文本 → 方法识别 → 知识验证 → 卡片生成 → 入库更新
```

- 🔍 **智能识别**：自动提取论文中使用的统计方法、参数设置和变体
- ✅ **知识验证**：对照权威统计教材（Quinn & Keough, Sokal & Rohlf 等）验证适用条件
- 📝 **卡片生成**：按标准化模板生成方法卡片，含适用场景、数据要求、前置检验、效应量、常见误用
- 📚 **渐进扩充**：知识库从核心方法起步，随论文蒸馏持续增长

### Phase 2：调用执行 — 智能方法推荐与执行指导

```
数据分析需求 → 决策树匹配 → 方案推荐 → 执行指导 → 结果审查
```

- 🌳 **决策树路由**：基于因变量类型、自变量、实验设计、分布假设等6维特征自动匹配
- 📋 **逐步指导**：前置检验 → 主分析 → 效应量 → 事后比较 → 结果报告
- 🐍 **Python + R 双语模板**：每个方法提供完整可执行代码，附带测试数据
- ⚠️ **误用预警**：标注常见误用和替代方案

---

## 📦 已收录方法（10+）

| 方法 | 类别 | 非参数替代 |
|------|------|-----------|
| 独立样本 t 检验 | 均值比较 | Mann-Whitney U |
| 单因素 ANOVA | 均值比较 | Kruskal-Wallis |
| 重复测量 ANOVA | 均值比较 | Friedman 检验 |
| Pearson 相关分析 | 关联分析 | Spearman 相关 |
| 简单线性回归 | 回归分析 | — |
| 多元线性回归 | 回归分析 | 岭回归/LASSO |
| 逻辑回归 | 回归分析 | — |
| 卡方独立性检验 | 分类数据分析 | Fisher 精确检验 |
| Mann-Whitney U 检验 | 非参数 | — |
| Kruskal-Wallis 检验 | 非参数 | — |

> 📖 完整索引见 [`references/method-cards/_index.md`](./references/method-cards/_index.md)

---

## 🚀 快速开始

### 前置条件

- Python 3.8+（运行 Python 代码模板）
- R 4.0+（运行 R 代码模板）

### 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 使用方式

#### 蒸馏论文中的方法

```
蒸馏这篇论文中使用的统计方法：[论文PDF/URL/文本]
```

触发词：`蒸馏论文`、`提取方法`、`distill`

#### 选择分析方法

```
我的因变量是植物生物量（连续），自变量是施肥处理（4个水平），该用什么统计方法？
```

触发词：`选方法`、`怎么做分析`、`which test`、`帮我选分析方法`

#### 直接使用代码模板

```python
# Python 示例：独立样本 t 检验
from scipy import stats
import numpy as np

group1 = np.array([23.1, 25.4, 22.8, 24.6, 26.2])
group2 = np.array([20.3, 19.8, 21.2, 18.9, 20.6])

# 前置检验
_, p_norm1 = stats.shapiro(group1)
_, p_norm2 = stats.shapiro(group2)
_, p_levene = stats.levene(group1, group2)

# t 检验
t_stat, p_val = stats.ttest_ind(group1, group2)
print(f"t = {t_stat:.4f}, p = {p_val:.4f}")
```

> 📖 更多示例见 [`docs/quick-start.md`](./docs/quick-start.md) 和 [`examples/`](./examples/)

---

## 📁 目录结构

```
data-analysis-distiller/
├── README.md                          # 本文件
├── LICENSE                            # MIT 开源协议
├── CHANGELOG.md                       # 版本变更记录
├── CONTRIBUTING.md                    # 贡献指南
├── requirements.txt                   # Python 依赖
├── SKILL.md                           # 技能定义文件
├── examples/
│   └── distillation-example.md        # 蒸馏过程完整示例
├── docs/
│   └── quick-start.md                 # 快速入门指南
└── references/
    ├── distillation-protocol.md       # 蒸馏协议（5步流程）
    ├── method-card-template.md        # 方法卡片模板
    ├── decision-tree.md               # 方法选择决策树（6大分支）
    ├── quality-checklist.md           # 蒸馏质量检查清单（20项）
    ├── method-cards/                  # 📚 方法知识库
    │   ├── _index.md                  #   总索引
    │   ├── _category-map.md           #   分类图谱
    │   ├── stat-t-test.md             #   独立样本t检验
    │   ├── stat-anova.md              #   单因素方差分析
    │   ├── stat-linear-regression.md  #   简单线性回归
    │   ├── stat-chi-square.md         #   卡方独立性检验
    │   ├── stat-mann-whitney.md       #   Mann-Whitney U检验
    │   ├── stat-correlation.md        #   Pearson相关分析
    │   ├── stat-multiple-regression.md   # 多元线性回归
    │   ├── stat-logistic-regression.md   # 逻辑回归
    │   ├── stat-kruskal-wallis.md     #   Kruskal-Wallis检验
    │   └── stat-repeated-measures-anova.md  # 重复测量ANOVA
    └── code-templates/                # 💻 代码模板库
        ├── python/                    #   Python 实现（10个）
        └── r/                         #   R 实现（10个）
```

---

## 🧪 代码模板验证

所有 Python 代码模板已通过可执行性验证：

| 模板 | 结果 |
|------|------|
| t-test.py | ✅ t=8.29, p<0.001, Cohen's d=3.71 |
| anova.py | ✅ F=19.78, p<0.001, η²=0.49 |
| chi-square.py | ✅ χ²=14.87, p<0.001, V=0.34 |
| correlation.py | ✅ r=0.99, p<0.001 |
| mann-whitney.py | ✅ r=0.79 |
| linear-regression.py | ✅ R²=0.93 |
| multiple-regression.py | ✅ R²=0.77 |
| logistic-regression.py | ✅ AUC=0.92 |
| kruskal-wallis.py | ✅ H=20.48, p<0.001, η²=0.88 |
| repeated-measures-anova.py | ✅ F=32.38, p<0.001 |

---

## 🗺️ 方法选择决策树

```
你的数据分析任务
  │
  ├── 因变量 = 连续
  │     ├── 1个分类自变量(2组) → 正态? → t检验 / Mann-Whitney U
  │     ├── 1个分类自变量(3+组) → 正态? → ANOVA / Kruskal-Wallis
  │     ├── 1个连续自变量 → 线性回归 / Pearson相关
  │     ├── 多个自变量 → 多元线性回归
  │     └── 重复测量 → 重复测量ANOVA
  │
  ├── 因变量 = 二分类 → 逻辑回归 / 卡方检验
  ├── 因变量 = 等级 → 非参数方法
  ├── 因变量 = 计数 → 泊松/负二项回归
  └── 因变量 = 生存时间 → Cox回归
```

> 📖 完整决策树见 [`references/decision-tree.md`](./references/decision-tree.md)

---

## 🤝 贡献

欢迎贡献新的方法卡片、代码模板或改进现有内容！详见 [`CONTRIBUTING.md`](./CONTRIBUTING.md)

### 快速贡献流程

1. Fork 本仓库
2. 按 [`method-card-template.md`](./references/method-card-template.md) 创建新方法卡片
3. 附带 Python + R 双语代码模板
4. 通过 [`quality-checklist.md`](./references/quality-checklist.md) 质量检查
5. 提交 Pull Request

---

## 📄 许可

本项目采用 [MIT 许可协议](./LICENSE)。

---

## 🙏 致谢

方法验证参考以下权威教材：

- Quinn & Keough (2002) *Experimental Design and Data Analysis for Biologists*
- Sokal & Rohlf (1995) *Biometry*
- Zuur et al. (2010) *A Beginner's Guide to GLM and GLMM*
- Crawley (2013) *The R Book*
- Legendre & Legendre (2012) *Numerical Ecology*

---

<a id="english-version"></a>

# Data Analysis Distiller 🔬📊

> Distill data analysis methods from scientific papers, build a personal method knowledge base; automatically match the best method for subsequent data analysis, with step-by-step execution guidance and code templates (Python + R).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Methods](https://img.shields.io/badge/Method_Cards-10+-blue.svg)](./references/method-cards/_index.md)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB.svg)](./references/code-templates/python/)
[![R](https://img.shields.io/badge/R-4.0+-276DC3.svg)](./references/code-templates/r/)

---

## ✨ Core Features

### Phase 1: Distillation — Extract methods from papers

```
Paper PDF/URL/Text → Method Identification → Knowledge Verification → Card Generation → Knowledge Base Update
```

- 🔍 **Smart identification**: Automatically extract statistical methods, parameters, and variants from papers
- ✅ **Knowledge verification**: Validate applicability conditions against authoritative textbooks
- 📝 **Card generation**: Generate standardized method cards with applicability, data requirements, assumptions, effect sizes, and common misuses
- 📚 **Progressive expansion**: Knowledge base grows continuously as more papers are distilled

### Phase 2: Execution — Smart method recommendation & guidance

```
Data Analysis Need → Decision Tree Matching → Recommendation → Execution Guide → Result Review
```

- 🌳 **Decision tree routing**: 6-dimensional feature matching (DV type, IV, design, distribution, sample size, goal)
- 📋 **Step-by-step guidance**: Assumption checks → Main analysis → Effect size → Post-hoc → Reporting
- 🐍 **Python + R dual templates**: Complete executable code with test data for every method
- ⚠️ **Misuse alerts**: Common misuses and alternative approaches highlighted

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ (for Python code templates)
- R 4.0+ (for R code templates)

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Usage

#### Distill methods from a paper

```
Distill the statistical methods used in this paper: [Paper PDF/URL/text]
```

Trigger words: `distill`, `extract methods`

#### Choose an analysis method

```
My DV is plant biomass (continuous), IV is fertilization treatment (4 levels), what statistical method should I use?
```

Trigger words: `which test`, `choose method`, `how to analyze`

> 📖 See [`docs/quick-start.md`](./docs/quick-start.md) for more examples

---

## 🤝 Contributing

Contributions are welcome! See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for guidelines.

## 📄 License

This project is licensed under the [MIT License](./LICENSE).
