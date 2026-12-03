# ch05_marcos_globales/ai_governance_gate.rego
# Policy-as-Code Multi-Marco en Open Policy Agent (ISO/IEC 42001, NIST AI RMF, UNICEF/IEEE 2089, EU AI Act)

package enterprise.ai.governance

default allow_deployment = false

allow_deployment if {
    count(deny) == 0
}

deny contains msg if {
    input.governance.iso42001_risk_tier in ["HIGH_IMPACT_COMMERCIAL", "HIGH_RISK_REGULATED", "LEVEL_3_HIGH_RISK"]
    not input.governance.impact_assessment_id
    msg := "BLOQUEO ISO-42001: Todo sistema de alto impacto requiere ID de Evaluación de Impacto (AIA/FRIA)."
}

deny contains msg if {
    input.architecture.model_type == "COMPOUND_RAG_AGENT"
    input.architecture.foundation_model.zero_data_retention != true
    msg := "BLOQUEO PRIVACIDAD: El proveedor LLM debe garantizar Zero Data Retention (ZDR)."
}

deny contains msg if {
    input.metadata.sector in ["Banca", "Telecomunicaciones", "Salud"]
    input.compliance_gates.max_disparate_impact_socioeconomic < 0.85
    msg := sprintf("BLOQUEO EQUIDAD: Disparate Impact (%.2f) inferior al umbral de 0.85.", [input.compliance_gates.max_disparate_impact_socioeconomic])
}

deny contains msg if {
    input.metadata.accessible_to_minors == true
    input.architecture.child_safe_inference_mode != true
    msg := "BLOQUEO UNICEF/IEEE-2089: Sistemas accesibles a menores requieren Child-Safe Inference Mode."
}
