# 贡献指南 | Contributing Guide

感谢你对 **Data Analysis Distiller** 的贡献兴趣！本文档介绍如何为项目贡献新的方法卡片、代码模板或改进现有内容。

---

## 🤝 如何贡献

### 贡献流程

1. **Fork** 本仓库到你的 GitHub 账户
2. 创建特性分支：`git checkout -b feature/your-method-name`
3. 按规范添加内容（见下方详细说明）
4. 运行质量检查（见 [`references/quality-checklist.md`](./references/quality-checklist.md)）
5. 提交变更：`git commit -m 'Add: method card for <method-name>'`
6. 推送分支：`git push origin feature/your-method-name`
7. 提交 **Pull Request**，在描述中说明：
   - 新增/修改了什么方法卡片
   - 代码模板是否通过本地验证
   - 质量检查清单通过情况

### PR 审查标准

- [ ] 方法卡片按模板填写，无遗漏字段
- [ ] 代码模板附带测试数据，可直接运行
- [ ] Python 代码模板通过本地执行验证
- [ ] R 代码模板通过本地执行验证
- [ ] `_index.md` 和 `_category-map.md` 已同步更新
- [ ] 质量检查清单 20 项全部通过
- [ ] 无与已有卡片的矛盾信息

---

## 📝 添加新方法卡片

### Step 1：确认方法不在知识库中

先查看 [`references/method-cards/_index.md`](./references/method-cards/_index.md)，确认该方法尚未收录。若已有但信息不完整，考虑补充而非新建。

### Step 2：按模板创建卡片

严格按 [`references/method-card-template.md`](./references/method-card-template.md) 模板填写，必须包含以下所有字段：

```markdown
---
method_id: <类别前缀-方法简称>     # 如 stat-t-test, eco-rda, ml-random-forest
name_cn: <中文名称>
name_en: <英文名称>
category: [<一级分类>, <二级分类>]
sub_category: <子分类>
tags: [<标签1>, <标签2>, ...]
added_from: "<来源论文引用>"
added_date: <YYYY-MM-DD>
confidence: <confirmed / approximate / simplified>
---

## 适用场景        # ≥1 条具体场景
## 数据要求        # 因变量、自变量、样本量、分布假设
## 前置检验        # 每个检验 + 不满足时的转向
## 执行步骤        # 步骤顺序合理，含报告和可视化
## 效应量          # 公式 + 小/中/大标准
## 常见误用 ⚠️     # ≥2 条
## 替代方法        # ≥1 条 + 触发条件
## 代码模板        # Python + R
## 参考文献        # ≥1 条权威教材
```

### method_id 命名规则

| 前缀 | 类别 | 示例 |
|------|------|------|
| `stat-` | 统计检验与分析 | `stat-t-test`, `stat-anova` |
| `eco-` | 生态学专用方法 | `eco-rda`, `eco-shannon-index` |
| `ml-` | 机器学习方法 | `ml-random-forest` |
| `eda-` | 探索性数据分析 | `eda-outlier-detection` |

### category 分类体系

| 一级分类 | 二级分类 | 说明 |
|---------|---------|------|
| 描述统计 | 集中趋势 / 离散程度 / 关联分析 / 分布描述 | 描述性统计量 |
| 推断统计 | 均值比较 / 回归分析 / 分类数据分析 / 方差分析 | 假设检验与推断 |
| 多元分析 | 排序 / 分类 / 降维 | 多变量方法 |
| 生态专用 | 群落分析 / 多样性 / 种群动态 | 生态学领域方法 |

### confidence 置信度等级

| 等级 | 含义 | 使用条件 |
|------|------|---------|
| `confirmed` | 已对照权威教材验证 | 默认，推荐 |
| `approximate` | 大致正确但细节可能有偏差 | 无法完全验证时 |
| `simplified` | 简化版本，省略了部分条件 | 简化描述时 |

---

## 💻 添加代码模板

### 规范要求

每个方法卡片必须提供 **Python + R 双语代码模板**，分别存放于：

