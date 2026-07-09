---
method_id: index-importance-value
name_cn: 重要值
name_en: Importance Value (IV)
category: [描述指数, 群落结构]
sub_category: 植被调查核心指标
tags: [重要值, 相对多度, 相对优势度, 相对频度, 植被调查, 描述性计算]
added_from: "宋永昌 (2001) 植被生态学; Curtis & McIntosh (1951)"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 植被调查中衡量物种在群落中的重要性（综合多度、优势度和频度）
- 确定群落优势种和建群种
- 群落类型划分和排序的基础数据
- 生态学典型场景：森林/草地/灌丛样方调查中计算各物种IV并排序

## 公式

**重要值 (IV)：**
```
IV = (相对多度 + 相对优势度 + 相对频度) / 3
```

**各分量：**
```
相对多度 (RA) = (某物种个体数 / 所有物种个体总数) × 100
相对优势度 (RD) = (某物种胸高断面积 / 所有物种断面积总和) × 100   [森林]
              或 = (某物种盖度 / 所有物种盖度总和) × 100            [草地/灌丛]
相对频度 (RF) = (某物种出现样方数 / 所有物种出现样方总数) × 100
```

**简化形式（草本层）：**
```
IV = (相对多度 + 相对盖度) / 2    [省略频度]
```

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 样方调查数据：物种名、个体数、胸径/盖度、出现样方数 |
| 数据类型 | 计数（多度）+ 连续（胸径/盖度）+ 计数（频度） |
| 适用对象 | 植被群落调查（非微生物群落） |

## 前置检验
1. 确认数据包含物种名、多度、优势度指标（胸径或盖度）、频度
2. 检查各分量计算单位是否一致
3. 确认样方数量和面积信息

## 执行步骤
1. 计算各物种的相对多度 RA
2. 计算各物种的相对优势度 RD（根据植被类型选择胸径或盖度）
3. 计算各物种的相对频度 RF
4. 计算 IV = (RA + RD + RF) / 3
5. 按IV降序排列，确定优势种
6. 可视化：IV排序图或饼图

## 值域与解释
- IV 范围：(0, 100)
- IV 越大：物种在群落中越重要
- 通常 IV > 30 的物种为优势种
- 同一群落所有物种IV之和 = 100（三分量各为100）

## 常见误用 ⚠️
- 混淆森林（胸高断面积）和草地（盖度）的优势度计算
- 草本层省略频度时未说明
- 不同样方面积的数据直接比较IV
- 对微生物群落计算IV（IV仅适用于植被调查）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 仅关注多度 | 相对多度 (RA) |
| 仅关注盖度 | 相对盖度 / 优势度 |
| 简化计算 | IV = (RA + RD) / 2 |

## 代码模板
### Python (pandas + numpy)
```python
import numpy as np

# 测试数据：5个物种的样方调查汇总
species = ['Quercus', 'Pinus', 'Betula', 'Rhododendron', 'Grass']
abundance = [45, 30, 15, 60, 200]       # 个体数
basal_area = [2.5, 1.8, 0.6, 0.1, 0.0]  # 胸高断面积 (m²)
frequency = [8, 6, 4, 10, 12]           # 出现样方数

def importance_value(abundance, basal_area, frequency):
    """计算重要值IV"""
    RA = np.array(abundance) / sum(abundance) * 100
    RD = np.array(basal_area) / sum(basal_area) * 100
    RF = np.array(frequency) / sum(frequency) * 100
    IV = (RA + RD + RF) / 3
    return RA, RD, RF, IV

RA, RD, RF, IV = importance_value(abundance, basal_area, frequency)
print("物种 | RA | RD | RF | IV")
print("-" * 55)
for i, sp in enumerate(species):
    print(f"{sp:15s} | {RA[i]:5.1f} | {RD[i]:5.1f} | {RF[i]:5.1f} | {IV[i]:5.1f}")
```

### R
```r
# 测试数据
species <- c('Quercus','Pinus','Betula','Rhododendron','Grass')
abundance <- c(45, 30, 15, 60, 200)
basal_area <- c(2.5, 1.8, 0.6, 0.1, 0.0)
frequency <- c(8, 6, 4, 10, 12)

RA <- abundance / sum(abundance) * 100
RD <- basal_area / sum(basal_area) * 100
RF <- frequency / sum(frequency) * 100
IV <- (RA + RD + RF) / 3

data.frame(Species=species, RA=round(RA,1), RD=round(RD,1),
           RF=round(RF,1), IV=round(IV,1))
```

## 参考文献
1. 原始论文: Curtis & McIntosh (1951) An Upland Forest Continuum in the Prairie-Forest Border Region of Wisconsin. Ecology 32:476-496
2. 中文教材: 宋永昌 (2001) 植被生态学, 华东师范大学出版社
3. 验证状态: confirmed
