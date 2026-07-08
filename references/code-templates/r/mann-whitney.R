# Mann-Whitney U 检验 — 完整可执行模板
# 包含：前置检验 + 主分析 + 效应量

# ============ 测试数据 ============
df <- data.frame(
  value = c(12, 15, 18, 22, 9, 14, 20, 16, 11, 25,
            5, 8, 7, 10, 6, 9, 4, 11, 8, 7),
  group = rep(c("A", "B"), each = 10)
)

# ============ Step 1: 正态性检验 ============
by(df$value, df$group, \(x) shapiro.test(x))

# ============ Step 2: Mann-Whitney U 检验 ============
# exact = FALSE 使用正态近似（大样本）；correct = TRUE 连续性校正
result <- wilcox.test(value ~ group, data = df, exact = FALSE, correct = TRUE)
print(result)

# ============ Step 3: 效应量 ============
library(effectsize)
rank_biserial(value ~ group, data = df)

# ============ Step 4: 描述统计 ============
by(df$value, df$group, \(x) c(Median = median(x), IQR = IQR(x), n = length(x)))
