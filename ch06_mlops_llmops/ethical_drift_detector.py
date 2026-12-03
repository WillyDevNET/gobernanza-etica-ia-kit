# ch06_mlops_llmops/ethical_drift_detector.py
# Telemetría continua en vivo de deriva de equidad en producción (ISO/IEC 42001 Cláusula 9.1 / NIST MANAGE)

import json
import pandas as pd

def check_production_fairness_drift(
    prod_logs_df: pd.DataFrame,
    group_col: str = "socioeconomic_tier",
    privileged_group: str = "TIER_A",
    unprivileged_group: str = "TIER_C",
    outcome_col: str = "credit_approved",
    min_threshold: float = 0.85,
    early_warning_threshold: float = 0.87
) -> dict:
    priv_df = prod_logs_df[prod_logs_df[group_col] == privileged_group]
    unpriv_df = prod_logs_df[prod_logs_df[group_col] == unprivileged_group]

    priv_rate = float(priv_df[outcome_col].mean()) if len(priv_df) > 0 else 0.0
    unpriv_rate = float(unpriv_df[outcome_col].mean()) if len(unpriv_df) > 0 else 0.0
    disparate_impact = unpriv_rate / priv_rate if priv_rate > 0 else 0.0

    if disparate_impact < min_threshold:
        status = "CRITICAL_DRIFT_ALERT_TRIGGER_AMBER_HITL"
    elif disparate_impact < early_warning_threshold:
        status = "EARLY_WARNING_DRIFT_WATCH"
    else:
        status = "HEALTHY"

    return {
        "metric": "PRODUCTION_DISPARATE_IMPACT",
        "privileged_group": privileged_group,
        "unprivileged_group": unprivileged_group,
        "privileged_approval_rate": round(priv_rate, 4),
        "unprivileged_approval_rate": round(unpriv_rate, 4),
        "disparate_impact_ratio": round(disparate_impact, 4),
        "min_threshold": min_threshold,
        "status": status
    }

if __name__ == "__main__":
    sample_logs = pd.DataFrame({
        "socioeconomic_tier": ["TIER_A"] * 100 + ["TIER_C"] * 100,
        "credit_approved": [1] * 60 + [0] * 40 + [1] * 46 + [0] * 54
    })
    print(json.dumps(check_production_fairness_drift(sample_logs), indent=2))
