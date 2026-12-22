from fastapi import FastAPI
from pydantic import BaseModel
from calculator import subtract, divide

app = FastAPI(title="BE App 4 - Subtraction and Division API")

class Numbers(BaseModel):
    a: float
    b: float

@app.get("/")
def home():
    return {"service": "BE App 4", "status": "running"}

@app.post("/subtract")
def subtract_numbers(numbers: Numbers):
    return {"a": numbers.a, "b": numbers.b, "result": subtract(numbers.a, numbers.b)}

@app.post("/divide")
def divide_numbers(numbers: Numbers):
    if numbers.b == 0:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    return {"a": numbers.a, "b": numbers.b, "result": divide(numbers.a, numbers.b)}
