"""Example of fastapi main file."""
from typing import Union

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    """Returns Hello World."""
    return {"Hello": "World"}

@app.get("/api/hello")
def read_hello():
    """Returns Hello World."""
    return "Hello, KubeRocketCI!"

@app.get("/api/readiness")
def read_readiness():
    """Returns Hello World."""
    return "readiness-ok"

@app.get("/api/liveness")
def read_liveness():
    """Returns Hello World."""
    return "liveness-ok"

@app.get("/items/{item_id}")
def read_item(item_id: int, item_count: Union[str, None] = None):
    """Returns numbers of items."""
    return {"item_id": item_id, "q": item_count}
