# ch10_hoja_de_ruta/generate_iso42001_audit_bundle.py
# Empaquetador Automático de Evidencia Criptográfica para Auditoría Externa ISO/IEC 42001 (Mes 12)

import hashlib
import json
from datetime import datetime, timezone
from typing import List, Dict


def build_certification_evidence_package(
    org: str,
    sectors: List[str],
    systems: List[Dict],
    scorecard: Dict
) -> dict:
    """
    Consolida la evidencia técnica y organizacional del AIMS y genera un sello maestro SHA-256
    para entrega a auditores externos acreditados bajo ISO/IEC 42001:2023.
    """
    high_risk = [s for s in systems if s.get("risk_tier") == "LEVEL_3_HIGH_RISK"]
    hr_ok = all(
        s.get("has_signed_aia")
        and s.get("has_live_system_card")
        and s.get("worm_logging_enabled")
        and s.get("kill_switch_tested")
        for s in high_risk
    )

    bundle = {
        "audit_package_standard": "ISO/IEC 42001:2023",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "organization": org,
        "certified_scope": sectors,
        "executive_readiness": {
            "overall_maturity_index": scorecard["overall_maturity_index"],
            "iso_42001_eligible": bool(scorecard.get("iso_42001_certification_ready") and hr_ok),
            "total_inventoried_systems": len(systems),
            "high_risk_systems_audited": len(high_risk)
        },
        "systems_evidence_manifest": [
            {
                "system_id": s["system_id"],
                "sector": s["sector"],
                "risk_tier": s["risk_tier"],
                "business_owner": s["business_owner"],
                "system_card_sha256": s.get("system_card_sha256", "NOT_REQUIRED_TIER_1")
            }
            for s in systems
        ]
    }

    canonical_payload = json.dumps(bundle, sort_keys=True, ensure_ascii=False).encode("utf-8")
    bundle["bundle_master_sha256"] = hashlib.sha256(canonical_payload).hexdigest()
    return bundle


if __name__ == "__main__":
    sistemas_auditados = [
        {
            "system_id": "BANK-MICROCREDIT-SCORING-V4",
            "sector": "Banca",
            "risk_tier": "LEVEL_3_HIGH_RISK",
            "business_owner": "vp.credito.digital@neobanco.latam",
            "has_signed_aia": True,
            "has_live_system_card": True,
            "worm_logging_enabled": True,
            "kill_switch_tested": True,
            "system_card_sha256": "a1b2c3d4e5f60718293a4b5c6d7e8f90123456789abcdef0123456789abcdef0"
        },
        {
            "system_id": "INTERNAL-IT-TICKET-CLASSIFIER",
            "sector": "Operaciones",
            "risk_tier": "LEVEL_1_MINIMAL_RISK",
            "business_owner": "director.ti@neobanco.latam"
        }
    ]
    scorecard_q4 = {
        "overall_maturity_index": 4.15,
        "iso_42001_certification_ready": True
    }
    paquete = build_certification_evidence_package(
        org="Grupo Financiero y Salud LatAm",
        sectors=["Banca", "Salud", "Telecomunicaciones"],
        systems=sistemas_auditados,
        scorecard=scorecard_q4
    )
    print(json.dumps(paquete, indent=2, ensure_ascii=False))
