from fastapi import FastAPI
from src.config import Settings

app = FastAPI()

@app.get("/")
def health_check():
    return {"message": "This is a simple postgres app. It is alive!", "status": "ok"}