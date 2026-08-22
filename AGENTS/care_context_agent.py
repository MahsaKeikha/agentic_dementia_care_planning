from __future__ import annotations

from typing import Any


class CareContextAgent:
    name = "care_context"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "agent": self.name,
            "care_goals": list(context.get("care_goals", [])),
            "baseline_status": dict(context.get("baseline_status", {})),
            "caregiver_context": dict(context.get("caregiver_context", {})),
            "clinical_authority": False,
        }
