ORDER=["care_context","routine_planning","observation_review","environment","caregiver_communication","human_review"]
def orchestrate(context): return {"workflow":ORDER,"context":context,"status":"review_required"}
