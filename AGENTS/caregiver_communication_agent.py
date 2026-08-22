from __future__ import annotations

from typing import Any


class CaregiverCommunicationAgent:
    name = "caregiver_communication"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "agent": self.name,
            "caregiver_concerns": list(context.get("caregiver_concerns", [])),
            "communication_preferences": dict(context.get("communication_preferences", {})),
            "handoff_required": bool(context.get("unresolved_caregiver_concerns")),
            "requires_human_review": True,
        }
