# apendice_d_proveedores/ai_vendor_due_diligence_gate.py
# Validador automatizado de Debida Diligencia de Proveedores SaaS de IA (ISO/IEC 42001 A.10)

import json
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class AIVendorAssessment:
    vendor_name: str
    product_name: str
    intended_risk_tier: str  # "LEVEL_1", "LEVEL_2", "LEVEL_3"
    zero_data_retention_contract: bool
    uses_prohibited_ai_practices: bool
    multi_tenant_isolation_verified: bool
    ip_indemnification_clause: bool
    has_updated_model_card: bool
    disparate_impact_ratio: float
    supports_kill_switch_60s: bool
    subprocessors_disclosed: bool

def evaluate_ai_vendor(v: AIVendorAssessment) -> Dict:
    """
    Evalúa el cumplimiento contractual y técnico de un proveedor SaaS de IA.
    Bloquea automáticamente la contratación si falla algún control crítico (Blocker).
    """
    hard_blockers: List[str] = []
    conditional_remediations: List[str] = []

    if not v.zero_data_retention_contract:
        hard_blockers.append("DD-01 FAIL: Falta garantía contractual/técnica de Zero Data Retention (ZDR).")
    if v.uses_prohibited_ai_practices:
        hard_blockers.append("DD-06 FAIL: El producto incluye prácticas prohibidas (EU AI Act Art. 5).")
    if not v.multi_tenant_isolation_verified:
        hard_blockers.append("DD-10 FAIL: No se acredita aislamiento criptográfico multi-tenant.")
    if not v.subprocessors_disclosed:
        hard_blockers.append("DD-15 FAIL: Cadena de subprocesadores / modelos base no declarada.")

    if v.intended_risk_tier in {"LEVEL_2", "LEVEL_3"}:
        if not v.has_updated_model_card:
            hard_blockers.append("DD-04 FAIL: Proveedor no entrega Model Card / System Card actualizada.")
        if not v.supports_kill_switch_60s:
            hard_blockers.append("DD-12 FAIL: Ausencia de mecanismo de desactivación rápida (Kill-Switch).")
        if not v.ip_indemnification_clause:
            conditional_remediations.append("DD-03 WARN: Exigir inclusión de cláusula de indemnización IP antes de firma.")

    if v.intended_risk_tier == "LEVEL_3" and v.disparate_impact_ratio < 0.85:
        hard_blockers.append(
            f"DD-05 FAIL: Disparate Impact auditado ({v.disparate_impact_ratio:.2f}) inferior al mínimo corporativo (0.85)."
        )

    if hard_blockers:
        return {
            "vendor": v.vendor_name,
            "product": v.product_name,
            "procurement_decision": "REJECTED_HARD_BLOCK",
            "blockers": hard_blockers,
            "warnings": conditional_remediations
        }

    decision = "APPROVED_WITH_CONTRACT_ADDENDUM" if conditional_remediations else "APPROVED_FOR_CONTRACTING"
    return {
        "vendor": v.vendor_name,
        "product": v.product_name,
        "procurement_decision": decision,
        "blockers": [],
        "warnings": conditional_remediations
    }

if __name__ == "__main__":
    saas_hr_candidate = AIVendorAssessment(
        vendor_name="TalentAI Cloud Corp",
        product_name="SmartRecruit Video & CV Screener",
        intended_risk_tier="LEVEL_3",
        zero_data_retention_contract=True,
        uses_prohibited_ai_practices=True,
        multi_tenant_isolation_verified=True,
        ip_indemnification_clause=True,
        has_updated_model_card=True,
        disparate_impact_ratio=0.72,
        supports_kill_switch_60s=True,
        subprocessors_disclosed=True
    )
    print("Caso 1 (Rechazo):", json.dumps(evaluate_ai_vendor(saas_hr_candidate), indent=2, ensure_ascii=False))

    saas_crm_candidate = AIVendorAssessment(
        vendor_name="TelcoAssist GenAI",
        product_name="Copiloto de Soporte Nivel 1",
        intended_risk_tier="LEVEL_2",
        zero_data_retention_contract=True,
        uses_prohibited_ai_practices=False,
        multi_tenant_isolation_verified=True,
        ip_indemnification_clause=False,
        has_updated_model_card=True,
        disparate_impact_ratio=0.92,
        supports_kill_switch_60s=True,
        subprocessors_disclosed=True
    )
    print("Caso 2 (Adenda):", json.dumps(evaluate_ai_vendor(saas_crm_candidate), indent=2, ensure_ascii=False))
