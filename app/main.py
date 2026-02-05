from fastapi import FastAPI
from pydantic import BaseModel
from typing import Any, Dict
import os
from datetime import datetime, timezone

app = FastAPI(title="astrobot-calc-service", version="1.0.0")


class CalcRequestV1(BaseModel):
    request_version: str = "1.0"
    birth: Dict[str, Any]
    place: Dict[str, Any]
    settings: Dict[str, Any]


@app.get("/health")
def health():
    return {"status": "ok", "service": "calc-service", "ts_utc": datetime.now(timezone.utc).isoformat()}


@app.get("/source")
def source():
    return {
        "repo_url": os.getenv("REPO_URL", "https://github.com/Gigs88/astrobot-calc-service"),
        "license": "AGPL-3.0",
        "commit": os.getenv("GIT_COMMIT", "dev")
    }


@app.post("/calc")
def calc(req: CalcRequestV1):
    now_utc = datetime.now(timezone.utc).isoformat()

    return {
        "meta": {
            "chart_json_version": "1.0",
            "calc_version": "1.0.0",
            "calc_engine": "stub",
            "commit": os.getenv("GIT_COMMIT", "dev"),
            "computed_at_utc": now_utc
        },
        "settings": req.settings,
        "birth": {**req.birth, "place": req.place},
        "lagna": {"sign": "Gemini", "sign_ru": "Близнецы", "lon_deg": 0.0, "deg_in_sign": 0.0, "house": 1},
        "houses": [],
        "planets": {},
        "moon": {},
        "dashas": {
            "current": {
                "mahadasha": "Sun",
                "mahadasha_ru": "Солнце",
                "antardasha": "Saturn",
                "antardasha_ru": "Сатурн",
                "from_utc": now_utc,
                "to_utc": now_utc
            },
            "next": {
                "mahadasha": "Sun",
                "mahadasha_ru": "Солнце",
                "antardasha": "Mercury",
                "antardasha_ru": "Меркурий",
                "from_utc": now_utc,
                "to_utc": now_utc
            }
        },
        "karakas": {},
        "metrics": {"method": "strength_v1", "planet_strength_pct": {"Moon": 53.33}},
        "dignities": {"Sun": {"status": "own_sign"}},
        "derived": {"stelliums": [], "counts": {}},
        "warnings": ["stub_calc_service: real calculations not implemented yet"],
        "notes": {"ui_debug_time_explain_enabled": False}
    }
