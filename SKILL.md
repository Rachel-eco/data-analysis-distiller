---
name: data-analysis-distiller
version: v1.1.0
author: Rachel_eco
license: MIT
created: 2025-07-08
updated: 2026-07-09
repository: https://github.com/Rachel-eco/data-analysis-distiller
keywords:
  - data-analysis
  - statistical-methods
  - descriptive-indices
  - distillation
  - method-cards
  - decision-tree
  - ecology
  - python
  - r
description: >
  从科技论文中蒸馏数据分析方法与描述指数，构建个人方法知识库；后续数据分析时自动匹配最佳方法或推荐可计算的专门指标，
  提供逐步执行指导与代码模板（Python + R）。
  触发词：蒸馏论文、提取方法、入料、distill（入料阶段）；
  分析方法、选方法、怎么做分析、which test、选统计方法、帮我选分析方法（调用阶段-统计推断）；
  算什么指数、推荐指标、多样性怎么算、计算指数、which index（调用阶段-描述指数）。
  当用户提到从论文提取统计方法、构建方法知识库、选择数据分析方法、不知道用什么统计方法时，务必使用本技能。
  当用户想知道可以计算哪些专门指标（如多样性指数、相似性指数等），也应使用本技能。
---

# 数据分析方法蒸馏器 (Data Analysis Distiller)

两阶段工作流技能：**蒸馏入料** + **调用执行**（统计推断 ∥ 描述指数）

```
Phase 1: 蒸馏入料                          Phase 2: 调用执行
论文 → 方法/指数提取 → 结构化存储            任务 → 目标判断 → 分支路由
                                              ├── 统计推断 → 方法匹配 → 执行指导
                                              └── 描述指数 → 指数推荐 → 计算指导
         ↓ 存入                                    ↑ 读取
      方法知识库 (references/)
  method-cards/ │ index.md │ decision-tree.md │ category-map.md
```

**核心原则**：统计方法（stat-/eco-前缀）与描述指数（index-前缀）分区存放，不混放。

---

## Phase 1：蒸馏入料

**触发**：用户说 `蒸馏论文`、`提取方法`、`入料`、`distill`，或提供论文/PDF/URL 要求提取分析方法

### 工作流程

1. **解析输入** — 读取论文 PDF / 网页 URL / 文本片段
2. **识别方法与指数** — 提取文中使用的每个统计方法（名称 + 参数 + 变体）和描述指数（名称 + 公式 + 值域）
3. **分类标注** — 区分"统计方法"（涉及假设检验/p值）与"描述指数"（专有名称的计算指标）
4. **验证知识** — 对照权威教材验证方法适用条件或指数公式，标记置信度
5. **生成卡片** — 按 `references/method-card-template.md` 对应模板生成卡片（统计方法卡片 / 描述指数卡片）
6. **入库更新** — 写入 `references/method-cards/`，更新 `_index.md` 和 `_category-map.md`

详细协议见 `references/distillation-protocol.md`

### 蒸馏时的注意事项

- 一篇论文可能使用多个方法和指数，每个独立提取
- 区分"方法"与"指数"——方法涉及假设检验，指数是直接计算
- 区分"方法/指数"与"结果"——提取的是方法/指数本身，不是具体数值
- 每条方法/指数必须对照 ≥1 本权威教材验证
- 入库前检查是否与已有卡片矛盾，冲突时标记 `待审`
- 代码模板必须附带测试数据，可直接运行验证

---

## Phase 2：调用执行

### 顶层分叉：统计推断 vs 描述指数

**触发（统计推断）**：用户说 `分析方法`、`选方法`、`怎么做分析`、`which test`、`选统计方法`，或描述假设检验/差异比较/关系分析需求

**触发（描述指数）**：用户说 `算什么指数`、`推荐指标`、`多样性怎么算`、`计算指数`、`which index`，或想知道可以计算哪些专门指标

### 工作流程 — 统计推断

