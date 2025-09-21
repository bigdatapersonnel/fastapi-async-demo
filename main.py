from fastapi import FastAPI, Request
from pydantic import BaseModel
from utils import process_data_async

app = FastAPI(title="FastAPI Async Demo")

class InputData(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI"}

@app.post("/process")
async def process(data: InputData):
    result = await process_data_async(data.text)
    return {"input": data.text, "result": result}