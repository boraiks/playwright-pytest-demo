from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI()
STATIC = Path(__file__).parent / "static"

USERS = {"operator": "siemens123"}

devices = [
    {"id": 1, "name": "Pump A1", "status": "online", "temperature": 62.4},
    {"id": 2, "name": "Compressor B1", "status": "warning", "temperature": 91.2},
]

class LoginRequest(BaseModel):
    username: str
    password: str

class ThresholdUpdate(BaseModel):
    threshold: int = Field(ge=0, le=100)

@app.post("/api/login")
def login(body: LoginRequest):
    if USERS.get(body.username) == body.password:
        return {"token": "demo-token"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/api/devices")
def list_devices():
    return devices

@app.get("/api/devices/{device_id}")
def get_device(device_id: int):
    for d in devices:
        if d["id"] == device_id:
            return d
    raise HTTPException(status_code=404, detail="Device not found")

@app.post("/api/devices/{device_id}/threshold")
def update_threshold(device_id: int, body: ThresholdUpdate):
    for d in devices:
        if d["id"] == device_id:
            d["threshold"] = body.threshold
            return d
    raise HTTPException(status_code=404, detail="Device not found")

@app.get("/", response_class=HTMLResponse)
def index():
    return (STATIC / "index.html").read_text(encoding="utf-8")

app.mount("/static", StaticFiles(directory=STATIC), name="static")