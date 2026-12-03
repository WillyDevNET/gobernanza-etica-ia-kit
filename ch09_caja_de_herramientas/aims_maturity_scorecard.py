# ch09_caja_de_herramientas/aims_maturity_scorecard.py
# Calculadora Ejecutiva de Madurez AIMS (ISO/IEC 42001 / NIST AI RMF)

from typing import Dict
import json

DOMAIN_WEIGHTS = {
    "1_strategy_and_raci": 0.15,
    "2_inventory_and_triage": 0.15,
    "3_data_and_privacy": 0.20,
    "4_fairness_and_xai": 0.15,
    "5_ethical_mlops_cicd": 0.15,
    "6_security_and_killswitch": 0.10,
    "7_live_monitoring_and_worm_audit": 0.10
}

def calculate_aims_maturity(domain_scores: Dict[str, int], target_level: float = 4.0) -> dict:
    if set(domain_scores.keys()) != set(DOMAIN_WEIGHTS.keys()):
        raise ValueError("Faltan dominios obligatorios en la evaluación.")

    if any(not isinstance(v, (int, float)) or not (1 <= v <= 5) for v in domain_scores.values()):
        raise ValueError("Todos los puntajes de dominio deben estar en una escala de 1 a 5.")

    weighted_score = sum(domain_scores[k] * DOMAIN_WEIGHTS[k] for k in DOMAIN_WEIGHTS)
    min_domain = min(domain_scores, key=domain_scores.get)
    gaps = {k: round(target_level - v, 1) for k, v in domain_scores.items() if v < target_level}

    # Para certificar ISO/IEC 42001 ningún dominio puede estar por debajo de Nivel 3
    iso42001_ready = (weighted_score >= 3.5) and (min(domain_scores.values()) >= 3)

    if weighted_score < 2.0:
        stage = "ETAPA_1_EXPOSICION_ALTA (Requiere contención inmediata)"
    elif weighted_score < 3.0:
        stage = "ETAPA_2_FUNDACIONES_DOCUMENTALES (Riesgo de teatro de cumplimiento)"
    elif weighted_score < 4.0:
        stage = "ETAPA_3_GOBERNANZA_ESTANDARIZADA (Apta para preparación ISO 42001)"
    else:
        stage = "ETAPA_4_GOVERNANCE_AS_CODE_MADURO (Liderazgo sectorial)"

    return {
        "overall_maturity_index": round(weighted_score, 2),
        "target_maturity_index": target_level,
        "maturity_stage": stage,
        "iso_42001_certification_ready": iso42001_ready,
        "weakest_link_domain": {min_domain: domain_scores[min_domain]},
        "priority_remediation_gaps": gaps
    }


if __name__ == "__main__":
    evaluacion_q1_banco = {
        "1_strategy_and_raci": 3,
        "2_inventory_and_triage": 3,
        "3_data_and_privacy": 4,
        "4_fairness_and_xai": 3,
        "5_ethical_mlops_cicd": 2,
        "6_security_and_killswitch": 3,
        "7_live_monitoring_and_worm_audit": 2
    }
    print(json.dumps(calculate_aims_maturity(evaluacion_q1_banco), indent=2, ensure_ascii=False))
