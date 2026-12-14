from langchain_core.tools import tool
import requests
from bs4 import BeautifulSoup

@tool
def scrape_url(url: str) -> str:
    """Scrape webpage and return clean text."""

    try:
        resp = requests.get(
            url,
            timeout=8,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        resp.raise_for_status()

        soup = BeautifulSoup(
            resp.text,
            "html.parser"
        )

        for tag in soup(
            ["script", "style", "nav", "footer"]
        ):
            tag.decompose()

        content =  soup.get_text(
            separator=" ",
            strip=True
        )

        return f"Source: {url}\n{content[:5000]}"

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
