from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI(title="Json responces")


with open("../data.json", 'r') as f:
    data = json.load(f)

@app.get("/")
def home():
    return data