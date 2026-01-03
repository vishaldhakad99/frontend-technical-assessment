from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Node(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, str]

class Edge(BaseModel):
    id: str
    source: str
    target: str

class ProcessRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
    input: str

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/process')
def process_workflow(request: ProcessRequest):
    # Simple processing: uppercase the input
    result = request.input.upper()
    return {"result": result}
