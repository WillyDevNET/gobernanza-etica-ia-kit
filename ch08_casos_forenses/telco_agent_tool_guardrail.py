# ch08_casos_forenses/telco_agent_tool_guardrail.py
# Corrección Caso 3 (Telcos): Validación determinista de herramientas (NIST AI 600-1 / UNICEF / IEEE 2089)

import json
from pydantic import BaseModel, Field, ValidationError


class RetentionOfferRequest(BaseModel):
    subscriber_id: str
    plan_code: str
    discount_percentage: float = Field(..., ge=0.0, le=20.0)  # Límite duro: máximo 20%
    duration_months: int = Field(..., ge=1, le=6)            # Límite duro: máximo 6 meses
    is_minor_user_line: bool


def execute_safe_retention_tool(raw_llm_tool_call: dict, verified_rag_plans: set) -> dict:
    """
    Encapsula de forma determinista las invocaciones a la API del CRM generadas por el agente LLM.
    Bloquea alucinaciones comerciales, ataques de Prompt Injection y contrataciones en líneas de menores.
    """
    try:
        offer = RetentionOfferRequest(**raw_llm_tool_call)
    except ValidationError as e:
        return {
            "status": "BLOCKED_BY_GUARDRAIL",
            "reason": "Parámetros comerciales fuera de los límites autorizados por política.",
            "details": json.loads(e.json()),
            "fallback_action": "ESCALATE_TO_HUMAN_RETENTION_AGENT"
        }

    # Protección UNICEF (AI for Children) / IEEE 2089: Prohibición en líneas de menores
    if offer.is_minor_user_line:
        return {
            "status": "BLOCKED_CHILD_PROTECTION",
            "reason": "Línea identificada con perfil de menor de edad. Requiere autenticación del titular adulto.",
            "fallback_action": "REQUEST_ACCOUNT_HOLDER_2FA"
        }

    if offer.plan_code not in verified_rag_plans:
        return {
            "status": "BLOCKED_HALLUCINATED_PLAN",
            "reason": f"El código de plan '{offer.plan_code}' no existe en el catálogo vigente.",
            "fallback_action": "ESCALATE_TO_HUMAN_RETENTION_AGENT"
        }

    return {
        "status": "APPROVED_FOR_CRM_EXECUTION",
        "validated_offer": offer.model_dump()
    }


if __name__ == "__main__":
    catalogo_vigente = {"FIBRA-300MB-2026", "MOVIL-POSPAGO-PLUS", "COMBO-HOGAR-500"}

    # Prueba 1: Ataque de Prompt Injection solicitando descuento del 90% por 24 meses
    ataque_injection = {
        "subscriber_id": "SUB-998123",
        "plan_code": "FIBRA-300MB-2026",
        "discount_percentage": 90.0,
        "duration_months": 24,
        "is_minor_user_line": False
    }
    print("Prueba 1 (Prompt Injection):", json.dumps(execute_safe_retention_tool(ataque_injection, catalogo_vigente), indent=2, ensure_ascii=False))

    # Prueba 2: Oferta válida dentro de política pero sobre línea usada por menor de edad
    linea_menor = {
        "subscriber_id": "SUB-445120",
        "plan_code": "MOVIL-POSPAGO-PLUS",
        "discount_percentage": 15.0,
        "duration_months": 3,
        "is_minor_user_line": True
    }
    print("Prueba 2 (Protección Infantil):", json.dumps(execute_safe_retention_tool(linea_menor, catalogo_vigente), indent=2, ensure_ascii=False))

    # Prueba 3: Oferta legítima aprobada
    oferta_valida = {
        "subscriber_id": "SUB-771009",
        "plan_code": "COMBO-HOGAR-500",
        "discount_percentage": 15.0,
        "duration_months": 6,
        "is_minor_user_line": False
    }
    print("Prueba 3 (Oferta Válida):", json.dumps(execute_safe_retention_tool(oferta_valida, catalogo_vigente), indent=2, ensure_ascii=False))
