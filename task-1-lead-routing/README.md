# Task 1: Lead Routing

Flask webhook and rule-based lead qualification service with a demo fallback.

## Files
- `app.py` — Exposes `POST /webhook/lead` and `GET /sample` to classify leads into Hot, Warm, or Nurture.
- `sample_lead.json` — Example inbound lead payload.
- `requirements.txt` — Python dependencies.

## Run Locally
```bash
pip install -r requirements.txt
python app.py
