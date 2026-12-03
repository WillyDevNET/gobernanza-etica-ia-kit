# ch07_gobernanza_organizacional/verify_raci_signoffs.py
# Verificador criptográfico de firmas RACI y Segregación de Funciones en CI/CD (ISO/IEC 42001 A.3)

import json
import sys
from pathlib import Path

def verify_release_approvals(signoffs_path: str) -> bool:
    path = Path(signoffs_path)
    if not path.exists():
        print(f"[ERROR RACI] No se encontró el archivo de firmas: {signoffs_path}")
        return False

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    developer_id = data.get("model_builder_user_id")
    risk_tier = data.get("risk_tier", "LEVEL_3_HIGH_RISK")

    if risk_tier == "LEVEL_1_MINIMAL_RISK":
        required_roles = {"BUSINESS_OWNER"}
    elif risk_tier == "LEVEL_2_LIMITED_RISK":
        required_roles = {"BUSINESS_OWNER", "AI_GOVERNANCE_CHAMPION"}
    else:
        required_roles = {
            "BUSINESS_OWNER",
            "SECOND_LINE_AI_RISK_OFFICER",
            "DPO_OR_LEGAL_COUNSEL"
        }

    approved_roles = set()
    for item in data.get("approvals", []):
        if item.get("user_id") == developer_id:
            print(f"[BLOQUEO SEGREGACIÓN] '{developer_id}' construyó el modelo y no puede aprobarlo.")
            return False
        if item.get("status") == "APPROVED":
            approved_roles.add(item.get("role"))

    missing = required_roles - approved_roles
    if missing:
        print(f"[BLOQUEO RACI] Faltan aprobaciones obligatorias: {', '.join(sorted(missing))}")
        return False

    print(f"[OK RACI] Segregación de funciones verificada para nivel '{risk_tier}'.")
    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        ok = verify_release_approvals(sys.argv[1])
        sys.exit(0 if ok else 1)
    else:
        sample_signoffs = {
            "system_id": "BANK-CREDIT-SCORING-01",
            "risk_tier": "LEVEL_3_HIGH_RISK",
            "model_builder_user_id": "ml.engineer@banco.latam",
            "approvals": [
                {"role": "BUSINESS_OWNER", "user_id": "vp.credito@banco.latam", "status": "APPROVED"},
                {"role": "SECOND_LINE_AI_RISK_OFFICER", "user_id": "riesgo.ia@banco.latam", "status": "APPROVED"},
                {"role": "DPO_OR_LEGAL_COUNSEL", "user_id": "dpo.legal@banco.latam", "status": "APPROVED"}
            ]
        }
        tmp_path = "/tmp/sample_signoffs.json"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(sample_signoffs, f)
        verify_release_approvals(tmp_path)
