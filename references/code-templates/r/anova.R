# 单因素方差分析 — 完整可执行模板
# 包含：前置检验 + 主分析 + 事后比较 + 效应量

# ============ 测试数据 ============
set.seed(42)
df <- data.frame(
  value = c(rnorm(15, 25, 3), rnorm(15, 22, 3), rnorm(15, 28, 3)),
  group = rep(c("A", "B", "C"), each = 15)
)

# ============ Step 1: 正态性检验（残差） ============
model <- aov(value ~ group, data = df)
shapiro.test(residuals(model))

# ============ Step 2: 方差齐性检验 ============
car::leveneTest(value ~ group, data = df)

# ============ Step 3: ANOVA ============
summary(model)

# ============ Step 4: 效应量 ============
effectsize::eta_squared(model)

# ============ Step 5: 事后比较 ============
TukeyHSD(model)
