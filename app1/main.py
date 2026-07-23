from enum import Enum

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Calculator API")


class Operation(str, Enum):
    add = "add"
    subtract = "subtract"
    multiply = "multiply"
    divide = "divide"


@app.get("/")
def read_root():
    return {"message": "Calculator API. See /docs for usage."}


@app.get("/calculate")
def calculate(operation: Operation, a: float, b: float):
    if operation == Operation.add:
        result = a + b
    elif operation == Operation.subtract:
        result = a - b
    elif operation == Operation.multiply:
        result = a * b
    elif operation == Operation.divide:
        if b == 0:
            raise HTTPException(status_code=400, detail="Cannot divide by zero")
        result = a / b

    return {"operation": operation, "a": a, "b": b, "result": result}
