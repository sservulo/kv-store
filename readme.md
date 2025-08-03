This project implements a simple key value store to use in timestamp related operations. For storing and retrieving the data we leverage [Redis](https://redis.io/open-source/) for fast lookup and access it through a rest interface using [FastAPI](https://fastapi.tiangolo.com/).

Data can be persisted through Redis configuration [policy](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

# Requirements

This project assumes it will be run on an Ubuntu 25.04 platform with Python and Redis installed, while changes in this setup can be made, they are beyond the scope of this document.

# Setup

Install pip:
```
sudo apt install python3-pip python3-venv
```

Create a virtual environment and activate it:
```
python3 -m venv . && source bin/activate
```

Install the Python dependencies:
```
python -m pip install pydantic redis fastapi[standard]
```

Install Redis:

[Installation instructions](https://redis.io/docs/latest/operate/oss_and_stack/install/archive/install-redis/install-redis-on-linux/)

# Running


In the terminal, start the redis server:

```
sudo systemctl start redis-server
```

And from the project root, run:

```
fastapi dev main.py --port 8080
```

## Test with `curl`:

```
curl -X PUT http://localhost:8080 -H "Content-Type: application/json" \
-d '{"key": "mykey", "value": "value1", "timestamp": 100}'

curl -X PUT http://localhost:8080 -H "Content-Type: application/json" \
-d '{"key": "mykey", "value": "value2", "timestamp": 200}'

curl -X GET http://localhost:8080 -H "Content-Type: application/json" \
-d '{"key": "mykey", "timestamp": 150}'
# Returns "value1"
```