- `references/code-templates/python/<method-name>.py`
- `references/code-templates/r/<method-name>.R`

### Python 代码模板规范

```python
"""
<方法中文名称> — 完整可执行模板
包含：前置检验 + 主分析 + 效应量 + 结果报告
"""
from scipy import stats
import numpy as np

# ============ 测试数据 ============
# 必须附带可直接运行的测试数据

# ============ Step 1: 前置检验 ============
# 正态性检验、方差齐性检验等

# ============ Step 2: 主分析 ============
# 根据前置检验结果选择方法

# ============ Step 3: 效应量 ============
# 计算并报告效应量

# ============ Step 4: 描述统计 ============
# 分组描述统计
```

**必须满足**：
1. ✅ 附带测试数据，复制即可运行
2. ✅ 包含前置检验 → 主分析 → 效应量 → 描述统计的完整流程
3. ✅ 关键决策点有注释标注
4. ✅ 使用 `scipy`、`statsmodels`、`numpy` 等标准库
5. ✅ 运行无报错，输出结果合理

### R 代码模板规范

```r
# <方法中文名称> — 完整可执行模板
# 包含：前置检验 + 主分析 + 效应量

# ============ 测试数据 ============
df <- data.frame(...)

# ============ Step 1: 前置检验 ============

# ============ Step 2: 主分析 ============

# ============ Step 3: 效应量 ============
```

**必须满足**：
1. ✅ 附带测试数据
2. ✅ 使用标准 R 包（`stats`、`car`、`effectsize`、`emmeans` 等）
3. ✅ 运行无报错

---

## 📚 更新知识库索引

添加新方法卡片后，必须同步更新以下文件：

### 1. `_index.md` 总索引

在表格中添加新条目：

```markdown
| <method_id> | <中文名> | <英文名> | <类别> | <标签> | <置信度> | <日期> |
```

### 2. `_category-map.md` 分类图谱

在分类树中添加新方法节点，在替代关系图中添加关联。

### 3. `decision-tree.md` 决策树

如果新方法引入了新的决策路径，在相应分支中添加。

---

## ✅ 质量检查

每个新方法卡片入库前，必须通过 [`references/quality-checklist.md`](./references/quality-checklist.md) 的 20 项检查：

### 快速自检清单

- [ ] YAML frontmatter 全部字段已填写
- [ ] 适用场景 ≥1 条
- [ ] 数据要求完整（因变量、自变量、样本量、分布假设）
- [ ] 前置检验列举正确
- [ ] 执行步骤顺序合理
- [ ] 效应量公式正确，小/中/大标准标注
- [ ] 常见误用 ≥2 条
- [ ] 替代方法 ≥1 条
- [ ] Python 代码模板可执行
- [ ] R 代码模板可执行
- [ ] 参考文献 ≥1 条权威教材
- [ ] method_id 不与已有卡片重复
- [ ] 无矛盾信息
- [ ] 分类与 `_category-map.md` 一致

---

## 🐛 报告问题

如果发现方法卡片中的错误（如适用条件不准确、效应量公式错误、代码模板无法运行），请：

1. 提交 [Issue](../../issues/new)，标签选择 `bug`
2. 在描述中说明：
   - 哪个方法卡片（method_id）
   - 具体问题是什么
   - 正确的信息应该是什么
   - 参考来源（教材/论文）

---

## 💡 提出新方法

如果希望收录某个尚未收录的方法：

1. 提交 [Issue](../../issues/new)，标签选择 `enhancement`
2. 在描述中说明：
   - 方法名称（中英文）
   - 适用场景
   - 推荐的参考教材/论文
   - 是否愿意自己贡献（我们很欢迎！）

---

## 📜 行为准则

- 尊重所有贡献者
- 方法卡片内容必须基于权威教材，不编造未验证的信息
- 代码模板必须可执行，不提交无法运行的代码
- 发现矛盾信息时标记 `待审`，不擅自覆盖他人贡献

---

## 📧 联系

如有疑问，请通过 [Issue](../../issues/new) 或 [Discussion](../../discussions) 联系。
