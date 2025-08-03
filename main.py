from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import redis
from threading import Lock

app = FastAPI()

redis_instance = redis.Redis(host="localhost", port=6379, decode_responses=True)

lock = Lock()

class PutRequest(BaseModel):
    key: str
    value: str
    timestamp: int

class GetRequest(BaseModel):
    key: str
    timestamp: int

@app.put("/")
def put_item(req: PutRequest):
    redis_key = f"kv:{req.key}"
    # Sorted set
    # Reference: https://redis.io/docs/latest/develop/data-types/sorted-sets/
    with lock:
        redis_instance.zadd(redis_key, {req.value: req.timestamp})
    return status.HTTP_200_OK

@app.get("/")
def get_item(req: GetRequest):
    redis_key = f"kv:{req.key}"
    # Find entries at key by timestamp and in reverse order, starting at req.timestamp, return first entry if found
    # Reference: https://redis.io/docs/latest/commands/zrange/
    result = redis_instance.zrange(redis_key, start=req.timestamp, end="-inf", byscore=True, desc=True, offset=0, num=1)
    # If no entry found, raise code
    if not result:
        raise HTTPException(status_code=404, detail="No value found")
    return {"value": result[0]}
