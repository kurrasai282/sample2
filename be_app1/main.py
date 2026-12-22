
from fastapi import FastAPI, HTTPException
from calculator import add, subtract, multiply, divide

app = FastAPI(title="BE App 1 - Calculator Service")

@app.get("/")
def home():
    return {"message": "BE App 1 is running"}

@app.get("/calculate/{operation}")
def calculate(operation: str, a: float, b: float):

    operations = {
        "add": add,
        "subtract": subtract,
        "multiply": multiply,
        "divide": divide
    }

    if operation not in operations:
        raise HTTPException(status_code=400, detail="Invalid operation")

    try:
        result = operations[operation](a, b)
        return {"operation": operation, "a": a, "b": b, "result": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
