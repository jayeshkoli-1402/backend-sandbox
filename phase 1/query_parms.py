from fastapi import FastAPI
import json
from pydantic import BaseModel

app = FastAPI(title="Testing")

books = {
    1: {"title": "Python Basics", "author": "John"},
    2: {"title": "Machine Learning", "author": "Alex"},
    3: {"title": "FastAPI Guide", "author": "David"},
    4: {"title": "atomic habits", "author": "David"}
}

with open("data.json", 'r') as f:
    data = json.load(f)
    
@app.get("/books")
def fetch_data(author:str | None = None, title:str | None = None):
    result = {}
    for id, book in books.items():
        if author and book['author'] != author:
            continue

        if title and book['title'] != title:
            continue

        result[id] = book

    return result



        
    
    