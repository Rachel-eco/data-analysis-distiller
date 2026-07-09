---
method_id: eco-rda
name_cn: 冗余分析
name_en: Redundancy Analysis (RDA)
category: [多元分析, 排序]
sub_category: 约束排序
tags: [约束排序, 环境解释, 线性响应, VIF筛选, AIC选择, 置换检验]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 分析环境变量对群落组成的约束关系，识别关键驱动因子
- 响应变量与环境变量呈线性关系时（DCA梯度长度<3 SD）
- 生态学典型场景：识别影响火烧后细菌/真菌群落组成的关键土壤理化因子（如SOM、AK、UE、TK）

## 数据要求
| 要求 | 说明 |
|------|------|
| 响应变量 | 物种丰度表（样本×物种） |
| 解释变量 | 环境变量矩阵（样本×环境因子） |
| 关系假设 | 响应-环境线性关系 |
| 前置检查 | DCA梯度长度<3 SD（否则用CCA） |

## 前置检验
1. DCA排序检查梯度长度：<3 SD用RDA，>3 SD用CCA
2. VIF筛选：去除VIF>10的环境变量（消除共线性）
3. AIC逐步选择：选择AIC最小的模型（前向/后向/逐步）
4. 置换显著性检验：对最终模型做9999次置换检验(p<0.05)

## 执行步骤
1. 准备响应矩阵（物种丰度，Hellinger转换推荐）和环境矩阵
2. DCA检查梯度长度，确认使用RDA
3. VIF筛选去除高共线性变量
4. 逐步选择（基于AIC）确定最终模型
5. 执行RDA：约束排序，提取约束轴和非约束轴
6. 置换检验（9999次）：仅保留显著环境变量
7. 报告：各轴解释方差百分比、环境因子biplot箭头、显著性
8. 可视化：RDA双序图（样本+环境因子箭头）

## 效应量
- 调整R²：修正因变量数导致的R²偏差
- 各环境因子的条件效应（conditional effects）
- 典型值：生态数据中调整R²=0.10-0.40较常见

## 常见误用 ⚠️
- 不做DCA检查直接使用RDA（数据可能需要CCA）
- 不做VIF筛选导致共线性变量干扰结果
- 不做逐步选择将所有环境变量纳入（过拟合）
- 不做置换检验仅依赖R²值判断显著性
- 不做Hellinger转换导致行效应干扰

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 单峰响应(梯度>3 SD) | CCA (典范对应分析) |
| 非线性响应 | NMDS + envfit |
| 距离矩阵输入 | db-RDA (基于距离的RDA) |
| 需控制协变量 | 偏RDA (partial RDA) |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.stats.ordination import RDA

# 测试数据
Y = np.random.rand(10, 5)  # 物种丰度
X = np.random.rand(10, 3)  # 环境变量
rda = RDA(Y, X)
rda_result = rda.fit()
print(rda_result)
```

### R (vegan)
```r
library(vegan)
# 测试数据
data(dune, dune.env)
# DCA检查梯度长度
decorana(dune)  # 查看axis lengths
# Hellinger转换
dune_hel <- decostand(dune, "hel")
# VIF筛选 + RDA
rda_mod <- rda(dune_hel ~ ., data=dune_env)
vif.cca(rda_mod)  # 检查VIF
# 逐步选择
rda_step <- ordistep(rda(dune_hel ~ 1, data=dune_env), scope=formula(rda_mod), direction="both")
# 置换检验
anova(rda_step, permutations=9999)
# 可视化
plot(rda_step)
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Legendre & Legendre (2012) Numerical Ecology, Ch.11; ter Braak (1986)
3. 验证状态: confirmed
