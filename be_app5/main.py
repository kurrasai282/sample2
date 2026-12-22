import requests
from fastapi import FastAPI, HTTPException

app = FastAPI(title="BE App 5 - Inter-Service Communication")

APP1_URL = "http://127.0.0.1:8001"

@app.get("/")
def home():
    return {"service": "BE App 5", "status": "running"}

@app.get("/chain/add")
def call_app1_add(a: float, b: float):
    try:
        response = requests.get(
            f"{APP1_URL}/calculate/add",
            params={"a": a, "b": b},
            timeout=5,
        )
        response.raise_for_status()
        return {
            "service": "BE App 5",
            "called_service": "BE App 1",
            "response": response.json(),
        }
    except requests.RequestException as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Could not communicate with BE App 1. Make sure it is running on port 8001. Error: {exc}",
        )
