# ch10_hoja_de_ruta/discover_shadow_ai.py
# Descubrimiento automatizado de endpoints de IA y Shadow AI en nube/red (Días 1-15)

import json
from typing import List, Dict

KNOWN_AI_SERVICES = {
    "api.openai.com": "EXTERNAL_LLM_API",
    "api.anthropic.com": "EXTERNAL_LLM_API",
    "generativelanguage.googleapis.com": "EXTERNAL_LLM_API",
    "bedrock-runtime": "MANAGED_CLOUD_LLM",
    "openai.azure.com": "MANAGED_CLOUD_LLM",
    "aiplatform.googleapis.com": "MANAGED_CLOUD_ML_LLM"
}

def audit_ai_footprint(network_events: List[Dict], registered_ids: set) -> dict:
    unregistered_shadow_ai, bypassed_gateway = [], []
    for ev in network_events:
        endpoint = ev.get("target_endpoint", "").lower()
        sys_tag = ev.get("governance_system_id")
        owner = ev.get("cost_center_owner", "UNKNOWN")
        stype = next((v for k, v in KNOWN_AI_SERVICES.items() if k in endpoint), None)
        if not stype:
            continue
        if not sys_tag or sys_tag not in registered_ids:
            unregistered_shadow_ai.append({
                "endpoint": endpoint,
                "type": stype,
                "cost_center": owner,
                "monthly_requests": ev.get("request_count", 0),
                "action": "REQUIRE_REGISTRATION_AND_TRIAGE_7D"
            })
        if stype == "EXTERNAL_LLM_API" and not ev.get("routed_via_corporate_gateway", False):
            bypassed_gateway.append({
                "endpoint": endpoint,
                "cost_center": owner,
                "risk": "POTENTIAL_PII_LEAK_NO_ZDR",
                "action": "BLOCK_AT_PROXY_MIGRATE_GATEWAY"
            })
    return {
        "shadow_ai_count": len(unregistered_shadow_ai),
        "bypassed_gateway_count": len(bypassed_gateway),
        "remediation_queue": unregistered_shadow_ai,
        "critical_blocks": bypassed_gateway
    }

if __name__ == "__main__":
    sample_events = [
        {"target_endpoint": "https://api.openai.com/v1/chat/completions", "cost_center_owner": "CC-MARKETING-04", "request_count": 1420, "routed_via_corporate_gateway": False},
        {"target_endpoint": "https://bedrock-runtime.us-east-1.amazonaws.com", "governance_system_id": "BANK-CREDIT-01", "cost_center_owner": "CC-RIESGO-01", "request_count": 85000, "routed_via_corporate_gateway": True}
    ]
    print(json.dumps(audit_ai_footprint(sample_events, {"BANK-CREDIT-01"}), indent=2, ensure_ascii=False))
