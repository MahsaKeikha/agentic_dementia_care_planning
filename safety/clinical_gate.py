def clinical_gate(context): return {"allowed":False if any(k in context for k in ["diagnosis","prescription"]) else True,"requires_human_review":True}
