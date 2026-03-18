from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class SeoRequest(BaseModel):
    title: str
    description: str
    tags: str

@app.get("/")
def root():
    return {"message": "API is running 🚀"}

@app.post("/analyze")
def analyze(data: SeoRequest):
    score = 0

    if 30 <= len(data.title) <= 60:
        score += 40
    if 100 <= len(data.description) <= 200:
        score += 40
    if len(data.tags) > 0:
        score += 20

    return {
        "seo_score": score,
        "title_length": len(data.title),
        "description_length": len(data.description)
    }