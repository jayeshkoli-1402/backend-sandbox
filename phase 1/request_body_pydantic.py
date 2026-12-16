from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="request body")


class Input(BaseModel):
    name:int
    div:str | None = None
    marks:int | None = None
    percentage:float | None = None

@app.post("/")
def send_data(input = Input):
    return input