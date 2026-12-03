# Gobernanza y Ética en IA: Kit Oficial de Ingeniería (`gobernanza-etica-ia-kit`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Standard: ISO/IEC 42001](https://img.shields.io/badge/ISO%2FIEC-42001%3A2023-green.svg)]()
[![Framework: NIST AI RMF](https://img.shields.io/badge/NIST-AI%20RMF%201.0%20%26%20600--1-orange.svg)]()

Repositorio oficial de artefactos declarativos (`YAML`, `JSON`, `Rego`, `SQL`) y motores ejecutables en `Python` del libro:
**"Gobernanza y Ética en IA: Del Papel a la Producción — Arquitectura Cloud, ISO/IEC 42001, NIST AI RMF, EU AI Act y MLOps Ético para Líderes y Equipos Técnicos"**
por **Wilton Alexander Marroquín Bocanegra (Willy Marroquín)**.

---

## Arquitectura del Repositorio

```text
gobernanza-etica-ia-kit/
├── README.md                                  # Guía de inicio rápido, requisitos e índice de artefactos
├── requirements.txt                           # Dependencias Python mínimas para ejecución y pruebas
├── LICENSE                                    # Licencia abierta MIT para adopción corporativa
├── ch02_fundamentos/
│   └── fairness_impossibility_demo.py         # Demostración empírica del Teorema de Imposibilidad
├── ch03_arquitectura/
│   ├── dataset_datasheet_v2.yaml              # Esquema obligatorio de Data Sheet para Feature Store
│   └── counterfactual_xai_explainer.py        # Traductor semántico SHAP -> explicación contrafactual
├── ch04_aims_y_empresas_medianas/
│   ├── aims_risk_triage_engine.py             # Motor de triaje rápido AIMS en 4 niveles de riesgo
│   ├── purview_copilot_dlp_policy.json        # Regla DLP nativa para Microsoft 365 Copilot
│   └── workspace_gemini_governance.yaml       # Política base para Google Workspace y Gemini
├── ch05_marcos_globales/
│   ├── aims-registry-manifest.yaml            # Manifiesto declarativo de registro ISO/IEC 42001
│   ├── nist_measure_gate.py                   # Puerta de calidad CI/CD alineada a NIST AI RMF
│   └── ai_governance_gate.rego                # Política multi-marco en Open Policy Agent (OPA)
├── ch06_mlops_llmops/
│   ├── ethical-mlops-llmops-pipeline.yml      # Workflow completo GitHub Actions (4 Ethical Gates)
│   ├── compile_model_card.py                  # Compilador automático de System Card con firma SHA-256
│   ├── run_genai_redteam.py                   # Batería adversarial OWASP LLM Top 10 / LatAm
│   └── ethical_drift_detector.py              # Monitor en vivo de deriva de equidad en producción
├── ch07_gobernanza_organizacional/
│   ├── raci-approval-policy.yaml              # Política de segregación de funciones (ISO 42001 A.3)
│   ├── verify_raci_signoffs.py                # Verificador criptográfico de firmas RACI en CI/CD
│   ├── governance_executive_kpis.sql          # Consultas de agregación KPI/KRI sobre logs WORM
│   └── generate_board_digest.py               # Consolidador trimestral para Comité de Auditoría/Board
├── ch08_casos_forenses/
│   ├── bank_proxy_and_counterfactual_audit.py # Auditoría y purga iterativa de variables proxy (NMI)
│   ├── health_clinical_validation_contract.yaml # Contrato de validación clínica estratificada en Salud
│   ├── telco_agent_tool_guardrail.py          # Validación Pydantic y protección de menores en Telcos
│   ├── hr_hiring_funnel_audit.py              # Auditoría de impacto adverso en selección de talento
│   └── public_transit_edge_privacy.yaml       # Manifiesto Edge sin vigilancia biométrica
├── ch09_caja_de_herramientas/
│   ├── aia_fria_evaluator.py                  # Plantilla 1: Motor de Evaluación de Impacto (AIA/FRIA)
│   ├── pre_dev_architecture_gate.yaml         # Plantilla 2: Checklist pre-desarrollo de 12 controles
│   ├── live_system_card_schema.json           # Plantilla 3: Esquema estándar de System Card viva
│   ├── ai_gateway_dlp_guardrail.py            # Plantilla 4: Filtro DLP en tiempo real para AI Gateway
│   └── aims_maturity_scorecard.py             # Plantilla 5: Calculadora ejecutiva de madurez (1 a 5)
├── ch10_hoja_de_ruta/
│   ├── discover_shadow_ai.py                  # Descubrimiento automático de endpoints IA no registrados
│   ├── track_90_day_plan.py                   # Rastreador de hitos y bloqueadores del Plan de 90 Días
│   ├── iso42001_continuous_compliance.rego    # Verificador continuo para certificación ISO/IEC 42001
│   ├── generate_iso42001_audit_bundle.py      # Empaquetador automático de evidencia para auditoría externa
│   ├── agentic_delegation_policy.yaml         # Contrato de autonomía acotada (Horizonte 2027-2030)
│   └── enforce_agentic_boundaries.py          # Motor de validación en tiempo real para agentes autónomos
├── apendice_d_proveedores/
│   └── ai_vendor_due_diligence_gate.py        # Validador automático de debida diligencia SaaS (15 controles)
└── tests/
    └── test_governance_gates.py               # Suite de pruebas automatizadas con pytest
```

---

## Inicio Rápido

1. **Clonar el repositorio e instalar dependencias:**
```bash
git clone https://github.com/willymarroquin/gobernanza-etica-ia-kit.git
cd gobernanza-etica-ia-kit
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. **Ejecutar la suite de verificación completa (`pytest`):**
```bash
pytest -v
```

3. **Evaluar políticas declarativas con Open Policy Agent (OPA):**
```bash
opa eval --fail-defined \
  -d ch05_marcos_globales/ai_governance_gate.rego \
  -i ch05_marcos_globales/aims-registry-manifest.yaml \
  "data.enterprise.ai.governance.deny[x]"
```

---

## Aviso de Responsabilidad Técnica y Regulatoria
Los artefactos de código, esquemas YAML/JSON y reglas Rego contenidos en este repositorio se proporcionan como marcos de referencia de ingeniería y gestión de riesgos bajo licencia MIT. Su adopción en entornos productivos de Banca, Salud, Telecomunicaciones o Sector Público debe ser validada por los equipos de Arquitectura, Seguridad de la Información y Asesoría Jurídica de cada organización conforme a la legislación vigente en su jurisdicción.
