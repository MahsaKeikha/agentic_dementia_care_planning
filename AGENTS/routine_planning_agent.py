from __future__ import annotations

from typing import Any


class RoutinePlanningAgent:
    name = "routine_planning"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "agent": self.name,
            "routines": list(context.get("routines", [])),
            "preferences": dict(context.get("preferences", {})),
            "requires_human_review": True,
            "treatment_authority": False,
        }
