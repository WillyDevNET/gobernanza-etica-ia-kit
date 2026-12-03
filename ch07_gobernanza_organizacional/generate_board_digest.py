# ch07_gobernanza_organizacional/generate_board_digest.py
# Consolidador trimestral para Comité de Auditoría y Consejo de Administración (ISO 42001 Cláusula 9.3)

import json
from datetime import datetime, timezone
from typing import List, Dict

def calculate_net_ethical_roi(
    ttm_revenue_gain_usd: float,
    b2b_tcv_enabled_usd: float,
    remediation_savings_usd: float,
    ale_risk_reduction_usd: float,
    total_aims_cost_usd: float
) -> dict:
    if total_aims_cost_usd <= 0:
        raise ValueError("El costo total del AIMS debe ser mayor a cero.")

    total_benefits = (
        ttm_revenue_gain_usd
        + b2b_tcv_enabled_usd
        + remediation_savings_usd
        + ale_risk_reduction_usd
    )
    net_benefit = total_benefits - total_aims_cost_usd
    roi_pct = (net_benefit / total_aims_cost_usd) * 100.0

    return {
        "total_quantified_value_usd": round(total_benefits, 2),
        "total_aims_investment_usd": round(total_aims_cost_usd, 2),
        "net_financial_benefit_usd": round(net_benefit, 2),
        "net_ethical_roi_pct": round(roi_pct, 1)
    }

def generate_quarterly_board_digest(
    organization: str,
    quarter: str,
    portfolio_summary: Dict,
    kri_alerts: List[Dict],
    roi_inputs: Dict
) -> dict:
    roi_metrics = calculate_net_ethical_roi(**roi_inputs)
    overall_board_status = "GREEN_COMPLIANT" if len(kri_alerts) == 0 else "AMBER_ACTION_REQUIRED"

    return {
        "report_title": f"Reporte Trimestral de Gobernanza y Riesgos de IA — {quarter}",
        "organization": organization,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "executive_status": overall_board_status,
        "block_1_portfolio_exposure": portfolio_summary,
        "block_2_regulatory_alignment": {
            "iso_42001_readiness": "CERTIFICATION_READY_Q4",
            "eu_ai_act_high_risk_controls": "ACTIVE",
            "latam_accountability_compliance": "VERIFIED_WORM_LOGS"
        },
        "block_3_critical_kris_and_incidents": {
            "active_kri_breaches_count": len(kri_alerts),
            "alerts_detail": kri_alerts
        },
        "block_4_ethical_roi_balance": roi_metrics,
        "block_5_board_decisions_requested": [
            "Ratificar umbral mínimo de Disparate Impact >= 0.85 para crédito y triaje clínico.",
            "Aprobar presupuesto Q3 para enrutamiento Frugal AI (SLMs) y Red Teaming continuo."
        ]
    }

if __name__ == "__main__":
    digest = generate_quarterly_board_digest(
        organization="Grupo Financiero, Salud y Telco LatAm",
        quarter="2026-Q4",
        portfolio_summary={"total_systems": 34, "level_3_high_risk": 9, "shadow_ai_unowned": 0},
        kri_alerts=[],
        roi_inputs={
            "ttm_revenue_gain_usd": 420000.0,
            "b2b_tcv_enabled_usd": 850000.0,
            "remediation_savings_usd": 680000.0,
            "ale_risk_reduction_usd": 510000.0,
            "total_aims_cost_usd": 490000.0
        }
    )
    print(json.dumps(digest, indent=2, ensure_ascii=False))
