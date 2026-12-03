# ch09_caja_de_herramientas/ai_gateway_dlp_guardrail.py
# Enforcement técnico de la Política de Uso Aceptable (ISO 42001 A.9 / DLP en tiempo real)

import re
from typing import Tuple, List

SENSITIVE_PATTERNS = {
    "CREDIT_CARD_PAN": r"\b(?:\d[ -]*?){13,16}\b",
    "LATAM_NATIONAL_ID_GENERIC": r"\b(?:CC|CEDULA|CÉDULA|CPF|CURP|RUT|DNI)[\s:.-]*\d{6,12}\b",
    "CLINICAL_RECORD_MARKER": r"\b(?:historia cl[ií]nica|cie-10|diagn[oó]stico|vih|oncolog[ií]a|hemoglobina glicosilada)\b",
    "CLOUD_API_SECRET": r"(?:AKIA[0-9A-Z]{16}|sk-[a-zA-Z0-9]{32,}|-----BEGIN (?:RSA )?PRIVATE KEY-----)",
    "TELCO_IMSI_MSISDN": r"\b(?:IMSI|IMEI)[\s:.-]*\d{14,15}\b"
}

def inspect_prompt_compliance(prompt_text: str, user_department: str) -> Tuple[bool, List[str]]:
    """
    Evalúa en < 15 ms si el prompt viola la Política Corporativa de Uso Aceptable.
    Retorna (es_seguro, lista_de_violaciones).
    """
    violations = []
    for rule_name, pattern in SENSITIVE_PATTERNS.items():
        if re.search(pattern, prompt_text, flags=re.IGNORECASE):
            violations.append(f"VIOLACION_AUP_{rule_name}")

    if user_department == "SALUD_CLINICA" and "VIOLACION_AUP_CLINICAL_RECORD_MARKER" in violations:
        violations.append("BLOQUEO_HIPAA_LGPD_LEY1581_DATO_SENSIBLE")

    return (len(violations) == 0), violations


if __name__ == "__main__":
    prompt_riesgoso = (
        "Resume la historia clínica del paciente con CC 79845123 "
        "y diagnóstico CIE-10 E11.9 para enviarlo por correo."
    )
    es_seguro, alertas = inspect_prompt_compliance(prompt_riesgoso, user_department="SALUD_CLINICA")
    print({"prompt_autorizado": es_seguro, "alertas_dlp": alertas})
