---
method_id: eco-co-occurrence-network
name_cn: 共现网络分析
name_en: Co-occurrence Network Analysis
category: [生态专用, 群落分析]
sub_category: 网络分析
tags: [网络, 共现, 物种互作, 关键物种, 拓扑性质, 稳健性]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 揭示微生物群落内物种间的共现（正相关）和共排斥（负相关）关系
- 识别关键物种（keystone taxa）及其在网络中的角色
- 评估火烧等干扰对群落互作网络复杂性和稳定性的影响
- 生态学典型场景：构建火烧/未烧样地细菌和真菌的共现网络，比较拓扑性质

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 物种（属/ASV）相对丰度表 |
| 丰度阈值 | 通常去除相对丰度<0.1%的稀有种 |
| 相关方法 | Spearman相关（非参数）或Pearson相关 |
| 相关阈值 | |r| > 0.6~0.8 且 p < 0.05 |

## 前置检验
1. 确认物种丰度表已适当过滤（去除低丰度类群）
2. 选择相关系数类型和阈值
3. p值多重校正（FDR/Bonferroni）— 视研究需要

## 执行步骤
1. 过滤低丰度类群（相对丰度<0.1%）
2. 计算所有物种对间的Spearman相关系数和p值
3. 应用阈值筛选：保留|r| > 0.8 且 p < 0.05 的边
4. 构建无向网络：节点=物种，边=显著相关
5. 计算拓扑参数：节点数、边数、平均度、模块化、平均聚类系数、正/负边比例
6. 识别关键物种：Zi-Pi分析
7. 网络可视化：Gephi (Fruchterman-Reingold布局)
8. 稳健性分析：自然连通性、网络效率、临界移除分数

## 效应量
- 网络拓扑参数本身为效应度量
- 关键物种数量和多样性
- 正/负边比例反映合作/竞争强度

## 常见误用 ⚠️
- 将共现关系等同于生态互作（相关性≠因果性）
- 阈值设定过于宽松（|r| < 0.6）导致网络过于密集
- 不做p值校正导致假阳性过多
- 忽略"compositionality"问题（相对丰度数据的伪相关）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 考虑组成性 | SPIEC-EASI / CoNet |
| 需要因果推断 | 局部相似性分析 (LSA) |
| 时序数据 | 动态贝叶斯网络 |
| 大规模数据 | FlashWeave |

## 代码模板
### Python (networkx + scipy)
```python
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import networkx as nx

# 测试数据：10个样本×8个物种
np.random.seed(42)
abundance = pd.DataFrame(np.random.dirichlet(np.ones(8), size=10),
                          columns=[f'Species_{i}' for i in range(8)])

# 计算Spearman相关
corr, pval = spearmanr(abundance, axis=0)

# 构建网络
G = nx.Graph()
species = abundance.columns
for i in range(len(species)):
    G.add_node(species[i])
    for j in range(i+1, len(species)):
        if abs(corr[i,j]) > 0.6 and pval[i,j] < 0.05:
            G.add_edge(species[i], species[j], weight=corr[i,j],
                       sign='positive' if corr[i,j] > 0 else 'negative')

# 拓扑参数
print(f"节点数: {G.number_of_nodes()}")
print(f"边数: {G.number_of_edges()}")
print(f"平均度: {np.mean([d for n,d in G.degree()]):.3f}")
print(f"模块化: {nx.algorithms.community.modularity(G, nx.algorithms.community.greedy_modularity_communities(G)):.3f}")
```

### R (igraph + microeco)
```r
library(igraph)
library(microeco)
# 使用microeco包的network_class
# 详见 microeco 文档: https://github.com/ChiLiubio/microeco
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Deng et al. (2012) BMC Bioinformatics 13:113; Williams et al. (2014)
3. 验证状态: confirmed
