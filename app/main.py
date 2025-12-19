from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from orchestrator import Orchestrator


app = FastAPI()
orchestrator = Orchestrator()


class QueryRequest(BaseModel):
query: str
propertyId: str | None = None


@app.post("/query")
def query_handler(req: QueryRequest):
try:
return orchestrator.handle(req.query, req.propertyId)
except Exception as e:
raise HTTPException(status_code=500, detail=str(e))