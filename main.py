from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()

class PutRequest(BaseModel):
    key: str
    value: str
    timestamp: int

class GetRequest(BaseModel):
    key: str
    timestamp: int

@app.put("/")
def put_item(req: PutRequest):
    return status.HTTP_200_OK

@app.get("/")
def get_item(req: GetRequest):
    return {"value": 0}
