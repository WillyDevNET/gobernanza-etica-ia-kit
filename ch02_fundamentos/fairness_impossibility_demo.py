# ch02_fundamentos/fairness_impossibility_demo.py
# Demostración práctica (Chouldechova / Kleinberg et al.):
# Por qué Paridad Demográfica, Igualdad de Oportunidades y Calibración Predictiva
# no pueden satisfacerse simultáneamente cuando las tasas base difieren entre grupos.

import numpy as np
import pandas as pd


def evaluate_group_fairness_tradeoffs(df: pd.DataFrame) -> pd.DataFrame:
    results = []
    for group, gdf in df.groupby("segmento_poblacional"):
        base_rate = gdf["cumplimiento_real"].mean()
        approval_rate = gdf["decision_aprobada"].mean()

        positives = gdf[gdf["cumplimiento_real"] == 1]
        true_positive_rate = positives["decision_aprobada"].mean() if len(positives) > 0 else 0.0

        approved = gdf[gdf["decision_aprobada"] == 1]
        predictive_parity = approved["cumplimiento_real"].mean() if len(approved) > 0 else 0.0

        results.append({
            "Segmento": group,
            "Tasa_Base_Real": round(float(base_rate), 3),
            "Paridad_Demografica (Tasa Aprob.)": round(float(approval_rate), 3),
            "Igualdad_Oportunidades (TPR)": round(float(true_positive_rate), 3),
            "Calibracion_Predictiva (PPV)": round(float(predictive_parity), 3)
        })
    return pd.DataFrame(results)


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    n = 10000
    seg_a = pd.DataFrame({"segmento_poblacional": "URBANO_BANCARIZADO", "score_riesgo": rng.beta(5, 2, n)})
    seg_b = pd.DataFrame({"segmento_poblacional": "RURAL_INDEPENDIENTE", "score_riesgo": rng.beta(3, 3, n)})
    data = pd.concat([seg_a, seg_b], ignore_index=True)
    data["cumplimiento_real"] = rng.binomial(1, data["score_riesgo"])
    data["decision_aprobada"] = (data["score_riesgo"] >= 0.60).astype(int)
    print(evaluate_group_fairness_tradeoffs(data).to_string(index=False))
