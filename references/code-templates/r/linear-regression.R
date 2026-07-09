# 简单线性回归 — 完整可执行模板
# 包含：残差诊断 + 主分析 + 效应量

# ============ 测试数据 ============
set.seed(42)
n <- 30
df <- data.frame(
  x = runif(n, 10, 50),
  y = 2.5 * runif(n, 10, 50) + 10 + rnorm(n, 0, 8)
)

# ============ Step 1: 拟合模型 ============
model <- lm(y ~ x, data = df)
summary(model)

# ============ Step 2: 残差诊断 ============
par(mfrow = c(2, 2))
plot(model)

# ============ Step 3: 正态性检验 ============
shapiro.test(residuals(model))

# ============ Step 4: 异常值检测 ============
cooks.distance(model) |> max() |> print()

# ============ Step 5: 置信区间 ============
confint(model)
