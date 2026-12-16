from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI(title="Path parameter")


with open("../data.json", 'r') as f:
    data = json.load(f)


@app.get("/home/{branch}")
def home(branch):
    result = {}
    for deptname, detail in data.items():
        for id, info in detail.items():
            if info['branch'].lower() == branch.lower():
                result[id] = info
    return result
    