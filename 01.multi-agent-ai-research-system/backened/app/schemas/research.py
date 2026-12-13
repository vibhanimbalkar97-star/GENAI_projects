from pydantic import BaseModel

class ResearchRequest(BaseModel):
    topic : str

class ReserchResponse(BaseModel):
    report : str