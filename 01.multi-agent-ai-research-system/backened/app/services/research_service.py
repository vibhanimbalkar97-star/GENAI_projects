from app.workflows.research_pipeline import run_research_pipeline

def research_topic(topic: str) -> str:
    report = run_research_pipeline(topic)
    return report