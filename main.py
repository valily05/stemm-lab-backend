from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AnalysisRequest(BaseModel):
    videoUrl: str
    dropHeight: float

@app.get("/")
def home():
    return {
        "status": "opencv backend running"
    }

@app.post("/analyze")
async def analyze(
    request: AnalysisRequest
):
    return {
        "velocity": 4.32,
        "acceleration": 18.9,
        "confidence": 95
    }