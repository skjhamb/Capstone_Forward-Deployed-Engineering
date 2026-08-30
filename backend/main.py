from fastapi import FastAPI

from backend.workflow import process_case

app = FastAPI()

@app.post("/process")
def process(request: dict):

    return process_case(request)