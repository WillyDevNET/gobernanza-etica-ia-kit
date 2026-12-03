-- ch07_gobernanza_organizacional/governance_executive_kpis.sql
-- Agregación trimestral de KPIs Operativos y KRIs de Riesgo desde Logs Inmutables WORM

-- 1. KRI: Cumplimiento de Equidad (Disparate Impact) y Tasa de Anulación Humana (HITL) por Vertical
SELECT
    sector_vertical,
    system_id,
    COUNT(*) AS total_inferencias_trimestre,
    ROUND(AVG(disparate_impact_weekly), 4) AS promedio_disparate_impact,
    SUM(CASE WHEN disparate_impact_weekly < 0.85 THEN 1 ELSE 0 END) AS semanas_en_brecha_equidad,
    ROUND(
        100.0 * SUM(CASE WHEN hitl_human_override = TRUE THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0),
        2
    ) AS tasa_anulacion_humana_pct,
    CASE
        WHEN (100.0 * SUM(CASE WHEN hitl_human_override = TRUE THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0)) < 1.0
        THEN 'ALERTA_RUBBER_STAMPING'
        ELSE 'SUPERVISION_EFECTIVA'
    END AS estado_supervision_humana
FROM ai_governance_worm_audit_logs
WHERE event_timestamp_utc >= DATE_TRUNC('quarter', CURRENT_TIMESTAMP)
  AND risk_tier = 'LEVEL_3_HIGH_RISK'
GROUP BY sector_vertical, system_id
ORDER BY promedio_disparate_impact ASC;

-- 2. KRI: Índice de Alucinación Crítica y Bloqueos de Guardrails en GenAI (por cada 10.000 consultas)
SELECT
    sector_vertical,
    COUNT(*) AS total_consultas_genai,
    SUM(CASE WHEN groundedness_score < 0.92 THEN 1 ELSE 0 END) AS respuestas_bajo_anclaje,
    ROUND(
        (SUM(CASE WHEN groundedness_score < 0.92 THEN 1 ELSE 0 END) * 10000.0) / NULLIF(COUNT(*), 0),
        2
    ) AS indice_alucinacion_por_10k,
    SUM(CASE WHEN guardrail_action = 'BLOCKED_PROMPT_INJECTION' THEN 1 ELSE 0 END) AS ataques_bloqueados
FROM genai_telemetry_worm_logs
WHERE event_timestamp_utc >= DATE_TRUNC('quarter', CURRENT_TIMESTAMP)
GROUP BY sector_vertical;

-- 3. KPI Operativo: Time-to-Approve Ético Promedio (Meta <= 15 días hábiles en Nivel 3)
SELECT
    risk_tier,
    COUNT(DISTINCT system_id) AS sistemas_aprobados,
    ROUND(AVG(business_days_triage_to_golive), 1) AS promedio_dias_habiles_aprobacion,
    MAX(business_days_triage_to_golive) AS maximo_dias_habiles
FROM aims_stage_gate_lifecycle
WHERE golive_approved_at >= DATE_TRUNC('quarter', CURRENT_TIMESTAMP)
GROUP BY risk_tier;
