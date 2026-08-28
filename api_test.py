from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app=FastAPI()

class tea (BaseModel):
    id: int
    Name: str
    origin: str
teas: list[tea] = []

@app.get ("/")
def read_root():
    return {"message": "Welcome to chai code"}
