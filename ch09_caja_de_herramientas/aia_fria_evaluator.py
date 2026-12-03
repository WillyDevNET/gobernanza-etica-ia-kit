# ch09_caja_de_herramientas/aia_fria_evaluator.py
# Motor automatizado de Evaluación de Impacto Algorítmico (ISO/IEC 42005 / EU AI Act Art. 27)

from dataclasses import dataclass
from typing import List, Dict
import json

PROHIBITED_USE_CASES = {
    "WORKPLACE_EMOTION_RECOGNITION",
    "SOCIAL_SCORING",
    "REALTIME_PUBLIC_BIOMETRIC_SURVEILLANCE",
    "SUBLIMINAL_MANIPULATION_MINORS"
}

@dataclass
class AlgorithmicImpactAssessment:
    system_id: str
    system_name: str
    sector: str  # "Banca", "Salud", "Telecomunicaciones", "RRHH", "Sector Público"
    business_owner: str
    use_case_flags: List[str]
    scores: Dict[str, int]  # Valores enteros de 1 a 5 para las 6 dimensiones

    def evaluate(self) -> dict:
        prohibited_hits = set(self.use_case_flags).intersection(PROHIBITED_USE_CASES)
        if prohibited_hits:
            return {
                "system_id": self.system_id,
                "system_name": self.system_name,
                "risk_tier": "LEVEL_4_PROHIBITED",
                "decision": "HARD_VETO_BLOCKED",
                "reason": f"Caso de uso prohibido detectado: {', '.join(sorted(prohibited_hits))}",
                "mandatory_controls": []
            }

        expected_dims = {
            "rights_impact",
            "subject_vulnerability",
            "autonomy_reversibility",
            "data_sensitivity",
            "technical_opacity",
            "systemic_scale"
        }

        if set(self.scores.keys()) != expected_dims or any(
            not isinstance(v, int) or not (1 <= v <= 5) for v in self.scores.values()
        ):
            raise ValueError("Las 6 dimensiones deben tener puntajes enteros exactos entre 1 y 5.")

        total_score = sum(self.scores.values())
        mandatory_controls = ["CENTRAL_AI_REGISTRY", "ACCEPTABLE_USE_POLICY"]

        if total_score <= 11:
            tier = "LEVEL_1_MINIMAL_RISK"
            mandatory_controls.extend(["BASIC_DATASHEET"])
        elif total_score <= 19:
            tier = "LEVEL_2_LIMITED_RISK"
            mandatory_controls.extend([
                "AI_USER_DISCLOSURE",
                "INPUT_OUTPUT_GUARDRAILS",
                "SIMPLIFIED_SYSTEM_CARD"
            ])
        else:
            tier = "LEVEL_3_HIGH_RISK"
            mandatory_controls.extend([
                "EXEC_AI_COMMITTEE_APPROVAL",
                "STRATIFIED_FAIRNESS_AUDIT_DI_085",
                "LOCAL_EXPLAINABILITY_SHAP_COUNTERFACTUAL",
                "ADVERSARIAL_RED_TEAMING",
                "HUMAN_IN_THE_LOOP_UX",
                "WORM_IMMUTABLE_AUDIT_LOGS",
                "KILL_SWITCH_CIRCUIT_BREAKER"
            ])

        if self.scores["subject_vulnerability"] >= 4:
            mandatory_controls.append("CHILD_AND_VULNERABLE_PROTECTION_PROFILE_IEEE2089")

        return {
            "system_id": self.system_id,
            "system_name": self.system_name,
            "sector": self.sector,
            "business_owner": self.business_owner,
            "total_score": total_score,
            "risk_tier": tier,
            "decision": "APPROVED_TO_PROCEED_WITH_CONTROLS",
            "mandatory_controls": mandatory_controls
        }


if __name__ == "__main__":
    telco_retention_bot = AlgorithmicImpactAssessment(
        system_id="TELCO-WHATSAPP-RETENTION-01",
        system_name="Agente Conversacional de Retención y Ofertas Móviles",
        sector="Telecomunicaciones",
        business_owner="vp.experiencia.cliente@telco.latam",
        use_case_flags=[],
        scores={
            "rights_impact": 3,
            "subject_vulnerability": 4,
            "autonomy_reversibility": 4,
            "data_sensitivity": 3,
            "technical_opacity": 4,
            "systemic_scale": 5
        }
    )
    print(json.dumps(telco_retention_bot.evaluate(), indent=2, ensure_ascii=False))