1. **需求解析** — 提取研究问题、数据特征（类型/规模）、实验设计、目标
2. **方法匹配** — 沿决策树[统计推断分支]匹配，检索知识库候选方法，按适用度排序
3. **方案推荐** — 推荐 1-3 个方法，说明各自优劣，标注前置检验要求
4. **执行指导** — 逐步执行前置检验 → 检验通过则执行主分析 → 不通过则推荐替代
5. **结果审查** — 检查结果合理性，生成规范报告，标注注意事项

### 工作流程 — 描述指数

1. **需求解析** — 提取计算目标（多样性/相似性/群落结构/环境指标）、数据特征
2. **指数匹配** — 沿决策树[描述指数分支]匹配，检索知识库候选指数
3. **指数推荐** — 推荐 1-3 个指数，说明各自含义、值域、适用条件
4. **计算指导** — 提供公式、代码模板、逐步计算步骤
5. **结果解读** — 解读计算结果含义，推荐后续统计推断衔接（如需要）

决策树见 `references/decision-tree.md`

### 方法/指数匹配逻辑

**统计推断**：按以下顺序确认数据特征，沿决策树路由：

1. **因变量类型**：连续 / 分类 / 等级 / 计数 / 生存
2. **自变量**：类型、数量
3. **实验设计**：独立组 / 配对 / 重复测量 / 嵌套
4. **分布假设**：正态 / 非正态 / 不确定
5. **样本量**：影响方法选择和功效
6. **研究目标**：比较 / 预测 / 关联 / 描述

**描述指数**：按以下顺序确认计算需求：

1. **计算目标**：α多样性 / 丰富度估计 / β多样性 / 群落结构 / 环境指标
2. **数据格式**：物种×样方矩阵 / 物种名录 / 遥感影像
3. **数据类型**：丰度 / 有无 / 盖度 / 多度+频度
4. **关注方面**：信息量 / 优势度 / 均匀度 / 丰富度 / 相似性
5. **后续衔接**：计算后是否需要统计检验

### 指数→统计推断 衔接

描述指数计算后常需进一步统计推断，典型衔接路径：

| 计算的指数 | 后续统计推断 | 示例场景 |
|-----------|------------|---------|
| Shannon/Simpson/Pielou | ANOVA / Kruskal-Wallis | 比较不同处理组的α多样性 |
| Chao1 / ACE | t检验 / Mann-Whitney U | 比较两地的估计丰富度 |
| Bray-Curtis | PERMANOVA / NMDS排序 | 检验群落组成差异 |
| Sørensen / Jaccard | 聚类分析 / MRPP | 群落分类与差异检验 |
| 重要值 IV | 描述统计 / 排序 | 确定优势种与群落类型 |
| NDVI | 线性回归 / Pearson相关 | 植被覆盖与环境梯度关联 |

---

## 知识库结构

```
references/
├── distillation-protocol.md      # 蒸馏协议
├── method-card-template.md       # 方法卡片模板（统计方法 + 描述指数两种）
├── decision-tree.md              # 决策树（统计推断分支 + 描述指数分支）
├── quality-checklist.md          # 蒸馏质量检查清单
├── method-cards/                 # 📚 知识库主体
│   ├── _index.md                 #   总索引（统计方法 / 描述指数分区）
│   ├── _category-map.md          #   分类图谱（统计方法 / 描述指数并列）
│   │
│   │ ── 统计方法 (stat- / eco-) ──
│   ├── stat-t-test.md            #   独立样本t检验
│   ├── stat-anova.md             #   单因素方差分析
│   ├── stat-linear-regression.md #   简单线性回归
│   ├── stat-chi-square.md        #   卡方独立性检验
│   ├── stat-mann-whitney.md      #   Mann-Whitney U检验
│   ├── stat-correlation.md       #   Pearson相关分析
│   ├── stat-multiple-regression.md  # 多元线性回归
│   ├── stat-logistic-regression.md # 逻辑回归
│   ├── stat-kruskal-wallis.md    #   Kruskal-Wallis检验
│   ├── stat-repeated-measures-anova.md  # 重复测量ANOVA
│   ├── ... (更多 stat-* 方法)
│   ├── eco-nmds.md               #   NMDS排序
│   ├── eco-permanova.md          #   PERMANOVA
│   ├── eco-rda.md                #   RDA冗余分析
│   ├── ... (更多 eco-* 方法)
│   │
│   │ ── 描述指数 (index-) ──
│   ├── index-shannon-wiener.md   #   Shannon-Wiener多样性指数
│   ├── index-simpson.md          #   Simpson多样性指数
│   ├── index-margalef.md         #   Margalef丰富度指数
│   ├── index-pielou.md           #   Pielou均匀度指数
│   ├── index-berger-parker.md    #   Berger-Parker优势度指数
│   ├── index-chao1.md            #   Chao1丰富度估计量
│   ├── index-ace.md              #   ACE丰富度估计量
│   ├── index-sorensen.md         #   Sørensen相似性指数
│   ├── index-jaccard.md          #   Jaccard相似性指数
│   ├── index-bray-curtis.md      #   Bray-Curtis相异度
│   ├── index-importance-value.md #   重要值IV
│   ├── index-ndvi.md             #   NDVI归一化植被指数
│   └── ... (更多 index-* 指数)
│
├── code-templates/               # 代码模板库
│   ├── python/                   #   Python 实现（stat-* + index-*）
│   └── r/                        #   R 实现（stat-* + index-*）
```

