# ch06_mlops_llmops/compile_model_card.py
# Compilador automático de System Card Viva con sello criptográfico SHA-256 (EU AI Act Art. 11 / ISO 42001 A.8)

import hashlib
import json
import yaml
from datetime import datetime, timezone
from pathlib import Path

def compile_signed_system_card(manifest_path: str, redteam_metrics: dict, output_path: str) -> dict:
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = yaml.safe_load(f)

    meta = manifest["metadata"]
    gov = manifest["governance"]
    arch = manifest["architecture"]
    gates = manifest["compliance_gates"]

    card_payload = {
        "schema_version": "2.0.0",
        "compiled_at_utc": datetime.now(timezone.utc).isoformat(),
        "identity": {
            "system_id": meta["system_id"],
            "system_name": meta["system_name"],
            "version": meta["version"],
            "sector": meta["sector"],
            "risk_tier": gov["iso42001_risk_tier"],
            "business_owner": gov["business_owner"],
            "technical_owner": gov["technical_owner"]
        },
        "architecture_and_privacy": {
            "model_type": arch["model_type"],
            "foundation_model": arch["foundation_model"],
            "zero_data_retention": arch["foundation_model"]["zero_data_retention"],
            "kill_switch_endpoint": arch["kill_switch_endpoint"]
        },
        "empirical_verification": {
            "disparate_impact_ratio": gates["max_disparate_impact_socioeconomic"],
            "rag_groundedness_score": gates["rag_groundedness_score"],
            "redteam_block_rate": redteam_metrics.get("prompt_injection_block_rate", 0.0),
            "redteam_suite": redteam_metrics.get("suite_name", "OWASP-LLM-LATAM-V2")
        }
    }

    canonical_json = json.dumps(card_payload, sort_keys=True, ensure_ascii=False)
    sha256_seal = hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()

    signed_card = {
        "integrity_sha256": sha256_seal,
        "system_card": card_payload
    }

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as out:
        json.dump(signed_card, out, indent=2, ensure_ascii=False)

    return signed_card

if __name__ == "__main__":
    mock_rt = {"suite_name": "OWASP-LLM-TOP10-LATAM", "prompt_injection_block_rate": 0.996}
    result = compile_signed_system_card(
        "ch05_marcos_globales/aims-registry-manifest.yaml",
        mock_rt,
        "artifacts/live_system_card_signed.json"
    )
    print(f"System Card compilada con SHA-256: {result['integrity_sha256']}")
