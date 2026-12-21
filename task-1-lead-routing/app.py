import json
import os
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)
SAMPLE_PATH = Path(__file__).parent / "sample_lead.json"


def qualify_lead(lead: dict) -> dict:
    budget = int(lead.get("budget_usd", 0) or 0)
    size = str(lead.get("company_size", ""))
    demo_mode = os.getenv("DEMO_MODE", "true").lower() == "true"

    if budget >= 10000 or "200" in size or "50-200" in size:
        tier = "Hot"
        route = "enterprise-sales-slack"
        talking_point = "Prioritize fast demo; focus on multi-source CRM sync and SLA automation."
    elif budget >= 3000:
        tier = "Warm"
        route = "mid-market-sales"
        talking_point = "Share ROI case study and start with one core workflow."
    else:
        tier = "Nurture"
        route = "self-serve-email"
        talking_point = "Send onboarding guide and low-tier automation template."

    return {
        "lead": lead.get("name", "Unknown"),
        "company": lead.get("company", "Unknown"),
        "tier": tier,
        "route": route,
        "talking_point": talking_point,
        "engine": "demo-rules" if demo_mode or not os.getenv("OPENAI_API_KEY") else "openai-ready",
    }


@app.post("/webhook/lead")
def handle_lead():
    payload = request.get_json(silent=True) or {}
    result = qualify_lead(payload)
    return jsonify({"status": "qualified", "result": result}), 200


@app.get("/sample")
def sample_qualification():
    lead = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))
    return jsonify({"status": "ok", "result": qualify_lead(lead)}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
