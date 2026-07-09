# 卡方独立性检验 — 完整可执行模板
# 包含：期望频数检查 + 主分析 + 效应量

# ============ 测试数据（2×3 列联表） ============
observed <- matrix(c(30, 20, 10,
                     15, 25, 30), nrow = 2, byrow = TRUE)

# ============ Step 1: 卡方检验 ============
result <- chisq.test(observed, correct = FALSE)
print(result)

# ============ Step 2: 期望频数 ============
print(result$expected)

# ============ Step 3: 效应量 ============
vcd::assocstats(observed)

# ============ Step 4: 标准化残差 ============
print(result$stdres)
