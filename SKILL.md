---
name: data-analysis-distiller
version: v1.0.0
author: Rachel_eco
license: MIT
created: 2025-07-08
updated: 2025-07-08
repository: https://github.com/Rachel-eco/data-analysis-distiller
keywords:
  - data-analysis
  - statistical-methods
  - distillation
  - method-cards
  - decision-tree
  - ecology
  - python
  - r
description: >
  从科技论文中蒸馏数据分析方法，构建个人方法知识库；后续数据分析时自动匹配最佳方法，
  提供逐步执行指导与代码模板（Python + R）。
  触发词：蒸馏论文、提取方法、入料、distill（入料阶段）；
  分析方法、选方法、怎么做分析、which test、选统计方法、帮我选分析方法（调用阶段）。
  当用户提到从论文提取统计方法、构建方法知识库、选择数据分析方法、不知道用什么统计方法时，务必使用本技能。
---

# 数据分析方法蒸馏器 (Data Analysis Distiller)

两阶段工作流技能：**蒸馏入料** + **调用执行**

```
Phase 1: 蒸馏入料                    Phase 2: 调用执行
论文 → 方法提取 → 结构化存储          任务 → 方法匹配 → 执行指导
                                     → 代码模板 → 验证检查
         ↓ 存入                            ↑ 读取
      方法知识库 (references/)
  method-cards/ │ index.md │ decision-tree.md
```

---

## Phase 1：蒸馏入料

**触发**：用户说 `蒸馏论文`、`提取方法`、`入料`、`distill`，或提供论文/PDF/URL 要求提取分析方法

### 工作流程

1. **解析输入** — 读取论文 PDF / 网页 URL / 文本片段
2. **识别方法** — 提取文中使用的每个统计/数据分析方法（名称 + 参数 + 变体）
3. **验证知识** — 对照权威教材验证方法适用条件，标记置信度
4. **生成卡片** — 按 `references/method-card-template.md` 模板生成方法卡片
5. **入库更新** — 写入 `references/method-cards/`，更新 `_index.md` 和 `_category-map.md`

详细协议见 `references/distillation-protocol.md`

### 蒸馏时的注意事项

- 一篇论文可能使用多个方法，每个方法独立提取
- 区分"方法"与"结果"——提取的是方法本身，不是具体数值
- 每条方法必须对照 ≥1 本权威统计教材验证
- 入库前检查是否与已有卡片矛盾，冲突时标记 `待审`
- 代码模板必须附带测试数据，可直接运行验证

---

## Phase 2：调用执行

**触发**：用户说 `分析方法`、`选方法`、`怎么做分析`、`which test`、`选统计方法`，或描述数据分析需求

### 工作流程

1. **需求解析** — 提取研究问题、数据特征（类型/规模）、实验设计、目标
2. **方法匹配** — 沿决策树匹配，检索知识库候选方法，按适用度排序
3. **方案推荐** — 推荐 1-3 个方法，说明各自优劣，标注前置检验要求
4. **执行指导** — 逐步执行前置检验 → 检验通过则执行主分析 → 不通过则推荐替代
5. **结果审查** — 检查结果合理性，生成规范报告，标注注意事项

决策树见 `references/decision-tree.md`

### 方法匹配逻辑

按以下顺序确认数据特征，沿决策树路由：

1. **因变量类型**：连续 / 分类 / 等级 / 计数 / 生存
2. **自变量**：类型、数量
3. **实验设计**：独立组 / 配对 / 重复测量 / 嵌套
4. **分布假设**：正态 / 非正态 / 不确定
5. **样本量**：影响方法选择和功效
6. **研究目标**：比较 / 预测 / 关联 / 描述

---

## 知识库结构

```
references/
├── distillation-protocol.md      # 蒸馏协议
├── method-card-template.md       # 方法卡片模板
├── decision-tree.md              # 方法选择决策树
├── quality-checklist.md          # 蒸馏质量检查清单
├── method-cards/                 # 📚 知识库主体
│   ├── _index.md                 #   总索引
│   ├── _category-map.md          #   分类图谱
│   ├── stat-t-test.md            #   独立样本t检验
│   ├── stat-anova.md             #   单因素方差分析
│   ├── stat-linear-regression.md #   简单线性回归
│   ├── stat-chi-square.md        #   卡方独立性检验
│   ├── stat-mann-whitney.md      #   Mann-Whitney U检验
│   ├── stat-correlation.md       #   Pearson相关分析
│   ├── stat-multiple-regression.md  # 多元线性回归
│   ├── stat-logistic-regression.md # 逻辑回归
│   ├── stat-kruskal-wallis.md    #   Kruskal-Wallis检验
│   └── stat-repeated-measures-anova.md  # 重复测量ANOVA
├── code-templates/               # 代码模板库
│   ├── python/                   #   Python 实现
│   └── r/                        #   R 实现
```

### 读取指引

- **Phase 1 蒸馏时**：读取 `distillation-protocol.md` 和 `method-card-template.md`
- **Phase 2 调用时**：读取 `decision-tree.md`，然后按需读取匹配的 `method-cards/*.md`
- **入库前**：读取 `quality-checklist.md` 执行质量检查
- **浏览知识库**：读取 `method-cards/_index.md` 和 `_category-map.md`

---

## 质量保障

| 环节 | 措施 |
|------|------|
| 蒸馏准确性 | 每条方法必须对照 ≥1 本权威统计教材验证 |
| 代码可执行 | 代码模板附带测试数据，可直接运行验证 |
| 知识不冲突 | 入库前检查是否与已有卡片矛盾，冲突时标记待审 |
| 版本追溯 | 每条卡片记录来源论文，可回溯 |
| 渐进扩充 | 知识库从核心方法起步，随论文蒸馏持续增长 |

---

## 示例

蒸馏过程示例见 `examples/distillation-example.md`

---

## 实施路线

| 阶段 | 内容 | 状态 |
|------|------|------|
| MVP | 目录结构 + SKILL.md + 10条核心方法卡片 + 决策树 | ✅ 当前 |
| V1.0 | 完善蒸馏协议 + 代码模板库(Python+R) + 前置检验自动执行 | 待开发 |
| V1.5 | 加入生态学领域专用方法（CCA/RDA、多样性指数、TWINSPAN等） | 待开发 |
| V2.0 | 批量蒸馏 + 方法推荐评分 + 与 vegetation-survey 技能联动 | 待开发 |

---

## 发布信息

| 字段 | 值 |
|------|-----|
| 版本 | v1.0.0 |
| 作者 | Rachel_eco |
| 许可证 | MIT |
| 创建日期 | 2025-07-08 |
| 更新日期 | 2025-07-08 |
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
