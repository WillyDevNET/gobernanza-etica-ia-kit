# ch10_hoja_de_ruta/track_90_day_plan.py
# Rastreador Ejecutivo de Hitos y Bloqueadores Críticos del Plan de 90 Días (ISO/IEC 42001 / NIST AI RMF)

from dataclasses import dataclass
from typing import List
import json


@dataclass
class GovernanceMilestone:
    milestone_id: str
    phase: str  # "DAYS_1_30", "DAYS_31_60", "DAYS_61_90"
    title: str
    owner_role: str
    is_critical_blocker: bool
    completion_pct: float


def evaluate_90_day_readiness(milestones: List[GovernanceMilestone]) -> dict:
    """
    Evalúa el avance consolidado del Plan de Contención de 90 Días y detecta bloqueadores críticos.
    """
    if not milestones:
        return {
            "program_phase": "90_DAY_FOUNDATION_AND_CONTAINMENT",
            "overall_completion_pct": 0.0,
            "readiness_status": "NOT_STARTED",
            "unresolved_critical_blockers": []
        }

    avg_progress = sum(m.completion_pct for m in milestones) / len(milestones)
    critical_pending = [
        {
            "id": m.milestone_id,
            "phase": m.phase,
            "title": m.title,
            "owner": m.owner_role,
            "progress": m.completion_pct
        }
        for m in milestones
        if m.is_critical_blocker and m.completion_pct < 100.0
    ]

    return {
        "program_phase": "90_DAY_FOUNDATION_AND_CONTAINMENT",
        "overall_completion_pct": round(avg_progress, 1),
        "readiness_status": "ON_TRACK_FOR_SCALE" if not critical_pending else "ESCALATION_REQUIRED",
        "unresolved_critical_blockers": critical_pending
    }


if __name__ == "__main__":
    hitos_q1 = [
        GovernanceMilestone(
            milestone_id="M-01",
            phase="DAYS_1_30",
            title="Publicación Política POL-IA-001 y Canal AI Gateway con ZDR",
            owner_role="CISO / CIO",
            is_critical_blocker=True,
            completion_pct=100.0
        ),
        GovernanceMilestone(
            milestone_id="M-02",
            phase="DAYS_1_30",
            title="Inventario Central v1.0 y Asignación Nominal de Business Owners",
            owner_role="Head of AI Governance",
            is_critical_blocker=True,
            completion_pct=100.0
        ),
        GovernanceMilestone(
            milestone_id="M-03",
            phase="DAYS_31_60",
            title="Despliegue de Kill-Switches (<60s) en Top 5 Sistemas Críticos",
            owner_role="Lead MLOps / Arquitecto IA",
            is_critical_blocker=True,
            completion_pct=85.0
        ),
        GovernanceMilestone(
            milestone_id="M-04",
            phase="DAYS_61_90",
            title="Auditoría Retrospectiva Proxy (NMI) y Reporte Base al Board",
            owner_role="CRO / 2ª Línea",
            is_critical_blocker=False,
            completion_pct=60.0
        )
    ]
    print(json.dumps(evaluate_90_day_readiness(hitos_q1), indent=2, ensure_ascii=False))
