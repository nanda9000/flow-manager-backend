from fastapi import FastAPI
from app.models import FlowModel
from app.flow_manager import FlowManager

app = FastAPI(title="Flow Manager")
manager = FlowManager()

@app.post("/run-flow")
def run_flow(flow: FlowModel):
    result = manager.run(flow)
    return result
