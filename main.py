from fastapi import FastAPI
from pydantic import BaseModel
from utils.enrichment import enrich_lead

app = FastAPI()

class LeadRequest(BaseModel):
    name: str
    email: str
    company: str

@app.post("/enrich")
def enrich(request: LeadRequest):
    result = enrich_lead(request.dict())
    return result