### 前缀规范

| 前缀 | 类别 | 说明 | 卡片模板 |
|------|------|------|---------|
| `stat-` | 统计方法 | 通用推断统计与描述统计 | 统计方法卡片 |
| `eco-` | 统计方法 | 生态学专用分析方法（排序、网络等） | 统计方法卡片 |
| `index-` | 描述指数 | 有专有名称的描述性计算指标 | 描述指数卡片 |
| `ml-` | 统计方法 | 机器学习方法 | 统计方法卡片 |
| `eda-` | 统计方法 | 探索性数据分析 | 统计方法卡片 |

### 读取指引

- **Phase 1 蒸馏时**：读取 `distillation-protocol.md` 和 `method-card-template.md`
- **Phase 2 统计推断时**：读取 `decision-tree.md`[统计推断分支]，然后按需读取匹配的 `method-cards/stat-*.md` 或 `eco-*.md`
- **Phase 2 描述指数时**：读取 `decision-tree.md`[描述指数分支]，然后按需读取匹配的 `method-cards/index-*.md`
- **入库前**：读取 `quality-checklist.md` 执行质量检查
- **浏览知识库**：读取 `method-cards/_index.md` 和 `_category-map.md`

---

## 质量保障

| 环节 | 措施 |
|------|------|
| 蒸馏准确性 | 每条方法/指数必须对照 ≥1 本权威教材验证 |
| 代码可执行 | 代码模板附带测试数据，可直接运行验证 |
| 知识不冲突 | 入库前检查是否与已有卡片矛盾，冲突时标记待审 |
| 分类不混放 | 统计方法与描述指数严格分区，前缀不可混用 |
| 版本追溯 | 每条卡片记录来源论文，可回溯 |
| 渐进扩充 | 知识库从核心方法起步，随论文蒸馏持续增长 |

---

## 示例

蒸馏过程示例见 `examples/distillation-example.md`

---

## 实施路线

| 阶段 | 内容 | 状态 |
|------|------|------|
| MVP | 目录结构 + SKILL.md + 10条核心方法卡片 + 决策树 | ✅ 完成 |
| V1.0 | 完善蒸馏协议 + 代码模板库(Python+R) + 前置检验自动执行 | ✅ 完成 |
| V1.1 | 描述指数独立入库（12条index-卡片）+ 决策树指数分支 + 双模板规范 | ✅ 当前 |
| V1.5 | 扩展生态学专用方法（CCA、TWINSPAN等）+ 更多领域指数 | 待开发 |
| V2.0 | 批量蒸馏 + 方法推荐评分 + 与 vegetation-survey 技能联动 | 待开发 |

---

## 发布信息

| 字段 | 值 |
|------|-----|
| 版本 | v1.1.0 |
| 作者 | Rachel_eco |
| 许可证 | MIT |
| 创建日期 | 2025-07-08 |
| 更新日期 | 2026-07-09 |
| 仓库 | https://github.com/Rachel-eco/data-analysis-distiller |

### MIT License

Copyright (c) 2025 Rachel_eco

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
