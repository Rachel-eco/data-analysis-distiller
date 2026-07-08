# 多元线性回归 — 完整可执行模板
# 包含：共线性检验 + 模型拟合 + 残差诊断 + 模型选择

# ============ 测试数据 ============
set.seed(42)
n <- 50
df <- data.frame(
  x1 = rnorm(n, 10, 3),
  x2 = rnorm(n, 5, 2),
  x3 = rnorm(n, 20, 5)
)
df$y <- 2.5 + 0.8 * df$x1 + 1.2 * df$x2 + rnorm(n, 0, 2)

# ============ Step 1: 共线性检验 (VIF) ============
model <- lm(y ~ x1 + x2 + x3, data = df)
library(car)
vif_result <- vif(model)
print("=== VIF 检验 ===")
print(vif_result)
if (any(vif_result > 10)) {
  warning("存在严重共线性!")
}

# ============ Step 2: 回归结果 ============
print("=== 回归结果 ===")
summary(model)

# ============ Step 3: 残差诊断 ============
# 正态性检验
shapiro.test(residuals(model))

# 残差诊断图
# par(mfrow = c(2, 2))
# plot(model)

# Breusch-Pagan 方差齐性检验
library(lmtest)
bptest(model)

# ============ Step 4: 异常值检测 ============
cooks_d <- cooks.distance(model)
threshold <- 4 / nrow(df)
outliers <- which(cooks_d > threshold)
if (length(outliers) > 0) {
  cat(sprintf("潜在异常值 (行号): %s\n", paste(outliers, collapse = ", ")))
} else {
  cat("无严重异常值\n")
}

# ============ Step 5: 模型选择 (AIC) ============
# library(MuMIn)
# options(na.action = "na.fail")
# dredge(model)

# 逐步回归（备选）
# step_model <- step(model, direction = "both")
# summary(step_model)

# ============ Step 6: 混合效应模型（如有嵌套结构）============
# library(lme4)
# mixed_model <- lmer(y ~ x1 + x2 + (1|group), data = df)
# summary(mixed_model)
