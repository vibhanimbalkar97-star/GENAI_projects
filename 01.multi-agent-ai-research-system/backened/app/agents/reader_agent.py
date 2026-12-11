from langchain.agents import create_agent
from app.core.llm import llm
from app.tools.scrape_url import scrape_url

def build_read_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )