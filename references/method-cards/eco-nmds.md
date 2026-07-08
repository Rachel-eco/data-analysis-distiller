---
method_id: eco-nmds
name_cn: 非度量多维标度排序
name_en: Non-Metric Multidimensional Scaling (NMDS)
category: [多元分析, 排序]
sub_category: 非线性排序
tags: [排序, 非线性, 距离矩阵, 群落结构, β多样性, 无分布假设]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 基于距离矩阵对群落样本进行二维或三维排序可视化
- 数据不满足线性假设时（DCA梯度长度>3 SD）
- 生态学典型场景：基于Bray-Curtis相异度对火烧/未烧样地的微生物群落进行NMDS排序，直观展示群落结构差异

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 样本间距离/相异度矩阵（如Bray-Curtis） |
| 距离类型 | 任何相异度指数均可 |
| 维度 | 通常k=2或3 |
| 分布假设 | 无（非参数方法） |

## 前置检验
1. 选择合适的距离度量（生态学常用Bray-Curtis）
2. 确定排序维度数k（通常先试k=2，stress过高则k=3）
3. 检查DCA梯度长度：>3 SD → NMDS优于PCA/RDA

## 执行步骤
1. 计算样本间距离矩阵（如Bray-Curtis）
2. 运行NMDS：设定维度k，最大迭代次数
3. 评估stress值：stress < 0.05 优秀，< 0.1 良好，< 0.2 可接受，> 0.2 不可靠
4. 若stress过高 → 增加维度k或检查数据
5. 检查解的稳定性：多次运行取stress最低的解（设置trymax）
6. 可视化：NMDS排序图 + 95%置信椭圆 + 环境因子向量（envfit）
7. 报告：stress值、排序图、各组分离程度

## 效应量
- NMDS本身不提供效应量
- 结合PERMANOVA的R²作为效应量
- 排序图上组间分离程度可直观评估

## 常见误用 ⚠️
- 不报告stress值或接受stress>0.2的结果
- 不检查解的稳定性（NMDS可能收敛到局部最优）
- 对NMDS轴赋予生态学含义（轴无方向性，仅距离有意义）
- 使用PCA/RDA而非NMDS处理明显非线性数据

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 线性响应梯度(<3 SD) | PCA 或 RDA |
| 单峰响应梯度(>3 SD) | CA 或 CCA |
| 需要约束排序 | db-RDA (distance-based RDA) |
| 需要轴有明确含义 | PCoA (主坐标分析) |

## 代码模板
### Python (scikit-bio)
```python
import numpy as np
from skbio.stats.ordination import NMDS
from skbio.diversity import beta_diversity

counts = np.array([[10,5,3,0,1], [8,6,0,2,1], [1,1,1,1,1], [12,4,2,1,0]])
dm = beta_diversity('braycurtis', counts)
nmds = NMDS(dm, dimensions=2)
nmds_result = nmds.fit()
print(f"Stress: {nmds_result.stress:.4f}")
print("样本坐标:\n", nmds_result.samples)
```

### R (vegan)
```r
library(vegan)
set.seed(42)
counts <- matrix(c(10,5,3,0,1, 8,6,0,2,1, 1,1,1,1,1, 12,4,2,1,0), nrow=4, byrow=TRUE)
nmds <- metaMDS(counts, distance="bray", k=2, trymax=100)
nmds$stress
plot(nmds, type="t")
ordihull(nmds, factor(c("A","A","B","B")), draw="polygon", col=c("red","blue"), lwd=2)
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Legendre & Legendre (2012) Numerical Ecology, Ch.9; McCune & Grace (2002) Analysis of Ecological Communities
3. 验证状态: confirmed
