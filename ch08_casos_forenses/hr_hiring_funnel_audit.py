# ch08_casos_forenses/hr_hiring_funnel_audit.py
# Corrección Caso 4 (RRHH): Auditoría de impacto adverso por etapa (EU AI Act Anexo III / IEEE 7003)

import json
import numpy as np
import pandas as pd


def audit_hiring_funnel_fairness(
    candidates_df: pd.DataFrame,
    stage_col: str = "passed_ai_screening",
    protected_col: str = "gender",
    reference_group: str = "MALE",
    min_impact_ratio: float = 0.85
) -> dict:
    """
    Evalúa la Relación de Impacto Adverso (Disparate Impact Ratio) en etapas automatizadas de selección.
    """
    selection_rates = candidates_df.groupby(protected_col)[stage_col].mean().to_dict()
    ref_rate = selection_rates.get(reference_group, 0.0)
    audit_results = {
        "stage_audited": stage_col,
        "reference_group": reference_group,
        "reference_selection_rate": round(float(ref_rate), 4),
        "min_required_impact_ratio": min_impact_ratio,
        "groups": {}
    }
    breach_detected = False

    for group, rate in selection_rates.items():
        if group == reference_group:
            continue
        impact_ratio = rate / ref_rate if ref_rate > 0 else 0.0
        compliant = impact_ratio >= min_impact_ratio
        if not compliant:
            breach_detected = True
        audit_results["groups"][group] = {
            "selection_rate": round(float(rate), 4),
            "disparate_impact_ratio": round(float(impact_ratio), 4),
            "status": "COMPLIANT" if compliant else "ADVERSE_IMPACT_BREACH"
        }

    audit_results["overall_gate_passed"] = not breach_detected
    return audit_results


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    df_postulantes = pd.DataFrame({
        "gender": ["MALE"] * 600 + ["FEMALE"] * 400,
        "passed_ai_screening": np.concatenate([
            rng.binomial(1, 0.42, 600),
            rng.binomial(1, 0.14, 400)  # Sesgo histórico simulado (DI ~ 0.33)
        ])
    })
    resultado = audit_hiring_funnel_fairness(df_postulantes)
    print(json.dumps(resultado, indent=2, ensure_ascii=False))
