---
method_id: index-ndvi
name_cn: 归一化植被指数
name_en: Normalized Difference Vegetation Index (NDVI)
category: [描述指数, 环境指数]
sub_category: 遥感植被指数
tags: [NDVI, 遥感, 植被覆盖, 近红外, 红光, 描述性计算]
added_from: "Rouse et al. (1974) Monitoring the vernal advancement and retrogradation"
added_date: 2026-07-09
confidence: confirmed
---

## 适用场景
- 量化地表植被覆盖度和生长活力
- 遥感监测植被动态变化（季节/年际）
- 生态学典型场景：大尺度植被覆盖制图、土地利用变化监测、NPP估算

## 公式

```
NDVI = (NIR - RED) / (NIR + RED)
```
其中 NIR = 近红外波段反射率，RED = 红光波段反射率

## 数据要求
| 要求 | 说明 |
|------|------|
| 输入数据 | 多光谱遥感影像（至少含NIR和RED波段） |
| 数据类型 | 反射率（0-1）或DN值（需先辐射定标） |
| 预处理 | 辐射定标 → 大气校正 → 云掩膜 |

## 前置检验
1. 确认波段对应正确（NIR和RED不可颠倒）
2. 检查反射率范围（应为0-1，若为DN值需先定标）
3. 去除云和阴影像元

## 执行步骤
1. 读取NIR和RED波段
2. 计算 NDVI = (NIR - RED) / (NIR + RED)
3. 处理除零：NIR + RED = 0 时 NDVI = 0（水体/阴影）
4. 可选：计算时间序列NDVI、最大值合成(MVC)
5. 可视化：NDVI伪彩色图、时间序列曲线

## 值域与解释
- NDVI 范围：[-1, 1]
- NDVI < 0：水体、云、雪
- 0 < NDVI < 0.1：裸土、岩石
- 0.1 < NDVI < 0.3：稀疏植被（草地/灌丛）
- 0.3 < NDVI < 0.6：中等植被（农田/疏林）
- NDVI > 0.6：茂密植被（密林）

## 常见误用 ⚠️
- 波段对应错误（不同卫星NIR/RED波段号不同）
- 未做大气校正直接计算
- 忽略传感器差异（Landsat vs MODIS NDVI不可直接比较）
- 对云像元计算NDVI

## 替代方法
| 条件 | 替代方法 |
|------|---------|
| 大气影响严重 | EVI (Enhanced Vegetation Index) |
| 土壤背景明显 | SAVI (Soil-Adjusted Vegetation Index) |
| 饱和问题(密林) | EVI2 或 NDWI |

## 代码模板
### Python (numpy)
```python
import numpy as np

# 模拟NIR和RED波段反射率
NIR = np.array([[0.45, 0.50, 0.30],
                [0.60, 0.15, 0.05]])
RED = np.array([[0.08, 0.12, 0.20],
                [0.10, 0.15, 0.05]])

def calc_ndvi(nir, red):
    """计算NDVI"""
    denom = nir + red
    ndvi = np.where(denom > 0, (nir - red) / denom, 0)
    return ndvi

ndvi = calc_ndvi(NIR, RED)
print("NDVI:")
print(np.round(ndvi, 3))
print(f"\n均值: {ndvi.mean():.3f}")
print(f"植被像元(>0.1)比例: {(ndvi > 0.1).mean():.1%}")
```

### R (raster/terra)
```r
# library(terra)
# nir <- rast("NIR.tif")
# red <- rast("RED.tif")
# ndvi <- (nir - red) / (nir + red)

# 简单演示
NIR <- matrix(c(0.45,0.50,0.30, 0.60,0.15,0.05), nrow=2)
RED <- matrix(c(0.08,0.12,0.20, 0.10,0.15,0.05), nrow=2)
NDVI <- (NIR - RED) / (NIR + RED)
print(round(NDVI, 3))
```

## 参考文献
1. 原始论文: Rouse et al. (1974) Monitoring the vernal advancement and retrogradation of natural vegetation. NASA/GSFC Type III Final Report
2. 综述: Tucker (1979) Red and photographic infrared linear combinations for monitoring vegetation. Remote Sensing of Environment 8:127-150
3. 验证状态: confirmed
