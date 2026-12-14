from langchain_groq import ChatGroq
from app.core.config import GEMINI_API_KEY

llm = ChatGroq(
    model       = 'gemini-2.5-flash',
    api_key=GEMINI_API_KEY,
    temperature = 0
    )