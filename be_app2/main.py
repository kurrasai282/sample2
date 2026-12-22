from fastapi import FastAPI
from pydantic import BaseModel
from calculator import add

app = FastAPI(title="BE App 2 - Addition API")

class Numbers(BaseModel):
    a: float
    b: float

@app.get("/")
def home():
    return {"service": "BE App 2", "status": "running"}

@app.post("/add")
def add_numbers(numbers: Numbers):
    return {"a": numbers.a, "b": numbers.b, "result": add(numbers.a, numbers.b)}
