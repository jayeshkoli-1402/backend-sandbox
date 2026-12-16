from fastapi import FastAPI, Form
from pydantic import BaseModel
from typing import Annotated
import json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Json responces")
app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://127.0.0.1:5500'],
    allow_credentials=True,
    allow_headers=['*'],
    allow_methods=['*']

)
class formdata(BaseModel):
    username: str
    password: str


@app.post("/")
def home(data: Annotated[formdata, Form()]):
    
    try:
        with open("test.json", 'r') as f:
            existing_data = json.load(f)
            if not isinstance(existing_data, list):
                existing_data = []
    except(FileNotFoundError, json.JSONDecodeError):
        existing_data = []
    newinput = {
    "username" : data.username ,
    "password" : data.password
    }

    existing_data.append(newinput)

    with open("test.json", 'w') as f:
        json.dump(existing_data, f, indent=4)

    return existing_data