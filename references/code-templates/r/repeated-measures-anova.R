# 重复测量方差分析 — 完整可执行模板
# 包含：球形性检验 + 主分析 + 事后比较 + 混合模型替代

# ============ 测试数据 ============
set.seed(42)
n_subjects <- 10
df <- data.frame(
  subject = rep(1:n_subjects, each = 3),
  time = rep(c("T1", "T2", "T3"), n_subjects),
  value = NA
)
for (s in 1:n_subjects) {
  baseline <- rnorm(1, 50, 5)
  for (t in 1:3) {
    idx <- which(df$subject == s & df$time == c("T1", "T2", "T3")[t])
    df$value[idx] <- baseline + (t - 1) * 3 + rnorm(1, 0, 2)
  }
}
df$subject <- factor(df$subject)
df$time <- factor(df$time, levels = c("T1", "T2", "T3"))

cat("数据预览:\n")
print(head(df, 12))

# ============ Step 1: 重复测量 ANOVA (afex) ============
library(afex)
result <- aov_ez(data = df, id = "subject", dv = "value", within = "time")
summary(result)

# afex 自动执行球形性检验并报告 Greenhouse-Geisser 校正

# ============ Step 2: 效应量 ============
library(effectsize)
eta_squared(result)

# ============ Step 3: 事后成对比较 ============
library(emmeans)
emm <- emmeans(result, ~ time)
pairs_result <- pairs(emm, adjust = "bonferroni")
print(pairs_result)

# ============ Step 4: 线性混合效应模型（更灵活的替代）============
library(lme4)
mixed_model <- lmer(value ~ time + (1 | subject), data = df)
summary(mixed_model)

# 混合模型事后比较
library(emmeans)
emm_mixed <- emmeans(mixed_model, ~ time)
pairs(emm_mixed, adjust = "bonferroni")

# ============ Step 5: 描述统计 ============
cat("\n各时间点描述统计:\n")
aggregate(value ~ time, data = df, FUN = function(x) c(M = mean(x), SD = sd(x), n = length(x)))
