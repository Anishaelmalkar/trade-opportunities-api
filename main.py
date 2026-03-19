from fastapi import FastAPI
from data_fetch import fetch_news
from ai_analysis import analyze_data

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API is working"}

@app.get("/analyze/{sector}")
def analyze(sector: str):
    data = fetch_news(sector)
    report = analyze_data(sector, data)

    return {"sector": sector, "report": report}