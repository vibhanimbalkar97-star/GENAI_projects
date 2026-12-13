from fastapi import APIRouter
from app.schemas.research import ResearchRequest, ReserchResponse
from app.services.research_service import research_topic

router = APIRouter()

@router.post("/research", response_model=ReserchResponse)
def start_research(request: ResearchRequest):
    report = research_topic(request.topic)

    return {
        "report": report
    }