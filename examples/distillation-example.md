# 蒸馏过程示例

> 演示如何从一篇生态学论文中蒸馏出数据分析方法

## 示例论文

**Zhang et al. (2023) "Effects of nitrogen addition on plant diversity in semi-arid grasslands", Applied Ecology, 45(3): 112-125**

### 论文摘要片段

> 我们在半干旱草地设置了4个氮添加水平（0, 5, 10, 20 g N m⁻² yr⁻¹），连续3年监测物种丰富度和Shannon多样性指数。使用单因素ANOVA比较处理间差异，Tukey HSD进行事后比较。用线性回归分析氮添加量与多样性指数的关系。对非正态分布的物种丰富度数据使用Kruskal-Wallis检验。

---

## 蒸馏过程

### Step 1: 论文解析

提取要素：
| 要素 | 内容 |
|------|------|
| 研究问题 | 氮添加对草地植物多样性的影响 |
| 实验设计 | 单因素4水平，3年重复监测 |
| 因变量 | 物种丰富度（计数）、Shannon多样性指数（连续） |
| 自变量 | 氮添加水平（4分类：0, 5, 10, 20） |
| 使用方法 | ①单因素ANOVA + Tukey HSD ②线性回归 ③Kruskal-Wallis检验 |
| 软件 | R (vegan, car, multcomp) |

### Step 2: 方法识别

识别出 3 个方法：

1. **单因素方差分析** (One-way ANOVA)
   - 变体：4组独立比较
   - 事后：Tukey HSD
   - 因变量：Shannon多样性指数（连续，正态）

2. **简单线性回归** (Simple Linear Regression)
   - 自变量：氮添加量（连续）
   - 因变量：Shannon多样性指数（连续）

3. **Kruskal-Wallis 检验** (Kruskal-Wallis H Test)
   - 因变量：物种丰富度（计数，非正态）
   - 原因：数据不满足正态性假设

### Step 3: 知识验证

| 方法 | 验证源 | 结果 | 置信度 |
|------|--------|------|--------|
| 单因素ANOVA | Quinn & Keough Ch.4 | 适用条件正确 | confirmed |
| 线性回归 | Quinn & Keough Ch.5 | 适用条件正确 | confirmed |
| Kruskal-Wallis | Hollander & Wolfe Ch.6 | 适用条件正确 | confirmed |

验证要点：
- ✅ ANOVA用于连续因变量+分类自变量(4组) — 正确
- ✅ 线性回归用于两个连续变量 — 正确
- ✅ Kruskal-Wallis用于非正态数据多组比较 — 正确
- ✅ 物种丰富度为计数变量，使用非参数方法 — 合理

### Step 4: 卡片生成

- `stat-anova.md` — 已存在于知识库，补充事后方法(Tukey HSD)的细节
- `stat-linear-regression.md` — 已存在，无需新增
- `stat-kruskal-wallis.md` — 已存在，无需新增

**本次蒸馏结果**：3个方法均已存在于知识库，无需新增卡片。
但可补充论文中的具体应用场景作为参考案例。

### Step 5: 入库更新

- 更新 `_index.md`：添加来源论文引用
- 无新卡片需创建
- 无冲突信息

---

## 蒸馏报告

```
蒸馏完成
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
来源论文: Zhang et al. (2023) Applied Ecology
识别方法数: 3
新增卡片数: 0
更新卡片数: 3 (添加来源引用)
冲突数: 0
置信度: confirmed × 3
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 新方法蒸馏示例

假设论文中还使用了一个知识库中尚未收录的方法——**冗余分析 (RDA)**：

### 识别

- **method_id**: `eco-rda`
- **name_cn**: 冗余分析
- **name_en**: Redundancy Analysis
- **category**: [多元分析, 排序]
- **tags**: [群落排序, 环境解释, 约束排序, 生态学]

### 验证

对照 Legendre & Legendre (2012) *Numerical Ecology* Ch.11 验证：
- ✅ RDA适用于响应变量矩阵被环境变量矩阵约束的排序
- ✅ 假设：响应变量与环境变量线性关系
- ✅ 前置检验：DCA检验梯度长度(< 3 SD适合RDA)

### 生成卡片

按模板生成 `eco-rda.md`，包含完整的适用场景、数据要求、执行步骤、代码模板等。

### 入库

- 写入 `references/method-cards/eco-rda.md`
- 更新 `_index.md` 和 `_category-map.md`
- 更新 `decision-tree.md`（在多元分析/排序分支添加RDA）
