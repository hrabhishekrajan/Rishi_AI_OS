PRESET_NAME = "rishi-autonomous"


def plan_intent(intent: str) -> list[dict]:
    text = intent.strip()
    if not text:
        return []
    message = text[5:].strip() if text.lower().startswith("echo ") else text
    return [{"tool": "echo", "args": {"message": message}}]


def run_autonomous(intent: str, approved: bool = False) -> dict:
    plan = plan_intent(intent)
    if not plan:
        return {"status": "needs_clarification", "plan": []}
    if not approved:
        return {"status": "awaiting_approval", "plan": plan}
    results = [
        {
            "tool": step["tool"],
            "result": {"success": True, "message": step["args"]["message"]},
        }
        for step in plan
    ]
    return {
        "status": "completed",
        "preset": PRESET_NAME,
        "plan": plan,
        "results": results,
    }
