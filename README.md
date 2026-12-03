# Gobernanza y Ética en IA: Kit Oficial de Ingeniería (`gobernanza-etica-ia-kit`)

[!\[License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[!\[Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
\[!\[Standard: ISO/IEC 42001](https://img.shields.io/badge/ISO%2FIEC-42001%3A2023-green.svg)]()
\[!\[Framework: NIST AI RMF](https://img.shields.io/badge/NIST-AI%20RMF%201.0%20%26%20600--1-orange.svg)]()

Repositorio oficial de artefactos declarativos (`YAML`, `JSON`, `Rego`, `SQL`) y motores ejecutables en `Python` del libro:
**"Gobernanza y Ética en IA: Del Papel a la Producción — Arquitectura Cloud, ISO/IEC 42001, NIST AI RMF, EU AI Act y MLOps Ético para Líderes y Equipos Técnicos"**
por **Wilton Alexander Marroquín Bocanegra (Willy Marroquín)**.

\---

## Arquitectura del Repositorio

```text
gobernanza-etica-ia-kit/
├── README.md                                  # Guía de inicio rápido, requisitos e índice de artefactos
├── requirements.txt                           # Dependencias Python mínimas para ejecución y pruebas
├── LICENSE                                    # Licencia abierta MIT para adopción corporativa
├── ch02\_fundamentos/
│   └── fairness\_impossibility\_demo.py         # Demostración empírica del Teorema de Imposibilidad
├── ch03\_arquitectura/
│   ├── dataset\_datasheet\_v2.yaml              # Esquema obligatorio de Data Sheet para Feature Store
│   └── counterfactual\_xai\_explainer.py        # Traductor semántico SHAP -> explicación contrafactual
├── ch04\_aims\_y\_empresas\_medianas/
│   ├── aims\_risk\_triage\_engine.py             # Motor de triaje rápido AIMS en 4 niveles de riesgo
│   ├── purview\_copilot\_dlp\_policy.json        # Regla DLP nativa para Microsoft 365 Copilot
│   └── workspace\_gemini\_governance.yaml       # Política base para Google Workspace y Gemini
├── ch05\_marcos\_globales/
│   ├── aims-registry-manifest.yaml            # Manifiesto declarativo de registro ISO/IEC 42001
│   ├── nist\_measure\_gate.py                   # Puerta de calidad CI/CD alineada a NIST AI RMF
│   └── ai\_governance\_gate.rego                # Política multi-marco en Open Policy Agent (OPA)
├── ch06\_mlops\_llmops/
│   ├── ethical-mlops-llmops-pipeline.yml      # Workflow completo GitHub Actions (4 Ethical Gates)
│   ├── compile\_model\_card.py                  # Compilador automático de System Card con firma SHA-256
│   ├── run\_genai\_redteam.py                   # Batería adversarial OWASP LLM Top 10 / LatAm
│   └── ethical\_drift\_detector.py              # Monitor en vivo de deriva de equidad en producción
├── ch07\_gobernanza\_organizacional/
│   ├── raci-approval-policy.yaml              # Política de segregación de funciones (ISO 42001 A.3)
│   ├── verify\_raci\_signoffs.py                # Verificador criptográfico de firmas RACI en CI/CD
│   ├── governance\_executive\_kpis.sql          # Consultas de agregación KPI/KRI sobre logs WORM
│   └── generate\_board\_digest.py               # Consolidador trimestral para Comité de Auditoría/Board
├── ch08\_casos\_forenses/
│   ├── bank\_proxy\_and\_counterfactual\_audit.py # Auditoría y purga iterativa de variables proxy (NMI)
│   ├── health\_clinical\_validation\_contract.yaml # Contrato de validación clínica estratificada en Salud
│   ├── telco\_agent\_tool\_guardrail.py          # Validación Pydantic y protección de menores en Telcos
│   ├── hr\_hiring\_funnel\_audit.py              # Auditoría de impacto adverso en selección de talento
│   └── public\_transit\_edge\_privacy.yaml       # Manifiesto Edge sin vigilancia biométrica
├── ch09\_caja\_de\_herramientas/
│   ├── aia\_fria\_evaluator.py                  # Plantilla 1: Motor de Evaluación de Impacto (AIA/FRIA)
│   ├── pre\_dev\_architecture\_gate.yaml         # Plantilla 2: Checklist pre-desarrollo de 12 controles
│   ├── live\_system\_card\_schema.json           # Plantilla 3: Esquema estándar de System Card viva
│   ├── ai\_gateway\_dlp\_guardrail.py            # Plantilla 4: Filtro DLP en tiempo real para AI Gateway
│   └── aims\_maturity\_scorecard.py             # Plantilla 5: Calculadora ejecutiva de madurez (1 a 5)
├── ch10\_hoja\_de\_ruta/
│   ├── discover\_shadow\_ai.py                  # Descubrimiento automático de endpoints IA no registrados
│   ├── track\_90\_day\_plan.py                   # Rastreador de hitos y bloqueadores del Plan de 90 Días
│   ├── iso42001\_continuous\_compliance.rego    # Verificador continuo para certificación ISO/IEC 42001
│   ├── generate\_iso42001\_audit\_bundle.py      # Empaquetador automático de evidencia para auditoría externa
│   ├── agentic\_delegation\_policy.yaml         # Contrato de autonomía acotada (Horizonte 2027-2030)
│   └── enforce\_agentic\_boundaries.py          # Motor de validación en tiempo real para agentes autónomos
├── apendice\_d\_proveedores/
│   └── ai\_vendor\_due\_diligence\_gate.py        # Validador automático de debida diligencia SaaS (15 controles)
└── tests/
    └── test\_governance\_gates.py               # Suite de pruebas automatizadas con pytest
```

\---

## Inicio Rápido

1. **Clonar el repositorio e instalar dependencias:**

```bash
git clone https://github.com/WillyDevNET/gobernanza-etica-ia-kit.git
cd gobernanza-etica-ia-kit
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

2. **Ejecutar la suite de verificación completa (`pytest`):**

```bash
pytest -v
```

3. **Evaluar políticas declarativas con Open Policy Agent (OPA):**

```bash
opa eval --fail-defined \\
  -d ch05\_marcos\_globales/ai\_governance\_gate.rego \\
  -i ch05\_marcos\_globales/aims-registry-manifest.yaml \\
  "data.enterprise.ai.governance.deny\[x]"
```

\---

## Aviso de Responsabilidad Técnica y Regulatoria

Los artefactos de código, esquemas YAML/JSON y reglas Rego contenidos en este repositorio se proporcionan como marcos de referencia de ingeniería y gestión de riesgos bajo licencia MIT. Su adopción en entornos productivos de Banca, Salud, Telecomunicaciones o Sector Público debe ser validada por los equipos de Arquitectura, Seguridad de la Información y Asesoría Jurídica de cada organización conforme a la legislación vigente en su jurisdicción.

