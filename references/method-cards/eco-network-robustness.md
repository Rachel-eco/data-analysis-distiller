---
method_id: eco-network-robustness
name_cn: 网络稳健性分析
name_en: Network Robustness Analysis
category: [生态专用, 群落分析]
sub_category: 网络分析
tags: [网络稳健性, 自然连通性, 网络效率, 临界移除, 抗干扰]
added_from: "Mo et al. (2025) Prescribed Burning Enhances the Stability of Soil Bacterial Co-Occurrence Networks. Microorganisms 13, 2070"
added_date: 2026-07-08
confidence: confirmed
---

## 适用场景
- 评估微生物共现网络在干扰下的稳定性和恢复力
- 比较不同处理（如火烧vs未烧）下网络对物种移除的响应
- 生态学典型场景：比较火烧和未烧样地细菌网络的自然连通性、网络效率和临界移除分数

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 已构建的共现网络 |
| 网络类型 | 无向/有向网络均可 |
| 移除策略 | 随机移除、按度移除、按强度移除等 |

## 前置检验
1. 确认网络已构建且连通
2. 选择移除策略（edge_rand, edge_strong, node_rand, node_degree_high等）
3. 确定移除比例范围（通常0%-100%）

## 执行步骤
1. 计算初始网络指标：自然连通性、网络效率
2. 按选定策略逐步移除节点/边（每次移除一定比例）
3. 每步移除后重新计算网络指标
4. 绘制指标随移除比例变化的衰减曲线
5. 确定临界移除分数（渗流阈值）：网络崩溃时的移除比例
6. 比较不同处理组的稳健性指标
7. 报告：自然连通性均值、网络效率、临界移除分数、衰减曲线

## 效应量
- 自然连通性：越高网络越稳定
- 网络效率：反映种群间协同效率
- 临界移除分数：越大网络越抗干扰

## 常见误用 ⚠️
- 仅使用一种移除策略（应比较随机和定向移除）
- 不报告渗流阈值
- 将网络稳健性等同于群落稳健性（网络仅反映互作结构）
- 不做重复模拟（随机移除需多次重复取均值）

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 需要更全面的稳定性评估 | 结合Zi-Pi分析和线性回归 |
| 时序网络 | 动态网络分析 |
| 需要功能层面的稳定性 | 功能冗余度分析 |

## 代码模板
### Python (networkx + numpy)
```python
import numpy as np
import networkx as nx

def network_robustness(G, strategy='node_rand', steps=20, replicates=10):
    """计算网络稳健性：逐步移除节点并追踪自然连通性"""
    n = G.number_of_nodes()
    results = []
    
    for rep in range(replicates):
        G_copy = G.copy()
        nodes = list(G_copy.nodes())
        if strategy == 'node_rand':
            np.random.shuffle(nodes)
        
        connectivity = []
        for i in range(steps):
            frac = i / steps
            # 移除前计算自然连通性（用最大特征值近似）
            if G_copy.number_of_nodes() > 0 and nx.is_connected(G_copy):
                eigenvalues = nx.linalg.adjacency_spectrum(G_copy)
                lambda_max = max(eigenvalues.real)
                connectivity.append(lambda_max / n)
            else:
                connectivity.append(0)
            
            # 移除节点
            n_remove = max(1, n // steps)
            for _ in range(min(n_remove, G_copy.number_of_nodes())):
                if nodes:
                    node = nodes.pop(0)
                    if node in G_copy:
                        G_copy.remove_node(node)
        
        results.append(connectivity)
    
    return np.mean(results, axis=0)

# 测试
G = nx.karate_club_graph()
robustness = network_robustness(G)
print("稳健性曲线:", robustness)
```

### R (microeco + meconetcomp)
```r
library(microeco)
library(meconetcomp)
# 使用meconetcomp包的cal_network_attr和cal_module功能
# 详见: https://github.com/ChiLiubio/meconetcomp
```

## 参考文献
1. 原始论文: Mo et al. (2025) Microorganisms 13, 2070
2. 方法教材: Yuan et al. (2021) Nat Clim Change 11:343-348; Deng et al. (2012)
3. 验证状态: confirmed
