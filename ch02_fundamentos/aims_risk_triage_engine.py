# ch04_aims_y_empresas_medianas/aims_risk_triage_engine.py
# Motor automatizado de Triaje Rápido AIMS (ISO/IEC 42001 / EU AI Act / NIST AI RMF)

from dataclasses import dataclass
import json


@dataclass
class AIInitiativeTriageInput:
    initiative_name: str
    sector: str
    business_owner: str
    uses_prohibited_practice: bool
    impacts_essential_access_or_rights: bool
    interacts_with_external_users_or_genai: bool
    autonomous_execution_without_human: bool
    processes_sensitive_or_minors_data: bool
    uses_biometrics_or_continuous_geo: bool = False


def classify_aims_risk_tier(req: AIInitiativeTriageInput) -> dict:
    if not req.business_owner or "@" not in req.business_owner:
        return {
            "status": "REJECTED_MISSING_OWNER",
            "reason": "Todo sistema requiere un Business Owner nominal con correo corporativo."
        }

    if req.uses_prohibited_practice:
        return {
            "initiative": req.initiative_name,
            "tier": "LEVEL_4_PROHIBITED",
            "gate_action": "HARD_VETO_BLOCKED"
        }

    if (
        req.impacts_essential_access_or_rights
        or req.processes_sensitive_or_minors_data
        or req.uses_biometrics_or_continuous_geo
        or (req.autonomous_execution_without_human and req.sector in {"Banca", "Salud", "Telcos", "RRHH"})
    ):
        return {
            "initiative": req.initiative_name,
            "tier": "LEVEL_3_HIGH_RISK",
            "gate_action": "RIGOROUS_GOVERNANCE_EXEC_COMMITTEE",
            "required_artifacts": [
                "AIA/FRIA",
                "DataSheet + Proxy Audit (NMI<=0.15)",
                "Fairness DI>=0.85 + Counterfactual XAI",
                "Adversarial Red Teaming + HITL",
                "WORM Logs + Kill-Switch (<60s)"
            ]
        }

    if req.interacts_with_external_users_or_genai:
        return {
            "initiative": req.initiative_name,
            "tier": "LEVEL_2_LIMITED_RISK",
            "gate_action": "STANDARD_GOVERNANCE_GUARDRAILS"
        }

    return {
        "initiative": req.initiative_name,
        "tier": "LEVEL_1_MINIMAL_RISK",
        "gate_action": "FAST_TRACK_APPROVED"
    }


if __name__ == "__main__":
    sample_req = AIInitiativeTriageInput(
        initiative_name="Motor Scoring Microcrédito Digital",
        sector="Banca",
        business_owner="vp.credito@banco.latam",
        uses_prohibited_practice=False,
        impacts_essential_access_or_rights=True,
        interacts_with_external_users_or_genai=True,
        autonomous_execution_without_human=True,
        processes_sensitive_or_minors_data=False,
        uses_biometrics_or_continuous_geo=False
    )
    print(json.dumps(classify_aims_risk_tier(sample_req), indent=2, ensure_ascii=False))
