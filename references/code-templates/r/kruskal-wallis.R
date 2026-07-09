# Kruskal-Wallis 检验 — 完整可执行模板
# 包含：前置检验 + 主分析 + 效应量 + 事后比较

# ============ 测试数据 ============
df <- data.frame(
  value = c(23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3,
            18.3, 19.8, 17.2, 20.1, 18.6, 19.4, 17.8, 20.5,
            15.2, 14.8, 16.3, 13.9, 15.6, 14.2, 16.1, 13.5),
  group = rep(c("A", "B", "C"), each = 8)
)

# ============ Step 1: 正态性检验 ============
by(df$value, df$group, \(x) shapiro.test(x))

# ============ Step 2: Kruskal-Wallis 检验 ============
result <- kruskal.test(value ~ group, data = df)
print(result)

# ============ Step 3: 效应量 ============
library(effectsize)
eta_squared(result)

# ============ Step 4: 事后比较 (Dunn 检验) ============
if (result$p.value < 0.05) {
  library(FSA)
  dunn_result <- dunnTest(value ~ group, data = df, method = "bonferroni")
  print(dunn_result)
}

# ============ Step 5: 描述统计 ============
by(df$value, df$group, \(x) c(Median = median(x), IQR = IQR(x), n = length(x)))
