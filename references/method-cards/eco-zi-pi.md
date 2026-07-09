---
method_id: eco-zi-pi
name_cn: Zi-Pi 关键物种识别
name_en: Zi-Pi Keystone Taxa Identification
category: [生态专用, 群落分析]
sub_category: 网络分析
tags: [关键物种, 网络模块, 模块连接度, 超级节点, 网络枢纽]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 在共现网络中识别关键物种（keystone taxa）
- 基于物种在模块内和模块间的连接度分类其网络角色
- 生态学典型场景：识别火烧后维持细菌网络稳定的关键分类群（如Candidatus_Udaeobacter）

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 已构建的共现网络（含模块划分） |
| 网络类型 | 无向网络，已计算模块化分组 |
| 模块划分 | 需先进行模块检测（如Louvain/Walktrap算法） |

## 前置检验
1. 确认网络已构建且模块化分组已完成
2. 检查网络连通性（是否为连通图）

## 执行步骤
1. 对网络进行模块检测（如Fast Greedy、Louvain算法）
2. 对每个节点计算：
   - Zi（模块内连接度）：Zi = (ki - k̄_i) / σ_ki
   - Pi（模块间连接度）：Pi = (ci - c̄_i) / σ_ci
3. 根据阈值分类节点角色：
   - Zi > 2 且 Pi > 0.5 → Network hubs（网络枢纽）
   - Zi > 2 且 Pi ≤ 0.5 → Module hubs（模块枢纽）
   - Zi ≤ 2 且 Pi > 0.5 → Connectors（连接器）
   - Zi ≤ 2 且 Pi ≤ 0.5 → Peripherals（外围节点）
4. 关键物种 = Network hubs + Module hubs + Connectors
5. 可视化：Zi-Pi散点图，标注各区域

## 效应量
- Zi和Pi值本身为节点角色的度量
- 关键物种数量和多样性反映网络对干扰的脆弱性

## 常见误用 ⚠️
- 将所有高连接度节点视为关键物种（需区分模块内/间连接）
- 阈值(Zi>2, Pi>0.5)不根据数据特征调整
- 忽略外围节点（可能包含重要的条件性关键物种）
- 不报告模块检测算法（不同算法结果可能不同）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需要更定量的关键性度量 | 网络中心性指标（betweenness, closeness） |
| 评估物种移除影响 | 稳健性分析（逐步移除节点） |
| 有功能信息 | 功能冗余度分析 |

## 代码模板
### Python (networkx)
```python
import numpy as np
import networkx as nx

# 构建测试网络
G = nx.karate_club_graph()
communities = nx.algorithms.community.greedy_modularity_communities(G)

# 计算Zi和Pi
def calc_zi_pi(G, communities):
    node_roles = {}
    comm_map = {}
    for i, comm in enumerate(communities):
        for node in comm:
            comm_map[node] = i
    
    for node in G.nodes():
        neighbors = list(G.neighbors(node))
        ki = sum(1 for n in neighbors if comm_map.get(n) == comm_map[node])  # 模块内度
        ci = sum(1 for n in neighbors if comm_map.get(n) != comm_map[node])  # 模块间度
        node_roles[node] = {'Zi_approx': ki, 'Pi_approx': ci}
    return node_roles

roles = calc_zi_pi(G, communities)
for node, role in sorted(roles.items(), key=lambda x: x[1]['Zi_approx'], reverse=True)[:5]:
    print(f"节点{node}: Zi≈{role['Zi_approx']}, Pi≈{role['Pi_approx']}")
```

### R (igraph + microeco)
```r
library(igraph)
G <- graph.famous("Zachary")
c <- cluster_fast_greedy(G)
membership(c)
# microeco包的cal_module功能可直接计算Zi-Pi
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Shi et al. (2016) mBio 7:e01227-16; Deng et al. (2012) BMC Bioinformatics 13:113
3. 验证状态: confirmed
