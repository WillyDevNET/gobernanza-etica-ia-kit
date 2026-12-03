# build_repo_kit.py
# Script organizador y empaquetador oficial del repositorio: gobernanza-etica-ia-kit
# Autor: Wilton Alexander Marroquín Bocanegra (Willy Marroquín)

import shutil
import sys
from pathlib import Path

BASE_DIR = Path("gobernanza-etica-ia-kit")

FOLDER_MAP = {
    "": ["README.md", "requirements.txt", "LICENSE"],
    "tests": ["test_governance_gates.py"],
    "ch02_fundamentos": ["fairness_impossibility_demo.py"],
    "ch03_arquitectura": [
        "dataset_datasheet_v2.yaml",
        "counterfactual_xai_explainer.py",
    ],
    "ch04_aims_y_empresas_medianas": [
        "aims_risk_triage_engine.py",
        "purview_copilot_dlp_policy.json",
        "workspace_gemini_governance.yaml",
    ],
    "ch05_marcos_globales": [
        "aims-registry-manifest.yaml",
        "nist_measure_gate.py",
        "ai_governance_gate.rego",
    ],
    "ch06_mlops_llmops": [
        "ethical-mlops-llmops-pipeline.yml",
        "compile_model_card.py",
        "run_genai_redteam.py",
        "ethical_drift_detector.py",
    ],
    "ch07_gobernanza_organizacional": [
        "raci-approval-policy.yaml",
        "verify_raci_signoffs.py",
        "governance_executive_kpis.sql",
        "generate_board_digest.py",
    ],
    "ch08_casos_forenses": [
        "bank_proxy_and_counterfactual_audit.py",
        "health_clinical_validation_contract.yaml",
        "telco_agent_tool_guardrail.py",
        "hr_hiring_funnel_audit.py",
        "public_transit_edge_privacy.yaml",
    ],
    "ch09_caja_de_herramientas": [
        "aia_fria_evaluator.py",
        "pre_dev_architecture_gate.yaml",
        "live_system_card_schema.json",
        "ai_gateway_dlp_guardrail.py",
        "aims_maturity_scorecard.py",
    ],
    "ch10_hoja_de_ruta": [
        "discover_shadow_ai.py",
        "track_90_day_plan.py",
        "iso42001_continuous_compliance.rego",
        "generate_iso42001_audit_bundle.py",
        "agentic_delegation_policy.yaml",
        "enforce_agentic_boundaries.py",
    ],
    "apendice_d_proveedores": ["ai_vendor_due_diligence_gate.py"],
}


def organize_and_zip(downloads_dir: str = ".") -> None:
    src_root = Path(downloads_dir)
    if BASE_DIR.exists():
        shutil.rmtree(BASE_DIR)

    copied_count = 0
    missing_files = []

    for subfolder, files in FOLDER_MAP.items():
        target_dir = BASE_DIR / subfolder if subfolder else BASE_DIR
        target_dir.mkdir(parents=True, exist_ok=True)
        for fname in files:
            src_file = src_root / fname
            if src_file.exists():
                shutil.copy2(src_file, target_dir / fname)
                copied_count += 1
            else:
                missing_files.append(fname)

    zip_path = shutil.make_archive("gobernanza-etica-ia-kit", "zip", ".", BASE_DIR)
    print(f"[OK] Estructura creada en '{BASE_DIR}/' ({copied_count} archivos copiados).")
    print(f"[OK] Archivo comprimido generado: '{zip_path}'")

    if missing_files:
        print(f"\n[AVISO] No se encontraron {len(missing_files)} archivos en '{src_root.resolve()}':")
        for mf in missing_files:
            print(f"  - {mf}")


if __name__ == "__main__":
    source_folder = sys.argv[1] if len(sys.argv) > 1 else "."
    organize_and_zip(source_folder)
