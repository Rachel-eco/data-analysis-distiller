# 独立样本 t 检验 — 完整可执行模板
# 包含：前置检验 + 主分析 + 效应量

# ============ 测试数据 ============
df <- data.frame(
  value = c(23.1, 25.4, 22.8, 24.6, 26.2, 23.9, 25.1, 24.3, 22.5, 25.8,
            20.3, 19.8, 21.2, 18.9, 20.6, 19.4, 21.8, 20.1, 19.2, 20.9),
  group = rep(c("A", "B"), each = 10)
)

# ============ Step 1: 正态性检验 ============
by(df$value, df$group, \(x) shapiro.test(x))

# ============ Step 2: 方差齐性检验 ============
car::leveneTest(value ~ group, data = df)

# ============ Step 3: t 检验 ============
# 方差齐: var.equal = TRUE; Welch校正: var.equal = FALSE
result <- t.test(value ~ group, data = df, var.equal = TRUE)
print(result)

# ============ Step 4: 效应量 ============
effectsize::cohens_d(value ~ group, data = df)
