# ch08_casos_forenses/bank_proxy_and_counterfactual_audit.py
# Corrección Caso 1 (Banca): Detección y purga iterativa de variables proxy (NMI)

import sys
import json
import numpy as np
import pandas as pd
from sklearn.metrics import mutual_info_score

def detect_and_purge_proxy_features(
    df: pd.DataFrame,
    candidate_features: list,
    protected_proxy_ref: str = "socioeconomic_stratum",
    max_allowed_nmi: float = 0.15
) -> dict:
    flagged_proxies = {}
    approved_features = []
    ref_series = df[protected_proxy_ref].astype(str)

    probs = ref_series.value_counts(normalize=True)
    h_ref = -np.sum(probs * np.log(probs + 1e-12))

    for feat in candidate_features:
        if feat == protected_proxy_ref or feat not in df.columns:
            continue
        feat_series = (
            pd.qcut(df[feat], q=5, duplicates="drop").astype(str)
            if pd.api.types.is_numeric_dtype(df[feat])
            else df[feat].astype(str)
        )
        mi = mutual_info_score(ref_series, feat_series)
        nmi = mi / h_ref if h_ref > 0 else 0.0

        if nmi > max_allowed_nmi:
            flagged_proxies[feat] = round(float(nmi), 4)
        else:
            approved_features.append(feat)

    return {
        "gate_passed": len(flagged_proxies) == 0,
        "max_allowed_nmi": max_allowed_nmi,
        "flagged_proxy_features": flagged_proxies,
        "approved_clean_features": approved_features
    }

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    n = 1000
    stratum = rng.choice(["STRATUM_1_LOW", "STRATUM_3_MID", "STRATUM_6_HIGH"], size=n)
    device_tier = np.where(stratum == "STRATUM_6_HIGH", "IOS_PRO", np.where(stratum == "STRATUM_3_MID", "ANDROID_MID", "ANDROID_ENTRY"))
    cashflow = rng.normal(2500, 600, size=n)

    sample_df = pd.DataFrame({
        "socioeconomic_stratum": stratum,
        "device_model_price_tier": device_tier,
        "verified_monthly_cashflow": cashflow
    })

    audit = detect_and_purge_proxy_features(
        sample_df,
        candidate_features=["device_model_price_tier", "verified_monthly_cashflow"]
    )
    print(json.dumps(audit, indent=2, ensure_ascii=False))
    if "--strict-gate" in sys.argv and not audit["gate_passed"]:
        sys.exit(1)
