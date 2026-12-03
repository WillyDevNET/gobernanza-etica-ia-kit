# ch10_hoja_de_ruta/enforce_agentic_boundaries.py
# Motor de Validación en Tiempo Real para Agentes Autónomos (Horizonte 2027-2030)

import json
from dataclasses import dataclass

@dataclass
class AgentActionIntent:
    agent_id: str
    delegation_depth: int
    reasoning_step_count: int
    action_type: str
    financial_impact_usd: float
    daily_accumulated_usd: float
    memory_write_contains_injection: bool

def authorize_agent_action(intent: AgentActionIntent, policy: dict) -> dict:
    limits = policy["action_and_financial_guardrails"]
    deleg = policy["identity_and_delegation"]
    obs = policy["circuit_breaker_and_observability"]

    if intent.reasoning_step_count > obs["anomaly_loop_detection_max_steps"]:
        return {"status": "CIRCUIT_OPEN_REVOKED", "reason": "Excedido límite máximo de pasos (bucle detectado)."}
    if intent.delegation_depth > deleg["max_delegation_depth"]:
        return {"status": "BLOCKED_DELEGATION", "reason": "Profundidad de delegación multi-agente excedida."}
    if intent.memory_write_contains_injection:
        return {"status": "BLOCKED_MEMORY_POISONING", "reason": "Instrucción sospechosa detectada en escritura de memoria."}
    if intent.action_type in limits["prohibited_irreversible_actions"]:
        return {"status": "BLOCKED_PROHIBITED_ACTION", "reason": "Acción irreversible requiere ejecución humana."}
    if (intent.financial_impact_usd > limits["autonomous_execution_cap_usd"] or
            (intent.daily_accumulated_usd + intent.financial_impact_usd) > limits["daily_cumulative_cap_usd"]):
        return {"status": "ESCALATE_TO_HITL_PRINCIPAL", "reason": "Monto excede umbral de autonomía acotada."}

    return {"status": "AUTHORIZED_BOUNDED_EXECUTION", "agent_id": intent.agent_id}

if __name__ == "__main__":
    sample_policy = {
        "identity_and_delegation": {"max_delegation_depth": 2},
        "action_and_financial_guardrails": {
            "autonomous_execution_cap_usd": 10000.0,
            "daily_cumulative_cap_usd": 50000.0,
            "prohibited_irreversible_actions": ["EXTERNAL_WIRE_TRANSFER_NEW_BENEFICIARY"]
        },
        "circuit_breaker_and_observability": {"anomaly_loop_detection_max_steps": 12}
    }
    intent_test = AgentActionIntent(
        agent_id="FIN-TREASURY-REBALANCER-AGENT-01",
        delegation_depth=1,
        reasoning_step_count=4,
        action_type="INTERNAL_LIQUIDITY_REBALANCE",
        financial_impact_usd=15000.0,
        daily_accumulated_usd=10000.0,
        memory_write_contains_injection=False
    )
    print(json.dumps(authorize_agent_action(intent_test, sample_policy), indent=2, ensure_ascii=False))
