# 逻辑回归（二项）— 完整可执行模板
# 包含：模型拟合 + OR值 + AUC

# ============ 测试数据 ============
set.seed(42)
n <- 100
df <- data.frame(
  x1 = rnorm(n),
  x2 = rnorm(n)
)
logit <- -1 + 2*df$x1 + 1.5*df$x2
prob <- 1 / (1 + exp(-logit))
df$y <- rbinom(n, 1, prob)

# ============ Step 1: 拟合逻辑回归 ============
model <- glm(y ~ x1 + x2, data = df, family = binomial)
summary(model)

# ============ Step 2: OR 值和 95% CI ============
exp(cbind(OR = coef(model), confint(model)))

# ============ Step 3: AUC ============
pROC::roc(df$y, fitted(model)) |> print()
