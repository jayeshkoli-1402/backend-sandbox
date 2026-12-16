from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
import json
from pydantic import BaseModel, Field
from typing import Annotated

app = FastAPI(title="Basemodel")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://127.0.0.1:5500'],
    allow_headers=["*"],
    allow_credentials=True,
    allow_methods=["*"]
)

class model(BaseModel):
    name:str = Field(..., max_length=20, min_length=5, description="Name length must be greter than 5 and less than 20")
    age: int = Field(..., gt=0, lt=50, description="Age must be greter than 0 and less than 50")

@app.post("/")
def home(data: Annotated[model, Form()]):
    return data