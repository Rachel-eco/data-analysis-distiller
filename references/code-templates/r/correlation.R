# Pearson 相关分析 — 完整可执行模板
# 包含：前置检验 + 主分析 + 置信区间 + 非参数替代

# ============ 测试数据 ============
df <- data.frame(
  x = c(15.2, 18.6, 12.8, 22.1, 16.5, 19.3, 14.7, 20.9, 17.4, 13.6,
        21.3, 16.8, 18.1, 23.5, 15.9),
  y = c(8.3, 10.5, 6.2, 12.8, 9.1, 11.2, 7.6, 13.1, 9.8, 7.0,
        12.4, 9.3, 10.1, 14.2, 8.7)
)

# ============ Step 1: 正态性检验 ============
shapiro.test(df$x)
shapiro.test(df$y)

# ============ Step 2: Pearson 相关分析 ============
cor_result <- cor.test(df$x, df$y, method = "pearson")
print(cor_result)

# 决定系数
cat(sprintf("R² = %.4f\n", cor_result$estimate^2))

# ============ Step 3: Spearman 秩相关（非参数替代）============
cor_test_sp <- cor.test(df$x, df$y, method = "spearman")
print(cor_test_sp)

# ============ Step 4: 偏相关（控制 z 变量时取消注释）============
# library(ppcor)
# pcor.test(df$x, df$y, df$z)

# ============ Step 5: 可视化 ============
# plot(df$x, df$y, pch = 16, xlab = "X", ylab = "Y",
#      main = sprintf("r = %.3f, p = %.4f", cor_result$estimate, cor_result$p.value))
# abline(lm(y ~ x, data = df), col = "red")
