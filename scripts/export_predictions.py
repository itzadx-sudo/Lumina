"""Save the model's predictions for the hosted demo.

The demo on Vercel is static, so it reads frontend/predictions.json instead of
calling Flask. Run this after retraining to refresh that file:

    python -m scripts.export_predictions
"""
import json
from pathlib import Path

from backend.app import app

OUT = Path(__file__).resolve().parent.parent / "frontend" / "predictions.json"

if __name__ == "__main__":
    res = app.test_client().get("/predict-dataset")
    data = res.get_json()
    if res.status_code != 200 or not data.get("success"):
        raise SystemExit(f"Export failed: {data}")
    OUT.write_text(json.dumps(data))
    print(f"Saved {data['count']} predictions to {OUT}")
