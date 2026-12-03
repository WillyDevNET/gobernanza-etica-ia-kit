# ch10_hoja_de_ruta/iso42001_continuous_compliance.rego
# Verificador Continuo de Cumplimiento para Certificación ISO/IEC 42001 (Mes 12)

package enterprise.ai.maturity.iso42001

default certification_compliant = false

certification_compliant if {
    count(non_conformities) == 0
}

non_conformities contains msg if {
    some sys in input.active_systems
    not sys.system_card_sha256
    msg := sprintf("NO CONFORMIDAD A.4/A.8: '%s' carece de System Card viva firmada.", [sys.system_id])
}

non_conformities contains msg if {
    some sys in input.active_systems
    sys.risk_tier == "LEVEL_3_HIGH_RISK"
    sys.worm_audit_log_retention_years < 5
    msg := sprintf("NO CONFORMIDAD A.6/ART.12: '%s' requiere retención WORM >= 5 años.", [sys.system_id])
}

non_conformities contains msg if {
    some vendor in input.third_party_ai_vendors
    vendor.zero_data_retention_contract != true
    msg := sprintf("NO CONFORMIDAD A.10: Proveedor '%s' sin contrato Zero Data Retention.", [vendor.name])
}

non_conformities contains msg if {
    input.days_since_last_internal_audit > 180
    msg := "NO CONFORMIDAD CLÁUSULA 9.2: Auditoría interna independiente vencida (> 180 días)."
}
