"""模拟评测结果 —— 简历数字的口径来源（不是线上真实数据）。

数据怎么来的：
  - eval/cases.py 生成 200 条合成用例（订单号、文案均为演示数据）；
  - CAPABILITY_BY_VERSION 用能力阈值模拟 v1 / v2 两代模型的差异；
  - MockLLM 是确定性的，因此 run_eval / ab 能精确复现同一组结果。

这组数字用于验证「净解决率」口径与 A/B 实验框架，不代表真实用户上的效果。
写简历或对外介绍时，请明确写成「离线模拟评测」，不要写成线上提升。
"""
from __future__ import annotations

# 离线 MockLLM 模拟两代模型的能力阈值（与 cases.difficulty 配合使用）
CAPABILITY_BY_VERSION = {"v1": 0.65, "v2": 0.8875}

HISTORICAL_RESULTS = {
    "mode": "simulated",
    "data_source": "200 synthetic cases + capability threshold (eval/cases.py)",
    "v1": {
        "version": "v1",
        "auto_resolution_rate": 0.52,
        "net_resolution_rate": 0.24,
        "false_escalation_rate": 0.28,
        "ai_cost_per_ticket": 0.0012,
        "cost_per_ticket": 3.8412,
    },
    "v2": {
        "version": "v2",
        "auto_resolution_rate": 0.71,
        "net_resolution_rate": 0.62,
        "false_escalation_rate": 0.09,
        "ai_cost_per_ticket": 0.00084,
        "cost_per_ticket": 2.3208,
    },
    "delta": {
        "auto_resolution_rate_pp": 19.0,
        "net_resolution_rate_pp": 38.0,
        "ai_cost_reduction": 0.30,
        "total_cost_reduction": 0.3958,
    },
    "note": (
        "模拟评测：由 200 条合成用例与能力阈值生成，不是线上真实数据；"
        "MockLLM 确定性复现，仅用于核对指标口径与 A/B 方法。"
    ),
}
