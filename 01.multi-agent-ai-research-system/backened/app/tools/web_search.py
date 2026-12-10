from langchain_core.tools import tool
from tavily import TavilyClient
from app.core.config import TAVILY_API_KEY
from rich import print

tavily  = TavilyClient(api_key=TAVILY_API_KEY)

@tool
def web_search(query : str) -> str :
    """ Search web for recent and reliable information"""

    results  = tavily.search(
        query=query,
        max_results=3
    )

    # save  results
    out = []

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}"
        )

    return "\n--------\n".join(out)
print(web_search.invoke("news about AI jobs"))