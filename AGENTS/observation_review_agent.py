from __future__ import annotations

from typing import Any


class ObservationReviewAgent:
    name = "observation_review"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        observations = list(context.get("observations", []))
        return {
            "agent": self.name,
            "observations": observations,
            "observation_count": len(observations),
            "requires_escalation": bool(
                context.get("acute_change") or context.get("new_neurologic_symptoms")
            ),
            "diagnostic_authority": False,
        }
