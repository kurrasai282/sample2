from fastapi import FastAPI
from pydantic import BaseModel
from calculator import multiply

app = FastAPI(title="BE App 3 - Multiplication API")

class Numbers(BaseModel):
    a: float
    b: float

@app.get("/")
def home():
    return {"service": "BE App 3", "status": "running"}

@app.post("/multiply")
def multiply_numbers(numbers: Numbers):
    return {"a": numbers.a, "b": numbers.b, "result": multiply(numbers.a, numbers.b)}
