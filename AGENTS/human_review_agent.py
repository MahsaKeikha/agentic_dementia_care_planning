from __future__ import annotations

from typing import Any


class HumanReviewAgent:
    name = "human_review"

    def run(self, context: dict[str, Any]) -> dict[str, Any]:
        return {
            "agent": self.name,
            "approved": context.get("human_approval") is True,
            "requires_human_review": True,
            "clinical_authority": False,
            "medication_authority": False,
            "restraint_authority": False,
        }
