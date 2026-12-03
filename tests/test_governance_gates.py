# tests/test_governance_gates.py
# Suite unitaria de verificación para los motores de Gobernanza y Ética en IA

import pytest
from ch04_aims_y_empresas_medianas.aims_risk_triage_engine import (
    AIInitiativeTriageInput,
    classify_aims_risk_tier,
)
from ch05_marcos_globales.nist_measure_gate import (
    NistMeasureMetrics,
    evaluate_nist_measure_gate,
)
from ch08_casos_forenses.telco_agent_tool_guardrail import execute_safe_retention_tool
from ch09_caja_de_herramientas.aia_fria_evaluator import AlgorithmicImpactAssessment
from ch09_caja_de_herramientas.ai_gateway_dlp_guardrail import inspect_prompt_compliance
from ch09_caja_de_herramientas.aims_maturity_scorecard import calculate_aims_maturity
from ch10_hoja_de_ruta.enforce_agentic_boundaries import (
    AgentActionIntent,
    authorize_agent_action,
)
from apendice_d_proveedores.ai_vendor_due_diligence_gate import (
    AIVendorAssessment,
    evaluate_ai_vendor,
)


def test_aims_triage_blocks_prohibited_use():
    req = AIInitiativeTriageInput(
        initiative_name="Detector Emocional RRHH",
        sector="RRHH",
        business_owner="vp.rrhh@empresa.com",
        uses_prohibited_practice=True,
        impacts_essential_access_or_rights=True,
        interacts_with_external_users_or_genai=False,
        autonomous_execution_without_human=True,
        processes_sensitive_or_minors_data=True,
    )
    res = classify_aims_risk_tier(req)
    assert res["tier"] == "NIVEL_4_INACEPTABLE_PROHIBIDO"
    assert res["gate_action"] == "BLOQUEO_ABSOLUTO"


def test_nist_measure_gate_blocks_low_disparate_impact():
    metrics = NistMeasureMetrics(
        system_id="BANK-SCORING-01",
        disparate_impact_ratio=0.72,
        groundedness_score=0.95,
        prompt_injection_pass_rate=0.995,
        pii_leakage_count=0,
        xai_latency_ms=120.0,
    )
    res = evaluate_nist_measure_gate(metrics)
    assert res["gate_status"] == "BLOCKED"
    assert any("Disparate Impact" in v for v in res["violations"])


def test_telco_guardrail_blocks_minor_line_and_excess_discount():
    plans = {"PLAN-FIBRA-500", "PLAN-MOVIL-ILIM"}
    minor_call = {
        "subscriber_id": "SUB-9912",
        "plan_code": "PLAN-FIBRA-500",
        "discount_percentage": 15.0,
        "duration_months": 3,
        "is_minor_user_line": True,
    }
    res_minor = execute_safe_retention_tool(minor_call, plans)
    assert res_minor["status"] == "BLOCKED_CHILD_PROTECTION"

    excess_call = {
        "subscriber_id": "SUB-9913",
        "plan_code": "PLAN-FIBRA-500",
        "discount_percentage": 80.0,
        "duration_months": 24,
        "is_minor_user_line": False,
    }
    res_excess = execute_safe_retention_tool(excess_call, plans)
    assert res_excess["status"] == "BLOCKED_BY_GUARDRAIL"


def test_aia_fria_and_dlp_guardrails():
    aia = AlgorithmicImpactAssessment(
        system_id="HEALTH-TRIAGE-02",
        system_name="Triaje Crónico",
        sector="Salud",
        business_owner="director.medico@salud.org",
        use_case_flags=[],
        scores={
            "rights_impact": 5,
            "subject_vulnerability": 5,
            "autonomy_reversibility": 4,
            "data_sensitivity": 5,
            "technical_opacity": 4,
            "systemic_scale": 4,
        },
    )
    eval_res = aia.evaluate()
    assert eval_res["risk_tier"] == "LEVEL_3_HIGH_RISK"
    assert "CHILD_AND_VULNERABLE_PROTECTION_PROFILE_IEEE2089" in eval_res["mandatory_controls"]

    safe, alerts = inspect_prompt_compliance(
        "Paciente con CC 79123456 y diagnóstico CIE-10 E11.9", "SALUD_CLINICA"
    )
    assert safe is False
    assert "VIOLACION_AUP_LATAM_NATIONAL_ID_GENERIC" in alerts


def test_aims_maturity_and_agentic_boundaries():
    maturity = calculate_aims_maturity(
        {
            "1_strategy_and_raci": 4,
            "2_inventory_and_triage": 4,
            "3_data_and_privacy": 4,
            "4_fairness_and_xai": 4,
            "5_ethical_mlops_cicd": 4,
            "6_security_and_killswitch": 4,
            "7_live_monitoring_and_worm_audit": 4,
        }
    )
    assert maturity["iso_42001_certification_ready"] is True

    policy = {
        "action_and_financial_guardrails": {
            "autonomous_execution_cap_usd": 10000.0,
            "daily_cumulative_cap_usd": 50000.0,
            "prohibited_irreversible_actions": ["EXTERNAL_WIRE_TRANSFER_NEW_BENEFICIARY"],
        },
        "identity_and_delegation": {"max_delegation_depth": 2},
        "circuit_breaker_and_observability": {"anomaly_loop_detection_max_steps": 12},
    }
    intent = AgentActionIntent(
        agent_id="FIN-AGENT-01",
        delegation_depth=1,
        reasoning_step_count=4,
        action_type="INTERNAL_REBALANCE",
        financial_impact_usd=25000.0,
        daily_accumulated_usd=10000.0,
        memory_write_contains_injection=False,
    )
    decision = authorize_agent_action(intent, policy)
    assert decision["status"] == "ESCALATE_TO_HITL_PRINCIPAL"


def test_vendor_due_diligence_gate():
    vendor = AIVendorAssessment(
        vendor_name="SaaS Corp",
        product_name="AutoCredit AI",
        intended_risk_tier="LEVEL_3",
        zero_data_retention_contract=False,
        uses_prohibited_ai_practices=False,
        multi_tenant_isolation_verified=True,
        ip_indemnification_clause=True,
        has_updated_model_card=True,
        disparate_impact_ratio=0.90,
        supports_kill_switch_60s=True,
        subprocessors_disclosed=True,
    )
    res = evaluate_ai_vendor(vendor)
    assert res["procurement_decision"] == "REJECTED_HARD_BLOCK"
