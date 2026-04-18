from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, Response
import uvicorn
import os
from textSummarizer.pipeline.prediction import PredictionPipeline

app = FastAPI()

with open("templates/index.html", "r") as f:
    HTML_PAGE = f.read()

@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_PAGE

@app.get("/train")
async def training():
    try:
        os.system("python main.py")
        return Response("Training successful !!")
    except Exception as e:
        return Response(f"Error Occurred! {e}")

@app.post("/predict")
async def predict_route(text: str):
    try:
        obj = PredictionPipeline()
        result = obj.predict(text)
        return result
    except Exception as e:
        raise e

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)