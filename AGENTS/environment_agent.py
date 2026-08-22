from __future__ import annotations

from typing import Any


class EnvironmentAgent:
    name = "environment"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "agent": self.name,
            "environment": dict(context.get("environment", {})),
            "fall_risk_reviewed": bool(context.get("fall_risk_reviewed", False)),
            "wandering_risk_reviewed": bool(context.get("wandering_risk_reviewed", False)),
            "environment_safety_reviewed": bool(
                context.get("environment_safety_reviewed", False)
            ),
            "clinical_authority": False,
        }
