# ch03_arquitectura/counterfactual_xai_explainer.py
# Traduce contribuciones matemáticas SHAP locales en orientación accionable para el usuario final

from typing import Dict, List, Optional
import json

FEATURE_TRANSLATION_CATALOG = {
    "debt_to_income_ratio": {
        "label": "Relación cuota/ingreso mensual",
        "actionable_template": "Reducir sus compromisos financieros mensuales por debajo del {target}% (actualmente {current}%)."
    },
    "verified_cashflow_months": {
        "label": "Antigüedad de ingresos verificables",
        "actionable_template": "Acumular al menos {target} meses continuos de movimientos verificables (actualmente registra {current} meses)."
    },
    "recent_credit_inquiries_6m": {
        "label": "Consultas recientes de crédito (últimos 6 meses)",
        "actionable_template": "Evitar nuevas solicitudes de crédito durante los próximos 90 días para estabilizar su perfil."
    }
}


def build_human_counterfactual_explanation(
    applicant_features: Dict[str, Optional[float]],
    shap_values: Dict[str, float],
    policy_targets: Dict[str, Optional[float]],
    top_k: int = 2
) -> dict:
    negative_drivers = sorted(
        [(feat, val) for feat, val in shap_values.items() if val < 0 and feat in FEATURE_TRANSLATION_CATALOG],
        key=lambda x: x[1]
    )[:top_k]

    reasons_for_user: List[str] = []
    for feat, _ in negative_drivers:
        meta = FEATURE_TRANSLATION_CATALOG[feat]
        current_val = applicant_features.get(feat)
        target_val = policy_targets.get(feat)
        if current_val is None or target_val is None:
            reasons_for_user.append(
                f"Revisar y fortalecer el indicador '{meta['label']}' conforme a las políticas de riesgo vigentes."
            )
            continue
        reasons_for_user.append(
            meta["actionable_template"].format(current=current_val, target=target_val)
        )

    return {
        "decision_status": "RECHAZO_CON_ORIENTACION_ACCIONABLE",
        "human_readable_summary": "Su solicitud no fue aprobada en este momento. Puede calificar si realiza los siguientes ajustes:",
        "actionable_steps": reasons_for_user,
        "appeal_channel": "Solicitar revisión por analista humano en la app o llamando a la línea de atención."
    }


if __name__ == "__main__":
    sample_applicant = {"debt_to_income_ratio": 48, "verified_cashflow_months": 3, "recent_credit_inquiries_6m": 5}
    sample_shap = {"debt_to_income_ratio": -0.29, "verified_cashflow_months": -0.18, "recent_credit_inquiries_6m": -0.07}
    targets = {"debt_to_income_ratio": 35, "verified_cashflow_months": 6, "recent_credit_inquiries_6m": 2}
    print(json.dumps(build_human_counterfactual_explanation(sample_applicant, sample_shap, targets), indent=2, ensure_ascii=False))
